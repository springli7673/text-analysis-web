# DESIGN.md — 项目设计规范（唯一准则）

> 本文件是 `D:\Office\shixun\code` 项目所有前端页面的设计基准。
> 新建或修改任何前端页面（HTML / CSS / Streamlit / pyecharts）之前**必须先读完本文件**，完成后按第 8 节做渲染截图检查。
> 配套文件：`design-system/tokens.css`、`design-system/tokens.json`、`design-system/preview.html`。

---

## 1. 项目定位、目标用户与技术栈

| 项 | 说明 |
|---|---|
| 项目 | 课程实训代码仓库（`D:\Office\shixun\code`）：一=爬虫、二=文本处理、三=Streamlit 词频分析应用、四=后续前端页面 |
| 页面性质 | 中文数据类工具页：URL 输入、分词统计、图表/表格展示（信息密度中高、以读数据为主） |
| 目标用户 | 学生本人（运行/演示/截图交作业）与任课老师（桌面浏览器查看）；中文界面；以桌面为主，需要能在手机宽度下正常浏览 |
| 技术栈 | Python + requests/BeautifulSoup + jieba + Streamlit + pyecharts；前端页面为原生 HTML/CSS/JS（不引入 React 构建体系） |

---

## 2. 设计体系选型

已逐页阅读的 6 套官方规范：

- Apple Human Interface Guidelines — Layout：https://developer.apple.com/design/human-interface-guidelines/layout
- GitHub Primer React：https://github.com/primer/react （Primer Primitives 令牌：https://primer.style/product/primitives/ ，Size/Spacing：https://primer.style/product/primitives/size/ ）
- Material Design 3 — Canonical layout examples：https://m3.material.io/foundations/layout/canonical-examples/overview
- Ant Design — Grid：https://ant.design/components/grid/
- Fluent 2 — Layout：https://fluent2.microsoft.design/layout
- Carbon Design System — Spacing：https://carbondesignsystem.com/building-blocks/foundations/spacing/overview/

### 2.1 对比结论

| 体系 | 核心特征 | 与本项目的匹配度 | 结论 |
|---|---|---|---|
| **Ant Design** | 24 栅格、`16 + 8n` 栏距、8px 间距节奏、完整的 seed/map/alias 令牌模型、xs~xxxl 7 档断点、中文优先文档 | 高：中文数据工具/后台面板场景原生匹配，令牌可直接写成 CSS 变量，不依赖 React | **主体系（唯一）** |
| Apple HIG | 平台安全区、size class（compact/regular）、阅读顺序与留白层级 | 面向 iOS/macOS 原生 App，pt 单位与平台组件强绑定，与 Web 页面不直接对应 | 只借鉴「视觉层级、留白、适配」思想，**不采用数值** |
| Primer | 4px 基数 + 4/8/12/16/24/32/48 刻度、断点 544/768/1012/1280/1400、控件尺寸 24/28/32/40/48 | 开发者工具风格，桌面密度偏高，以 React 组件库为主 | 仅作校验参考，**不采用数值** |
| Material 3 | canonical layouts（feed / list-detail / supporting pane）、compact/medium/expanded 断点、大面积留白 | 偏移动端 Android 体验，组件大而松，对桌面密集表格不友好 | 参考「主次分栏」布局结构，**不采用数值** |
| Fluent 2 | 4px 间距 ramp（2/4/6/8/10/12/16/20/24/28/32…）、6 档断点、4 种响应式手法（reposition/resize/reflow/show-hide） | 偏 Windows/Teams 桌面应用，强调 4px 密度 | 参考响应式手法命名，**不采用数值** |
| Carbon | 12 栅格、2x Grid、`$spacing-01~13`（2/4/8/12/16/24/32/40/48/64/80/96/160） | 偏 IBM 企业级，12 栅格与 2px 起点更密 | 仅作刻度旁证，**不采用数值** |

### 2.2 最终决策

**统一采用 Ant Design 设计体系作为本项目唯一视觉与布局标准**，所有数值固化在 `design-system/tokens.css` 中。

