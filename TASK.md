# 字潮 ZICHAO 2027 · 官网首页（Visual Coding · 设计稿像素级复刻 · 中等）

> 题目包类型：ClawHunt B1 Visual Coding 数据采集 · 参考设计复刻 · 设计稿像素级复刻  
> 难度：中等  
> 视口：桌面 1440 × 900；移动 390 × 844  
> 交付：可运行、可交互、可渲染的网页参考成品 + 完整题包（原始需求 / 输入素材 / 参考成品 / rubric）  
> 所有品牌、活动、人物、数据均为虚构；素材授权覆盖 AI 训练、评测与改写加工。

## 0. 背景

「字潮 ZICHAO 2027 城市字体艺术周」是虚构的城市字体活动。设计部已经交付了官网首页的两张锁定设计稿：

- `input/reference/desktop.png`：桌面 1440 宽度的整页设计稿（含首屏 / 日程 / 预约 / 关于 / 页脚）；
- `input/reference/mobile.png`：移动 390 宽度的整页设计稿（含折叠菜单、单列日程与票务）；
- `input/assets/posters/`：四张官方海报（主视觉 / 夜场 / 工作坊 / 论坛，MOSS-Image 生成）；
- `input/content.json`、`input/design-brief.md`：文案、日期、日程、票务与版式规范。

请用**代码**像素级复刻这两张设计稿：零依赖 HTML / CSS / 原生 JS，打开 `reference/index.html` 即可运行，并实现设计稿中的交互。

> 参考稿是视觉目标，不是实现：默认页面不得把 `desktop.png` / `mobile.png` 整页设计稿贴成背景或 `<img>`；请用 HTML / CSS / SVG 重绘，海报素材可以使用 `input/assets/posters/`。参考成品与参考稿的像素对照由 `tests/check.py` 自动验证。

## 1. 需求演进

### R1 · 首轮委托（2027-02-18，邮件）

> 先把官网首屏做出来：桌面 1440 宽，米白纸色、黑「字」红「潮」；左边大标题 + 日期地点 + 「查看日程 / 预约购票」，右边四张海报；顶部品牌、导航与购票按钮。设计稿见 `input/reference/desktop.png` 的首屏部分，先按这个还原。

### R2 · 评审反馈与改稿（2027-02-24，现行口径）

> 首屏方向可以，但官网不能只有首屏。请按下面扩展，并按 `input/reference/desktop.png` / `mobile.png` 像素级还原：
>
> 1. 完成整页：首屏 → 绿色滚动条 → **日程**（4 张卡片 + 全部/主视觉/夜场/工作坊/论坛筛选）→ **预约**（4 个票种 + 弹窗预约）→ **关于** → 页脚。
> 2. 桌面 1440 与移动 390 两个视口都要还原：移动端显示折叠菜单；日程、票务、关于在移动端单列排布；不得出现横向滚动。
> 3. 预约交互：点击顶部「购票」、首屏「预约购票」或任一票种的「选择」按钮打开 `<dialog>`；默认选中对应票种；称呼必填（1–24 字）；提交后显示「预约成功 · 编号 ZC-2027-XXXX」；可关闭 / 取消。
> 4. 日程筛选：点击筛选按钮后只显示对应主题的日程卡片，`aria-pressed` 同步；「全部」恢复 4 张。
> 5. 可访问性：语义化标题/导航/按钮/表单/对话框；`focus-visible` 样式；`prefers-reduced-motion`；支持键盘操作；移动菜单可用按钮开合。
> 6. 数据：文案、日期、日程、票务、页脚全部来自 `input/content.json`；不得在 HTML/JS 里硬编码来绕过数据。
> 7. 参考页必须零依赖、零构建、无外链网络请求；`file://` 可直接打开。
> 8. 像素验收：整页截图与 `input/reference/desktop.png` / `mobile.png` 进行 MAE / SSIM / 16×20 网格对比；关键元素外框与设计稿偏差控制在容差内（见 rubric Q5、Q6）。

