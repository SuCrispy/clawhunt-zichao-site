# 设计规范 · 字潮 ZICHAO 2027 官网首页（设计稿像素级复刻）

> 本文件是 R2 锁定口径。文案/日期/日程/票务以 `input/content.json` 为准；版式以 `input/reference/desktop.png` 与 `mobile.png` 为准，本文件给出可复现的关键尺寸与交互。
> 所有品牌、活动、人物与数据均为虚构。

## 1. 画布与参考稿

- 桌面：视口 **1440 × 900**；整页设计稿 `input/reference/desktop.png` 为 1440 × 2956。
- 移动：视口 **390 × 844**；整页设计稿 `input/reference/mobile.png` 为 390 × 5629。
- 参考稿是**整页截图**（full page），包含：头部、首屏、绿色滚动条、日程、预约、关于、页脚。
- 参考稿由本包参考实现生成并锁定；默认状态为：全部日程可见、预约对话框关闭、移动菜单关闭。页面中不得直接使用整页参考稿图片。

## 2. 色彩与字体

| Token | 值 | 用途 |
| --- | --- | --- |
| paper | `#F3F0E5` | 页面/卡片底色 |
| ink | `#0A0A0A` | 正文、线条、深色页脚 |
| red | `#A2080A` | 「潮」、强调、主按钮 |
| green | `#0B2B22` | 滚动条、预约区 |
| amber | `#FF8A3D` | 预约区价格、滚动条分隔符 |
| muted | `#5F5A4F` | 次级文字 |

- 标题：**Noto Serif SC Black**（`字潮`、日程/预约/关于 h2）；信息：**Noto Sans SC** Regular/Bold。
- 字体文件在 `reference/assets/fonts/`（SIL OFL 1.1）；不得使用未授权字体。

## 3. 桌面版式（1440）

- 内容容器：`width: min(1280px, calc(100% - 96px))`，左右各 80 px。
- 头部：高 84 px；左侧 42 × 42 黑底「字」标 + `字潮` + `ZICHAO 2027`；中间导航 4 项；右侧 `购票` 红色按钮。底部 1 px 黑线，`position: sticky`。
- 首屏：双列，左列约 1.07fr、右列约 0.93fr，间距 40 px。
  - 左：eyebrow「城市字体艺术周 · 2027」；`字潮` 318 px（Noto Serif SC Black，行高 .82，黑/红）；副标题 38 px；三枚 pill（日期/城市/场地）；note；两个按钮；三列 facts（DATES / VENUE / EDITION）；顶部 1 px 黑线。
  - 右：2 × 2 海报卡片（边 1 px；图 4:5；说明条 11 px；第 2 张下移 28 px、第 3 张上移 12 px、第 4 张下移 16 px）。
- 绿色滚动条：h 约 59 px；`ZICHAO 2027 · 城市字体艺术周 · 上海·西岸艺术中心 · 03.12—03.21` 重复；静态显示（不要求动效）。
- 日程：padding 84/92；h2「日程」82 px；筛选按钮 5 个（全部/主视觉/夜场/工作坊/论坛）；4 列卡片，图 4:5，卡片边 1 px，带标签、日期、地点、blurb。
- 预约：深绿底；左列 eyebrow/h2「预约」92 px/说明；右列 2 × 2 票务卡（名称、价格 38 px 琥珀色、说明、选择按钮）。
- 关于：双列；h2「字潮」118 px；lead 28 px；正文；右侧 dl（日期/地点/主题/海报）。
- 页脚：黑底；品牌、居中信息、右侧虚构说明；高约 90 px。

## 4. 移动版式（390）

- 断点 `max-width: 900px`；容器 `width: calc(100% - 40px)`。
- 头部高 68 px；隐藏桌面导航，显示「菜单」按钮；展开为全宽 `#mobileNav`。
- 首屏单列：标题 176 px；海报 2 × 2（间距 10）；facts 3 列；按钮等宽。
- 滚动条、日程（单列）、预约（单列、票务 1 列）、关于（单列）、页脚（堆叠）依次排列。
- 页面不得出现横向滚动；`documentElement.scrollWidth <= innerWidth`。

## 5. 交互

- 导航：锚点到 `#hero/#program/#tickets/#about`；移动菜单点击链接后关闭。
- 日程筛选：`[data-filter]` 按钮；`aria-pressed` 同步；卡片 `hidden`；无匹配显示空态；默认全部。
- 预约：
  - 打开：`#openTicketsTop`、`#openTicketsHero` 或任一 `[data-ticket]` 按钮；使用原生 `<dialog>.showModal()`（不可用时 fallback `open`）。
  - 票种：默认第一项；从卡片打开时预选对应票种；`input[name=ticket]`。
  - 称呼：`#guestName`，trim 后 1–24 字；为空/过长显示 `#guestNameError` 并聚焦。
  - 成功：`#dialogResult` 可见，标题为 `预约成功 · 编号 ZC-2027-XXXX`（4 位数字；同一输入/票种确定性）；显示 `称呼 · 票种 · 价格 · 说明`。
  - 关闭：`#dialogClose` / `#dialogCancel` / `#dialogDone` / ESC / 点击 backdrop。
- 可访问性：语义化 `header/nav/main/section/footer`、`aria-label`、`aria-controls`/`aria-expanded`、`aria-pressed`、对话框标题、`role=alert`/`role=status`、`:focus-visible`、`prefers-reduced-motion`。
- 交互不得依赖外部库或网络。

## 6. 数据绑定

- `input/content.json` 是唯一文案/日程/票务来源；`reference/tools/sync_content.py` 生成 `reference/src/content.js`；`tests/check.py` 校验一致。
- 不得在 HTML/JS 中硬编码可被数据覆盖的文案（结构标签如 “DATES / VENUE” 除外）。

## 7. 自动化验收（rubric Q 项）

- 桌面/移动整页截图与 `input/reference/*.png` 的对照：
  - MAE ≤ 3（0–255 RGB）、SSIM（256×320，7×7 均匀窗）≥ 0.985、16×20 网格 MAE ≤ 3；
  - 参考实现由同一浏览器/字体生成，因此阈值很紧；解题实现应尽量像素级复刻。
- 关键元素外框（DOM 测量，桌面）：
  - 头部高 84 ± 2；首屏标题左/上/宽/高与参考稿偏差 ≤ 8 px；
  - 日程 4 卡；预约 4 票；移动菜单按钮可见；移动端无横向滚动。
- 参考实现 `tests/check.py` ≥ 65 项全部通过；证据见 `evidence/checks.txt`、`metrics.json`、`screenshots/`、`diff-*.png`。
- 这是“像素级复刻”的硬性标准；不要求 3D、后端、真实支付或真实票务系统。