**禁止混用其他 5 套体系的数值**（例如禁止同时出现 Primer 的 28px 控件高度、Fluent 的 6px 间距、Carbon 的 12 栅格）。出现跨体系冲突时，一律以 Ant Design 及本文件为准。

---

## 3. 六大要素规范（提取自 Ant Design，经 6 套规范交叉校验）

### 3.1 栅格布局

- **24 列**栅格：`grid-template-columns: repeat(24, minmax(0, 1fr))`，内容元素必须放在列内，列跨度 1~24，同行跨度之和不超过 24，超出则换行。
- **推荐栏距（gutter）**：`16 + 8n` px —— 即 16 / 24 / 32 / 40，桌面默认 **24px**。
- **响应式栏距**：`xs 8 / sm 16 / md 24 / lg 32`（对应断点见 3.6）。
- **内容容器**：最大宽度 **1200px**，水平居中；页面左右内边距 24px（<576px 时为 16px）。
- **常用分栏**：
  - 4 张 KPI 卡：`6 + 6 + 6 + 6`
  - 2 栏平分：`12 + 12`
  - 3 栏：`8 + 8 + 8`
  - 主次分栏：`16 + 8`（主内容区约占 2/3，与 Material 3 supporting pane 思路一致）
  - 详情/筛选侧栏：`18 + 6` 或 `16 + 8`

### 3.2 间距刻度（Design Token 强制）

基础单位 4px，主节奏 8px。**只允许使用下表的 token，不允许写任意数字**：

| Token | 值 | 语义 |
|---|---|---|
| `--space-0` | 0 | 无间距 |
| `--space-1` | 4px | 图标与文字、极紧密 |
| `--space-2` | 8px | 同排控件、组件内部默认 |
| `--space-3` | 12px | 按钮组、表单行内 |
| `--space-4` | 16px | 同组卡片/表单项之间 |
| `--space-5` | 20px | 中等间距 |
| `--space-6` | 24px | 区块之间、卡片内边距 |
| `--space-7` | 32px | 区块之间（宽松） |
| `--space-8` | 40px | 大块留白 |
| `--space-9` | 48px | 页面级大板块之间 |
| `--space-10` | 64px | 页面头尾留白 |
| `--space-11` | 80px | 特殊大留白 |

语义别名（**优先使用**）：`--gap-inline-xs 4` / `--gap-inline-sm 8` / `--gap-inline-md 12` / `--gap-component 8` / `--gap-group 16` / `--gap-section 24` / `--gap-page 48` / `--padding-card 24` / `--padding-card-compact 16`。

### 3.3 组件对齐

- 同组元素**左对齐到同一条栅格基线**；文字左对齐、图标与对象居中对齐（Fluent「对象居中、文字左对齐」原则）。
- 表单：标签在上、输入控件在下，标签与控件间距 8px，表单项之间 16px。
- 按钮组：水平间距 8px；主按钮在右（或唯一主按钮），次按钮在左；移动端（<576px）按钮占满宽、上下堆叠，间距 8px。
- 卡片内：标题 → 副标题间距 4px，内容之间 16px，卡片内边距 24px。
- 表格：数字列右对齐并使用等宽数字（`font-variant-numeric: tabular-nums`），文字列左对齐；表头底色 `#fafafa`。
- 顶栏高度 64px，左右内边距与页面容器一致（24px / 移动端 16px）。

### 3.4 视觉层级

- 字号与行高（仅这 7 档）：

| 层级 | Token | 字号 / 行高 | 字重 | 用途 |
|---|---|---|---|---|
| 一级标题 | `--font-size-3xl` | 38 / 46 | 600 | 页面主标题（营销/大屏） |
| 二级标题 | `--font-size-2xl` | 30 / 38 | 600 | KPI 大数字、二级标题 |
| 三级标题 | `--font-size-xl` | 24 / 32 | 600 | 页面标题（默认用这档） |
| 四级标题 | `--font-size-lg` | 20 / 28 | 500 | 区块标题 |
| 小标题/强调正文 | `--font-size-md` | 16 / 24 | 500 | 卡片标题 |
| 正文 | `--font-size-sm` | 14 / 22 | 400 | 默认正文 |
| 辅助文字 | `--font-size-xs` | 12 / 20 | 400 | 说明、标签、表头 |

