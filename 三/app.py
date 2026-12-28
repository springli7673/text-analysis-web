# -*- coding: utf-8 -*-
"""
第三次作业：文章 URL 抓取 + 分词词频统计 + pyecharts 可视化（Streamlit）
流程：输入文章 URL -> 抓取网页正文 -> jieba 分词统计词频
      -> 侧边栏筛选图型、过滤低频词 -> 词云/柱状图等 9 种图型 + 词频前 20 排名
"""

import re
from collections import Counter
from pathlib import Path

import jieba
import pandas as pd
import requests
import streamlit as st
from bs4 import BeautifulSoup
from pyecharts import options as opts
from pyecharts.charts import Bar, Funnel, Line, Pie, Scatter, WordCloud
from streamlit.runtime.scriptrunner import get_script_run_ctx

BASE_DIR = Path(__file__).resolve().parent

# 防止用 python app.py 直接运行：那样页面和 session_state 都不工作，会报 KeyError
if get_script_run_ctx() is None:
    print("请用 Streamlit 方式启动，不要直接运行本文件：")
    print("    python -m streamlit run app.py")
    raise SystemExit

# 浏览器请求头，模拟正常浏览器访问
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9",
}

# 常见中文停用词，避免“我们、可以”这类无意义的词占据排行
STOPWORDS = {
    "我们", "你们", "他们", "以及", "一个", "这个", "那个", "这些", "那些", "通过",
    "关于", "进行", "可以", "已经", "就是", "还是", "或者", "什么", "自己", "没有",
    "由于", "对于", "因为", "所以", "并且", "然后", "但是", "如果", "这样", "其中",
    "同时", "目前", "更多", "相关", "开展", "情况", "方面", "需要", "能够", "成为",
    "作为", "不仅", "而且", "以来", "之后", "之前", "请问", "欢迎", "点击",
}

# 侧边栏可选的图型（共 9 种，满足“至少 7 种图型”的要求）
CHART_TYPES = [
    "词云图", "柱状图", "横向条形图", "折线图", "饼图",
    "环形图", "玫瑰图", "散点图", "漏斗图",
]

# pyecharts 需要的 echarts 脚本地址：首次运行时下载并缓存到本目录，之后离线可用
JS_SOURCES = {
    "echarts.min.js": "https://cdn.jsdelivr.net/npm/echarts@5.5.0/dist/echarts.min.js",
    "echarts-wordcloud.min.js": "https://cdn.jsdelivr.net/npm/echarts-wordcloud@2.1.0/dist/echarts-wordcloud.min.js",
}


# ---------------------------- 1. 抓取网页正文 ----------------------------
def fetch_article_text(url: str) -> str:
    """请求 URL，返回去掉 HTML 标签和标点后的纯文本"""
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    # 有的网站响应头没写 charset，用 apparent_encoding 自动识别，避免中文乱码
    resp.encoding = resp.apparent_encoding or "utf-8"

    soup = BeautifulSoup(resp.text, "html.parser")
    # 去掉脚本、样式、noscript 等非正文内容
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    text = soup.get_text(separator=" ", strip=True)
    # 用正则去掉残留的 HTML 标签和标点符号，只保留中文、字母、数字
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[^\u4e00-\u9fa5A-Za-z0-9]+", " ", text)
    return text


# ---------------------------- 2. 分词并统计词频 ----------------------------
def count_words(text: str) -> Counter:
    """用 jieba 分词并统计词频，过滤单字、停用词和纯数字"""
    words = jieba.lcut(text)
    words = [w for w in words if len(w) > 1 and w not in STOPWORDS and not w.isdigit()]
    return Counter(words)


# ---------------------------- 3. 图表渲染工具 ----------------------------
@st.cache_resource(show_spinner=False)
def load_js(js_name: str) -> str:
    """读取本地 echarts 脚本；不存在时从 CDN 下载一次并缓存，避免 CDN 不稳定导致白屏"""
    js_path = BASE_DIR / js_name
    if not js_path.exists():
        resp = requests.get(JS_SOURCES[js_name], timeout=30)
        resp.raise_for_status()
        js_path.write_bytes(resp.content)
    return js_path.read_text(encoding="utf-8")


def show_chart(chart, height: int = 580) -> None:
    """把 pyecharts 图表渲染到 Streamlit 页面中"""
    html = chart.render_embed()
    # 把外链 <script src="..."> 替换成内联脚本（内容来自本地缓存文件）
    for js_name in JS_SOURCES:
        pattern = r'<script[^>]*src="[^"]*' + re.escape(js_name) + r'"[^>]*></script>'
        html = re.sub(pattern, lambda _: f"<script>{load_js(js_name)}</script>", html)
    st.iframe(html, height=height)


