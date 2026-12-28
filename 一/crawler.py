import requests
from bs4 import BeautifulSoup

# 依次为学习通、淘宝、京东
url_list = [
    "https://i.mooc.chaoxing.com/space/index?ws=1&t=1731216101004",
    "https://www.taobao.com/wow/z/tbhome/pcsem/alimama?refpid=mm_2898300158_3078300397_115665800437&keyword=%E6%B6%9B%E5%AE%9D%E7%BD%91&bc_fl_src=tbsite_T9W2LtnM&channelSrp=bingSomama&msclkid=e2454206f94e18077783292a881bd45e&clk1=7b8d827db9d4c57374bbf2dd2c21aa7f&upsId=7b8d827db9d4c57374bbf2dd2c21aa7f",
    "https://re.m.jd.com/page/homelike?v=1&s=S5A7i8SkJkUG&ad_od=3&traffic_source=1004&re_dcp=22Km2D2ZOw====&bd_vid=e5169aa49d381844468bf188efaee207&cu=true&utm_source=bing-search&utm_medium=cpc&utm_campaign=t_262767352_bingsearch&utm_term=kwd-82121911406045:loc-39_0_44eac6a1d423aa7d4549d97a5d03b100"
]

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

for idx, url in enumerate(url_list, start=1):
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        body = soup.find("body")
        if body:
            text_content = body.get_text(separator="\n", strip=True)
            with open(f"news{idx}.txt", "w", encoding="utf-8") as f:
                f.write(text_content)
            print(f"成功保存第 {idx} 篇：news{idx}.txt")
        else:
            print(f"{url} 没有找到 body 标签")
    except Exception as e:
        print(f"抓取 {url} 失败：{e}")