- 文字颜色三层次：主文字 `rgba(0,0,0,0.88)`、次文字 `rgba(0,0,0,0.65)`、辅助文字 `rgba(0,0,0,0.45)`；一屏内文字层级不超过 3 层。
- 一屏内**只有一个主按钮**（`--color-primary`），其余为次按钮或文字链接。
- 颜色语义：主色 `#1677ff`、成功 `#52c41a`、警告 `#faad14`、错误 `#ff4d4f`；不得自造颜色。
- 卡片用 `--shadow-card`，浮层/弹窗用 `--shadow-popup`，输入控件聚焦用 `--shadow-focus`。

### 3.5 留白原则

- **亲密性**：间距越小关系越近 —— 组件内 8~12，同组 16，区块间 24，大区块 48。间距必须体现分组，禁止全页统一一个间距。
- **用留白制造层级**：重要模块四周留白更大（如 KPI 卡片、页面标题区），次要说明紧贴正文。
- 卡片内边距 24px（移动端 16px）；卡片内不留第二个「框中框」。
- 一屏内只保留一块主要视觉焦点；次要内容用辅助文字颜色与更小字号降权。
- 正文单行长度控制在约 60~80 个字符内（内容区最大 1200px），避免满屏通栏长文本。
- 页面底部留白不少于 32px，不让内容贴边。

### 3.6 响应式断点（Ant Design 7 档）

| 档位 | 区间 | 栅格与布局规则 |
|---|---|---|
| `xs` | < 576px | 单列（`span 24`）；页面内边距 16px；栏距 8px；按钮/输入控件高 40px 且占满宽；表格先压缩列内边距（单元格左右 8px）让列完整显示，仍放不下才在本卡片内横向滚动（`overflow-x: auto`），不允许整页横向滚动 |
| `sm` | 576 – 767px | 卡片 2 列；栏距 16px；页面内边距 16px |
| `md` | 768 – 991px | 卡片 2~3 列；栏距 24px；页面内边距 24px；顶部导航可隐藏，主区域上下堆叠 |
| `lg` | 992 – 1199px | 3 列；栏距 24px；侧边栏常驻 |
| `xl` | 1200 – 1599px | 4 列（`col-6`）；栏距 24px；内容 1200px 居中；主次分栏 16+8 |
| `xxl` | 1600 – 1919px | 内容仍保持 1200px 居中，栏距可用 32px，不得把段落拉通全屏 |
| `xxxl` | ≥ 1920px | 同 xxl，保持最大宽度居中 |

媒体查询里的断点必须写字面量 `px`（CSS 变量不能用于 `@media`），但数值只能取：**576 / 768 / 992 / 1200 / 1600 / 1920**。

---

## 4. Design Tokens（统一入口）

- **CSS 变量**：`design-system/tokens.css`（页面唯一允许引入的样式来源，在页面 `<head>` 中引入）。
- **JSON 版本**：`design-system/tokens.json`（给脚本/工具/其他语言读取）。
- **验证页**：`design-system/preview.html`（所有组件与令牌的可视化基准，改 tokens 后先看它）。

### 4.1 允许的取值集合（其余一律禁止）

| 类别 | 允许的 token / 取值 |
|---|---|
| 间距 | `--space-0 ... --space-11`：0/4/8/12/16/20/24/32/40/48/64/80 |
| 圆角 | `--radius-xs 2` / `--radius-sm 4` / `--radius-md 6`（控件默认）/ `--radius-lg 8`（卡片默认）/ `--radius-full 9999` |
| 字号 | 12 / 14 / 16 / 20 / 24 / 30 / 38 |
| 行高 | 20 / 22 / 24 / 28 / 32 / 38 / 46 |
| 字重 | 400 / 500 / 600 |
| 控件高度 | 24 / 32（默认）/ 40（大号、移动端）/ 48 |
| 图标 | 16px（`--icon-size`）；头像 24 / 32 / 40 |
| 布局尺寸 | 顶栏 64、侧边栏 200（折叠 80）、内容最大宽 1200、页面内边距 24 / 16、卡片内边距 24 / 16、表格行内边距 12×16、弹窗 520 / 720、抽屉 378 |
| 阴影 | `--shadow-card` / `--shadow-popup` / `--shadow-focus` |

