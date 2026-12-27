# 设计规范 · 字潮 ZICHAO 2027 官网首页（设计稿像素级复刻 · 专家）

> 本文件是 R2 专家版锁定口径。文案/日期/日程/阵容/票务/主题以 `input/content.json` 为准；版式以 `input/reference/desktop.png`、`tablet.png`、`mobile.png` 为准，本文件给出可复现的关键尺寸与交互。
> 所有品牌、活动、人物与数据均为虚构。

## 1. 画布与参考稿

- 桌面：视口 **1440 × 900**；整页 `input/reference/desktop.png` = 1440 × 3482。
- 平板：视口 **768 × 1024**；整页 `input/reference/tablet.png` = 768 × 4420。
- 移动：视口 **390 × 844**；整页 `input/reference/mobile.png` = 390 × 6953。
- 参考稿是整页截图，包含：头部、首屏、绿色滚动条、日程、**阵容**、预约、关于、页脚。
- 参考稿由本包参考实现生成并锁定；默认状态：浅色主题、全部日程可见、预约对话框关闭、移动菜单关闭。默认页面不得直接使用整页参考稿图片。

## 2. 色彩与字体

| Token | 浅色 | 深色（`data-theme="dark"`） | 用途 |
| --- | --- | --- | --- |
| paper | `#F3F0E5` | `#11110F` | 页面/卡片底色 |
| ink | `#0A0A0A` | `#F3F0E5` | 正文、线条 |
| red | `#A2080A` | `#FF6B5E` | 「潮」、强调、主按钮 |
| green | `#0B2B22` | `#0B2B22` | 滚动条、预约区、深色页脚 |
| amber | `#FF8A3D` | `#FF8A3D` | 预约区价格、滚动条分隔符 |
| muted | `#5F5A4F` | `#B8B2A6` | 次级文字 |

- 标题：**Noto Serif SC Black**；信息：**Noto Sans SC** Regular/Bold；字体在 `reference/assets/fonts/`（SIL OFL 1.1）。
- 默认浅色；点击 `#themeToggle` 切换 `html[data-theme="dark"]`，按钮文案/`aria-pressed`/`aria-label` 同步；再次点击恢复浅色。

## 3. 桌面版式（1440）

- 容器 `width: min(1280px, calc(100% - 96px))`；头部 84 px；导航 **5 项**（主视觉/日程/阵容/票务/关于）+ 夜间按钮 + 红色购票。
- 首屏：双列（1.07fr / .93fr）；左：eyebrow、`字潮` 318 px、副标题 38、pill、note、按钮、facts；右：2×2 海报卡（错落 28/-12/16 px）。
- 绿色滚动条；日程：h2「日程」82 px、5 筛选、4 列卡。
- **阵容**：h2「阵容」82 px；4 列卡（编号、单字色块 82×104、姓名 28 px + 拉丁名、角色、引言）；卡片边 1 px；单字色块按 tone：red/green/amber/ink。
- 预约：深绿底；h2「预约」92 px；2×2 票务卡。
- 关于：h2「字潮」118 px；双列；页脚黑底。

## 4. 平板版式（768，专家新增）

- 断点 `min-width: 640px and max-width: 1100px`；容器 `calc(100% - 64px)`；头部 72 px；隐藏桌面导航，显示「菜单」按钮。
- 首屏单列；标题 220 px；海报 **4 列**横排；facts 3 列；按钮等宽。
- 日程 **2 列**；阵容 **2 列**；预约区单列、票务 **2 列**；关于 **2 列**；页脚正常流。
- 页面不得横向滚动。

## 5. 移动版式（390）

- `max-width: 900px`；容器 `calc(100% - 40px)`；头部 68 px；隐藏桌面导航，显示「菜单」按钮。
- 首屏单列；标题 176 px；海报 2×2；日程单列；阵容单列；票务单列；关于单列；页脚堆叠。
- 无横向滚动。

## 6. 交互

- 导航：5 个锚点；移动菜单点击链接/ESC 关闭。
- 日程筛选：`[data-filter]`；`aria-pressed`；卡片 `hidden`；默认全部。
- 预约：顶部/首屏/票卡打开 `<dialog>`；默认票种；称呼 1–24 字校验；成功 `预约成功 · 编号 ZC-2027-XXXX`；关闭方式同困难版（关闭/取消/完成/ESC/backdrop）。
- **焦点陷阱**：`dialog` 内 Tab/Shift+Tab 在可见控件间循环，不逃出；成功后只在关闭/完成按钮间循环。
- **主题**：`#themeToggle`；`data-theme=dark`；深色下所有区块可读（页脚改为绿底）。
- 可访问性：语义化结构、`aria-label`/`aria-controls`/`aria-expanded`/`aria-pressed`、dialog 标题、alert/status、`:focus-visible`、`prefers-reduced-motion`；阵容 section 有标题。
- 不依赖外部库/网络。

## 7. 数据绑定

- `input/content.json` 是唯一来源（含 `artists` 与 `theme` 标签）；`sync_content.py` 生成 `content.js`；`tests/check.py` 校验一致。
- 不得硬编码可被数据覆盖的文案（结构标签如 DATES/VENUE 除外）。

## 8. 自动化验收（rubric Q 项）

- 三视口整页截图与 `input/reference/*.png` 对照：MAE ≤ 3、SSIM（256×320，7×7）≥ 0.985、16×20 网格 MAE ≤ 3。
- 关键盒：桌面 header 84±2；平板 header 72±2；移动 header 68±2；hero title 宽（桌面 ≥500 / 平板 ≥300 / 移动 ≥250）；平板/移动单列与双列规则。
- 内容：4 张海报、4 张日程卡、4 位阵容、4 个票种、5 个导航项、4 个 h2（日程/阵容/预约/字潮）。
- 交互：筛选 5 态、弹窗（打开/预选/必填/成功/关闭/ESC）、移动菜单（开/链接关/ESC）、主题切换（深/浅）、焦点陷阱（前/后）。
- 参考实现 `tests/check.py` **157 项**全部通过；证据见 `evidence/checks.txt`、`metrics.json`、`screenshots/`、`diff-*.png`、`contact-sheet.png`。
- 不要求 3D、后端、真实支付或真实票务系统。
