# 验收 rubric · 字潮 ZICHAO 2027 官网首页（设计稿像素级复刻 · 专家）

> 判定方式：每项为「是 / 否」；**全部为「是」才通过**。  
> 自动检查：`python tests/check.py`（实测 **157 项**）；证据：`evidence/checks.txt`、`metrics.json`、`screenshots/`、`diff-*.png`、`contact-sheet.png`。  
> 输入设计稿：`input/reference/desktop.png`（1440×3482）、`tablet.png`（768×4420）、`mobile.png`（390×6953）。  
> 容差与尺寸见 `input/design-brief.md` §7。

## V · 视觉（Visual）

| 编号 | 可判定的「是」条件 | 对应检查 |
| --- | --- | --- |
| V1 | 桌面头部：米白底、高 84±2 px、左侧「字」黑底标 + 字潮 ZICHAO 2027、5 项导航（含阵容）、夜间按钮与红色购票按钮；与设计稿一致。 | `layout.desktop.header`、`text.desktop.nav`、`text.desktop.title` |
| V2 | 桌面首屏：左侧「字潮」巨字（字黑、潮红）、副标题、日期/城市/场地 pill、note、双按钮、三列 facts；右侧 2×2 海报卡（4 张），错落排布；与参考稿偏差 ≤ 8 px。 | `layout.desktop.hero_title`、`layout.desktop.posters`、`text.desktop.hero_title`、`text.desktop.hero_dates` |
| V3 | 绿色滚动条（`#0B2B22` 底、米白字、琥珀菱点）位于首屏与日程之间；文案为 ZICHAO 2027 / 城市字体艺术周 / 上海·西岸艺术中心 / 03.12—03.21。 | `metric.desktop.*`、人工对照 |
| V4 | 日程区：h2「日程」+ 5 个筛选按钮 + 4 张海报卡（主视觉/夜场/工作坊/论坛）；标签、日期、地点、blurb 与 `content.json` 一致。 | `text.*.program_dates`、`text.*.program_cards`、`text.*.filters`、`layout.desktop.program` |
| V5 | **阵容区**：h2「阵容」+ 4 张创作者卡（林墨/周野/许澜/沈既白；拉丁名、角色、引言、单字色块）；与设计稿一致。 | `text.*.artists_count`、`text.*.artist_names`、`text.*.artist_roles`、`text.*.artist_monograms`、`layout.desktop.artists` |
| V6 | 预约区：深绿底、h2「预约」、4 票种（三日通票 ¥120 / 夜场票 ¥60 / 工作坊单日 ¥80 / 论坛票 ¥50）；关于区 h2「字潮」与右侧 dl；页脚黑底；与设计稿一致。 | `text.*.tickets`、`layout.desktop.tickets`、`text.*.h2s`、`text.*.footer` |
| V7 | **平板 768**：头部高 72±2、显示「菜单」按钮、桌面导航隐藏；海报 4 列、日程 2 列、阵容 2 列、票务 2 列、关于 2 列；与平板设计稿一致。 | `layout.tablet.*`、`tablet.*` |
| V8 | 移动 390：头部显示「菜单」按钮、桌面导航隐藏；首屏单列、海报 2×2、日程单列、阵容单列、票务单列、关于单列；无横向滚动；与移动设计稿一致。 | `layout.mobile.*`、`mobile.*` |
| V9 | **三视口整页像素**：desktop/tablet/mobile 与对应设计稿的 MAE ≤ 3、SSIM ≥ 0.985、16×20 网格 MAE ≤ 3。 | `metric.desktop.*`、`metric.tablet.*`、`metric.mobile.*` |
| V10 | 默认画面不使用三张整页设计稿作为背景/图片；只能使用 HTML/CSS/SVG 与 `input/assets/posters/` 海报。 | `static.reference_not_in_impl`、`network.no_external_requests` |
| V11 | 页面文案与 `content.json` 逐字一致：标题、导航 5 项、日期、地点、日程 4 项、阵容 4 人、票务 4 项、页脚、弹窗标题；无占位文字/乱码。 | `text.*`、`static.content_json_sync` |

## F · 功能（Functional）

| 编号 | 可判定的「是」条件 | 对应检查 |
| --- | --- | --- |
| F1 | `reference/index.html` 在 `file://` 直接打开；零构建、零外链请求、无控制台错误；三视口整页可渲染。 | `render.*`、`network.no_external_requests`、`console.no_errors` |
| F2 | 导航 5 项可跳转到 `#hero/#program/#artists/#tickets/#about`；移动菜单可开合，点击链接后关闭，ESC 可关。 | `text.*.sections`、`mobile.menu_*` |
| F3 | 日程筛选：全部/主视觉/夜场/工作坊/论坛；点击后只显示对应卡片；`aria-pressed` 同步；「全部」恢复 4 张。 | `filter.*` |
| F4 | 预约对话框：顶部「购票」/首屏「预约购票」/票卡「选择」均可打开；默认票种正确；从票卡打开时预选对应票种。 | `dialog.opens_top`、`dialog.default_ticket`、`dialog.preselect_from_card`、`dialog.hero_opens` |
| F5 | 称呼必填（1–24 字）；空提交显示错误并保持对话框；有效提交显示成功态、编号 `ZC-2027-XXXX`、称呼/票种/价格；可关闭/完成。 | `dialog.required_error`、`dialog.success_*`、`dialog.done_closes`、`dialog.escape_closes` |
| F6 | `content.json` 与 `content.js` 一致；改数据运行 `sync_content.py` 即可更新页面；无需手改 HTML/JS。 | `static.content_json_sync` |
| F7 | 键盘与可访问性：`focus-visible`、skip link、语义化 `header/nav/main/section/footer`、dialog 标题、alert/status、按钮 `aria-pressed`/`aria-expanded`；ESC 关弹窗。 | `a11y.*`、`dialog.escape_closes`、`mobile.menu_escape_closes` |
| F8 | `prefers-reduced-motion` 生效；图片有 alt；字体回退链完整；页面无第三方脚本。 | `a11y.reduced_motion_css`、`static.*`、人工检查 |
| F9 | **主题切换**：点击「夜间」→ `data-theme=dark`、body 背景变为 `rgb(17,17,15)`、按钮文案/`aria-pressed`/`aria-label` 同步；再次点击恢复浅色 `rgb(243,240,229)` 与默认文案。 | `theme.dark_attr`、`theme.dark_bg`、`theme.dark_label`、`theme.dark_aria`、`theme.light_restored`、`theme.light_paper` |
| F10 | **焦点陷阱**：预约对话框内 Shift+Tab / 连续 Tab 都不会逃出对话框；ESC 关闭。 | `focus.trap_back`、`focus.trap_forward`、`focus.escape_closes` |