### 4.2 禁止事项（硬约束）

1. 禁止写裸值：`padding: 13px`、`border-radius: 5px`、`font-size: 15px`、`margin-top: 18px`、`#1677ff` 以外的私造色值。
2. 禁止同时引入两套及以上设计体系的变量或数值。
3. 禁止为单个页面单独发明 token；确需新增，先改 `tokens.css` + `tokens.json` + 本文件，再在页面引用。
4. 禁止用 `style="..."` 行内样式写与 token 不一致的尺寸/颜色（展示 token 色板的示意除外）。
5. 禁止满屏通栏长文本、禁止省略号截断标题（中文标题尽量不截断，超过两行用换行）。

---

## 5. Streamlit / pyecharts 页面适配

Streamlit 的 DOM 不可逐像素控制，但视觉仍需向 token 对齐：

- 页面配置统一：`st.set_page_config(layout="wide")`，主色/背景/文字色通过 `三/.streamlit/config.toml` 的 `[theme]` 对齐 token：
  - `primaryColor = "#1677ff"`（`--color-primary`）
  - `backgroundColor = "#ffffff"`（`--color-bg-container`）
  - `secondaryBackgroundColor = "#f5f5f5"`（`--color-bg-layout`）
  - `textColor = "#1f1f1f"`（近似 `--color-text`）
  - `font = "sans serif"`
- `st.selectbox` / `st.slider` 等侧边筛选控件放在 `st.sidebar`，与主内容形成 16+8 式主次关系；标题用 `st.subheader`，说明用 `st.caption`，一个区块只放一个主操作按钮（`type="primary"`）。
- pyecharts 图表：`InitOpts(width="100%")` 自适应容器；高度只用 320 / 480 / 620 三档（常规 480、横向条形图 620）；标题字号 16、轴标签字号 12，文字色取 `--color-text` / `--color-text-secondary`；单系列用 `--color-primary`，多分类用主色 `#1677ff` 的蓝色阶（`#1677ff / #4096ff / #69b1ff / #91caff / #bae0ff / #0958d9 / #003eb3 / #002c8c`）；嵌入 Streamlit iframe 时高度与 `InitOpts` 高度一致，并在 HTML 的 `<head>` 加 `html,body{margin:0;padding:0;overflow:hidden;}`，避免 iframe 内出现滚动条。
- Streamlit 页面接入 token（`三/app.py` 已实现，可复用）：读取 `design-system/tokens.css` 注入 `<style>`，再追加少量只引用 `var(--...)` 的覆盖样式——内容容器 `max-width: var(--content-max-width)` 居中、内边距 `var(--content-padding)`（≤575px 用 `--content-padding-mobile`，且顶部至少 `var(--space-9)`，避开移动端 60px 白底工具栏遮挡 H1）；标题 H1 24 / H3 20 / 正文 14 / 辅助 12；KPI 卡片用 `.kpi-grid`（4 列 → ≤1199 两列 → ≤575 单列、卡片内边距 24 → 16）；排名表格用 `.table-card` + `.rank-table`（表头 `--table-header-bg`、单元格 12×16、数字列右对齐并与表头同侧对齐、小屏只在卡片内横向滚动），不再使用默认 `st.dataframe`（其数字列右对齐而表头左对齐）。

---

## 6. 组件基准（与 Ant Design 对齐）

| 组件 | 规格 |
|---|---|
| 顶栏 | 高 64px，白底，底部 1px 分隔线 `--color-border-secondary` |
| 卡片 | 白底、圆角 8px、阴影 `--shadow-card`、内边距 24px（小屏 16px） |
| 主按钮 | 高 32px（移动端 40px）、左右内边距 16px、圆角 6px、背景 `--color-primary`、文字白色 |
| 次按钮 | 高 32px、白底、边框 `--color-border`、圆角 6px，hover 主色边框与文字 |
| 输入框 / 下拉框 | 高 32px（移动端 40px）、左右内边距 12px、圆角 6px，聚焦时主色边框 + `--shadow-focus` |
| 表格 | 表头背景 `--table-header-bg`，单元格内边距 12×16，行间 1px 分隔线，末行无底线 |
| 标签 | 高 24px、左右内边距 8px、圆角 4px、主色浅底 `--color-primary-bg` + 主色文字 |
| 提示条 | 内边距 8×16、圆角 8px、状态色浅底 + 状态色 1px 边框 |
| 头像 | 32px 圆形（24 / 40 可选） |
| 弹窗 / 抽屉 | 宽 520 / 720 / 378，圆角 8px，阴影 `--shadow-popup` |