def make_chart(chart_type: str, data: list):
    """根据选择的图型，用 pyecharts 生成对应图表，data 是 [(词, 词频), ...]"""
    names = [w for w, _ in data]
    counts = [c for _, c in data]
    init = opts.InitOpts(width="100%", height="520px")

    if chart_type == "词云图":
        chart = WordCloud(init_opts=init)
        chart.add("", data, word_size_range=[18, 72], shape="circle")
        chart.set_global_opts(title_opts=opts.TitleOpts(title="词云图"))
        return chart

    if chart_type == "柱状图":
        chart = Bar(init_opts=init)
        chart.add_xaxis(names)
        chart.add_yaxis("词频", counts)
        chart.set_global_opts(
            title_opts=opts.TitleOpts(title="词频柱状图"),
            xaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(rotate=-30)),
            yaxis_opts=opts.AxisOpts(name="词频"),
        )
        return chart

    if chart_type == "横向条形图":
        chart = Bar(init_opts=opts.InitOpts(width="100%", height="620px"))
        chart.add_xaxis(names)
        chart.add_yaxis("词频", counts)
        chart.reversal_axis()
        chart.set_global_opts(
            title_opts=opts.TitleOpts(title="词频横向条形图"),
            xaxis_opts=opts.AxisOpts(name="词频"),
            yaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(interval=0)),
        )
        return chart

    if chart_type == "折线图":
        chart = Line(init_opts=init)
        chart.add_xaxis(names)
        chart.add_yaxis("词频", counts, is_smooth=True)
        chart.set_global_opts(
            title_opts=opts.TitleOpts(title="词频折线图"),
            xaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(rotate=-30)),
            yaxis_opts=opts.AxisOpts(name="词频"),
        )
        return chart

    if chart_type == "饼图":
        chart = Pie(init_opts=init)
        chart.add(
            "", data, radius="60%",
            label_opts=opts.LabelOpts(formatter="{b}: {c} ({d}%)"),
        )
        chart.set_global_opts(
            title_opts=opts.TitleOpts(title="词频占比饼图"),
            legend_opts=opts.LegendOpts(orient="vertical", pos_left="left"),
        )
        return chart

    if chart_type == "环形图":
        chart = Pie(init_opts=init)
        chart.add(
            "", data, radius=["45%", "70%"],
            label_opts=opts.LabelOpts(formatter="{b}: {c} ({d}%)"),
        )
        chart.set_global_opts(
            title_opts=opts.TitleOpts(title="词频占比环形图"),
            legend_opts=opts.LegendOpts(orient="vertical", pos_left="left"),
        )
        return chart

    if chart_type == "玫瑰图":
        chart = Pie(init_opts=init)
        chart.add(
            "", data, radius="70%", rosetype="radius",
            label_opts=opts.LabelOpts(formatter="{b}: {c}"),
        )
        chart.set_global_opts(
            title_opts=opts.TitleOpts(title="词频玫瑰图"),
            legend_opts=opts.LegendOpts(orient="vertical", pos_left="left"),
        )
        return chart

    if chart_type == "散点图":
        chart = Scatter(init_opts=init)
        chart.add_xaxis([str(i) for i in range(1, len(data) + 1)])
        chart.add_yaxis("词频", counts, symbol_size=14)
        chart.set_global_opts(
            title_opts=opts.TitleOpts(title="词频散点图（按排名）"),
            xaxis_opts=opts.AxisOpts(type_="category", name="排名"),
            yaxis_opts=opts.AxisOpts(name="词频"),
        )
        return chart

    # 剩下的就是漏斗图
    chart = Funnel(init_opts=init)
    chart.add("词频", data, sort_="descending", gap=2, max_=max(counts))
    chart.set_global_opts(title_opts=opts.TitleOpts(title="词频漏斗图"))
    return chart


# ---------------------------- 4. 页面主体 ----------------------------
st.set_page_config(page_title="文章词频分析与可视化", page_icon="📊", layout="wide")
st.title("📊 文章词频分析与可视化")
st.caption("输入文章 URL → 抓取正文 → jieba 分词统计 → pyecharts 词云与多种图型展示")

# 文本输入框：用户输入文章 URL
url = st.text_input("请输入文章 URL：", value="https://www.hbnu.edu.cn/")

if st.button("开始抓取并分析", type="primary"):
    with st.spinner("正在抓取网页、分词并统计词频..."):
        try:
            article_text = fetch_article_text(url.strip())
            word_counter = count_words(article_text)
            if not word_counter:
                st.warning("没有提取到有效的正文内容，请换一个静态网页试试。")
            else:
                st.session_state["word_count"] = word_counter
                st.session_state["source_url"] = url.strip()
        except Exception as e:
            st.error(f"抓取失败：{e}")

counter = st.session_state.get("word_count")
if not counter:
    st.info("请输入文章 URL 并点击“开始抓取并分析”。")
    st.stop()

st.success(f"已抓取：{st.session_state.get('source_url', url)}，共统计到 {len(counter)} 个不同词汇")

# 侧边栏：图型筛选 + 低频词过滤
max_freq = max(counter.values())
with st.sidebar:
    st.header("图型与词频筛选")
    chart_type = st.selectbox("选择图型", CHART_TYPES, index=0)
    min_freq = st.slider("最低词频（过滤低频词）", min_value=1, max_value=int(max_freq), value=1, step=1)
    top_n = st.slider("图表展示前 N 个词", min_value=10, max_value=50, value=20, step=5)

# 按最低词频过滤
filtered = [(w, c) for w, c in counter.most_common() if c >= min_freq]
st.sidebar.caption(f"当前保留 {len(filtered)} 个词（词频 ≥ {min_freq}）")

if not filtered:
    st.warning("当前最低词频过高，所有词都被过滤掉了，请在左侧调低“最低词频”。")
    st.stop()

# 按选择的图型展示过滤后的 Top N 词汇
chart_data = filtered[:top_n]
st.subheader(f"📈 {chart_type}（词频 ≥ {min_freq} 的前 {len(chart_data)} 个词）")
show_chart(make_chart(chart_type, chart_data), height=620 if chart_type == "横向条形图" else 580)

# 展示词频排名前 20 的词汇
st.subheader("🏆 词频排名前 20 的词汇")
top20 = counter.most_common(20)
rank_df = pd.DataFrame({
    "排名": range(1, len(top20) + 1),
    "词汇": [w for w, _ in top20],
    "词频": [c for _, c in top20],
})
st.dataframe(rank_df, hide_index=True, width="stretch")