## Q · 定量（Quantitative）

| 编号 | 可判定的「是」条件 | 对应检查 |
| --- | --- | --- |
| Q1 | 三视口渲染：桌面 1440、平板 768、移动 390；整页高度与参考稿一致（1440×3482、768×4420、390×6953）；无横向溢出。 | `render.*.viewport`、`render.*.matches_reference_height`、`render.*.no_horizontal_overflow` |
| Q2 | 桌面关键盒：header 84±2；hero title 左 ≤80 / 宽 ≥500；poster 宽 ≥500；program 高 >600；artists 高 >400；tickets 高 >400。 | `layout.desktop.*` |
| Q3 | 平板关键盒：header 72±2；hero title 宽 ≥300；poster 宽 ≥500；program 高 >1000；artists 高 >400；tickets 高 >600；日程/票务/阵容 2 列。 | `layout.tablet.*`、`tablet.*_two_columns` |
| Q4 | 移动关键盒与单列：header 68±2；hero title 宽 ≥250；program 高 >1500；artists 高 >500；tickets 高 >800；日程/票务/阵容单列。 | `layout.mobile.*`、`mobile.*_one_column` |
| Q5 | 颜色 token：浅色 paper `#F3F0E5`、ink `#0A0A0A`、red `#A2080A`、green `#0B2B22`、amber `#FF8A3D`；深色 body `#11110F`；背景像素中位色与纸色偏差 ≤ 20/255。 | `color.*.paper_pixels`、`theme.*`、人工检查 `:root` |
| Q6 | 视觉外框/像素：三视口整页截图与设计稿 MAE ≤ 3、SSIM ≥ 0.985、16×20 网格 MAE ≤ 3。 | `metric.*` |
| Q7 | 内容完整性：4 张海报、4 张日程卡、4 位阵容、4 个票种、5 个导航项、4 个 h2（日程/阵容/预约/字潮）+ 弹窗标题；全部来自 `content.json`。 | `text.*.program_cards`、`text.*.poster_cards`、`text.*.artist_*`、`text.*.tickets`、`text.*.nav`、`text.*.h2s` |
| Q8 | 自动检查 **157 项**全部通过；`evidence/` 包含三视口截图、diff、contact sheet、metrics、checks。 | `evidence/checks.txt`、`evidence/metrics.json` |

## S · 来源与合规（Source / License）

| 编号 | 可判定的「是」条件 | 对应检查 |
| --- | --- | --- |
| S1 | 四张海报来自本机 MOSS-Image（`input/assets/posters/prompts.json` 记录 prompt/seed/模型/采样）；三张设计稿为本题参考实现截图；来源可追溯。 | `sources.prompts`、人工检查 `SOURCES.md` |
| S2 | 字体为 SIL OFL 1.1 的 Noto Serif SC / Noto Sans SC；仓库含 OFL 文本；未使用未授权字体/图片。 | 人工检查 `reference/assets/fonts/OFL-*.txt` |
| S3 | `LICENSE` 与 `SOURCES.md` 明确覆盖 **AI 训练、评测与改写加工**（training / evaluation / modify）。 | `sources.training_eval_modify`、`license.file` |
| S4 | 所有品牌、活动、人物、阵容、数据、票务均为虚构；无真实生产数据、有效凭证、个人隐私或无权对外交付的第三方内容；无真实支付。 | 人工检查 `TASK.md` / `SOURCES.md` |
| S5 | 提供 `identify.py` 指纹，覆盖内容/三张设计稿/海报；可用于跨题去重。 | `identify.fingerprint` |
| S6 | 场景为「设计稿像素级复刻」，官网首页专家版 + R1→R2 + 三视口 + 阵容/主题/焦点陷阱；选题、文案、配色、版式为本单原创，不与其他单重复。 | 人工检查 `TASK.md`、`identify.py` |

## 通过线

- 全部 V / F / Q / S 项均为「是」→ **通过**。
- 任一 V / Q 项为「否」→ 不通过（视觉/定量未达标）。
- 任一 F 项为「否」→ 不通过（不可运行/不可验证）。
- 任一 S 项为「否」→ 不通过（来源/授权不合规）。
- 任何一项无法判定为「是」时，按「否」处理，并记录在验收意见中；修正后复验。