---

## 7. 文件清单与使用方式

```
D:\Office\shixun\code\
├─ DESIGN.md                      ← 本文件（规范唯一来源）
├─ design-system\
│   ├─ tokens.css                 ← 唯一 Design Tokens（CSS 变量）
│   ├─ tokens.json                ← 令牌 JSON（工具读取）
│   ├─ preview.html               ← 令牌与组件验证页
│   └─ screenshots\               ← 每页渲染检查截图（desktop / mobile）
├─ 一\  二\  三\  四\              ← 各次实训代码（页面在 四 中新建时按本规范执行）
```

页面接入方式（任何新 HTML 页面）：

```html
<link rel="stylesheet" href="../design-system/tokens.css">
```

```css
.card { padding: var(--padding-card); border-radius: var(--radius-lg); box-shadow: var(--shadow-card); }
```

---

## 8. 视觉检查流程（每次新建 / 修改前端页面强制）

> 该流程已封装为可复用 Skill：`frontend-design`（位于 `C:\Users\fish\Doubao\skills\frontend-design\SKILL.md`）。

**执行顺序（不可跳步）：**

1. **读规范**：先读本文件 + `design-system/tokens.css`，再动代码。
2. **写页面**：只用 token，不写裸值；按 3.1 栅格 / 3.2 间距 / 3.6 断点实现。
3. **实际渲染**：本地起服务（如 `python -m http.server 8080` 或 `python -m streamlit run app.py`），用真实浏览器打开。
4. **双端截图**：
   - 桌面：宽度 ≥ 1200px（如 1440×900）
   - 移动：宽度 390px（如 390×844）
   - 截图保存到 `design-system/screenshots/<页面名>-desktop.png` / `-mobile.png`
5. **对照检查清单**（见下表），发现任何一项不通过 → **立即修代码 → 重新截图复验**，直到全部通过。

| # | 检查项 | 通过标准 |
|---|---|---|
| 1 | 横向溢出 | 桌面与 390px 下 `scrollWidth === clientWidth`，无整页横向滚动条 |
| 2 | 对齐 | 同一区块内元素左边界对齐到同一栅格线；标题、卡片、表格列头对齐一致 |
| 3 | 间距刻度 | 所有 margin/padding/gap 均为 `--space-*` 值（0/4/8/12/16/20/24/32/40/48/64/80） |
| 4 | 视觉层级 | 一屏内字号层级 ≤ 3 档、文字颜色层级 ≤ 3 档；只有一个主按钮 |
| 5 | 留白 | 区块间 24px、同组 16px、组件内 8~12px；卡片内边距 24px（小屏 16px）；页面底部有留白 |
| 6 | 移动端适配 | ≤575px：单列堆叠、控件高 ≥40px、按钮占满宽、表格只在卡片内横向滚动、顶栏导航隐藏 |
| 7 | 圆角 / 颜色 / 阴影 | 圆角仅 2/4/6/8/9999；颜色仅 token 色板；阴影仅 `--shadow-card/--shadow-popup/--shadow-focus` |
| 8 | 语义与可达性 | 图片/表单有 label、焦点可见（`--shadow-focus`）、触控目标 ≥40px |

---

## 9. 变更流程

1. 需要新 token → 先改 `design-system/tokens.css` 与 `tokens.json`，同步更新本文件第 4 节，再改页面。
2. 修改 tokens 或组件样式后 → 重新打开 `design-system/preview.html` 做桌面 + 移动截图复验，并重新保存到 `design-system/screenshots/`。
3. 任何页面提交前，`design-system/screenshots/` 中必须留有该页面最近一次的双端截图。