### 本轮最终交付目标

按 R2 与 `input/design-brief.md` 完成 `reference/` 中的可运行参考实现：

1. `reference/index.html`：完整官网首页（首屏 / 日程 / 预约 / 关于 / 页脚 / 预约对话框 / 移动菜单）；
2. `reference/src/styles.css`、`src/app.js`、`src/content.js`（由 `input/content.json` 生成）；
3. `reference/tools/sync_content.py`；
4. `tests/check.py` 与 `evidence/`：桌面 + 移动整页截图、像素对比、关键外框、交互与证据；
5. `rubric.md`、`README.md`、`SOURCES.md`、`LICENSE`、`identify.py`。

## 2. 输入素材

| 文件 | 用途 |
| --- | --- |
| `input/reference/desktop.png` | 桌面 1440 宽整页设计稿（锁定） |
| `input/reference/mobile.png` | 移动 390 宽整页设计稿（锁定） |
| `input/assets/posters/poster-*.png` | 四张官方海报（主/夜场/工作坊/论坛），页面可引用 |
| `input/assets/posters/prompts.json` | 四张海报的 MOSS 生成记录 |
| `input/content.json` | 活动信息、导航、首屏、日程、票务、页脚文案的唯一来源 |
| `input/design-brief.md` | 版式、颜色、字号、断点、交互、像素验收规范 |
| `input/README.md` | 数据字典与素材说明 |

## 3. 交付物与接口约定

- **默认页**：`reference/index.html`，桌面 / 移动响应式；无构建步骤。
- **数据**：`input/content.json` → `reference/src/content.js`（`reference/tools/sync_content.py` 生成）。
- **默认画面**：不得使用 `input/reference/desktop.png` / `mobile.png` 作为整页背景/图片；只能用 HTML/CSS/SVG 和 `input/assets/posters/` 素材。
- **字体**：`reference/assets/fonts/` 内 Noto Serif SC Black、Noto Sans SC Regular/Bold（SIL OFL 1.1）。
- **交互**：日程筛选、预约对话框（含验证与成功态）、移动菜单；键盘与 `focus-visible`；`prefers-reduced-motion`。
- **网络**：零外部请求；`file://` 可直接打开。
- **唯一性**：本包为原创选题；`identify.py` 输出题目指纹，供跨题去重。

## 4. 环境与依赖

- 参考页：任意现代 Chromium / Edge；无需 Node 构建。
- 检查：Python 3.11+、Playwright（Chromium 或 Edge）、Pillow、NumPy；不需要 pytest。
- 本机实测：Windows 11、Edge（Playwright channel=msedge）、Python 3.12、Playwright 1.65、Pillow 12.3、NumPy 2.3。
- 字体随 `reference/assets/fonts/` 提供；构建/检查不联网。

## 5. 验收

验收方按 `rubric.md` 逐项判定（每项为「是 / 否」，全部为「是」即通过），并用 `python tests/check.py` 与关键像素/DOM 测量复核。像素对照的输入为 `input/reference/desktop.png` 与 `mobile.png`。

## 6. 素材与授权约定

- 站点设计稿（`desktop.png` / `mobile.png`）与本参考实现为本题原创；海报素材来自本机 MOSS-Image，全部为虚构内容。
- 授权覆盖 AI 模型训练、评测与改写加工；详见 `SOURCES.md` 与 `LICENSE`。
- 不得包含真实生产数据、有效凭证、个人隐私或无权对外交付的第三方内容；字体使用 SIL OFL 1.1 的 Noto Serif SC / Noto Sans SC 并附许可证。

## 7. 周期与修改

- 交付期：中标后 48 小时内提交完整公开仓库；平台交付窗口 72 小时。
- 含 2 轮小改：不改变信息架构、设计语言与数据契约的前提下，可调整文案、颜色微调、交互细节与补充自测。
- 改信息架构、换设计语言、改数据字段或新增页面视为新需求，另行评估。
