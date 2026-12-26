# 字潮 ZICHAO 2027 · 官网首页设计稿复刻题包

> **ClawHunt B1 Visual Coding 数据采集 · 参考设计复刻 · 设计稿像素级复刻（中等）**
> 一单一道题：原始需求（R1→R2） + 输入素材（桌面/移动设计稿 + 4 张海报 + 数据 + 设计规范） + 参考成品（零依赖 HTML/CSS/JS + 交互） + 可判定 rubric + 自动检查与证据 + 来源授权。

- 仓库：<https://github.com/SuCrispy/clawhunt-zichao-site>
- 实时预览（GitHub Pages）：<https://sucrispy.github.io/clawhunt-zichao-site/reference/index.html>
- 输入设计稿：`input/reference/desktop.png`、`input/reference/mobile.png`
- 参考实现：`reference/index.html`
- 题目指纹：`python identify.py`
- 自检：`python tests/check.py`

## 这个题包是什么

「字潮 ZICHAO 2027 城市字体艺术周」是虚构活动。设计部交付了官网首页的桌面（1440）与移动（390）两张整页设计稿，以及四张 MOSS-Image 生成的海报素材。题目要求解题者用 HTML / CSS / 原生 JS **像素级复刻**设计稿，并实现日程筛选、预约对话框、移动菜单与可访问性。

本包交付四部分：原始需求（R1 首屏 → R2 整页/移动/交互）、输入素材（两张设计稿 + 四张海报 + content.json + design-brief.md）、参考成品（`reference/`）、验收 rubric（`rubric.md`）；另附来源授权、自动检查与证据。

## 目录

```
zichao-site/
├── TASK.md                    原始需求（R1 → R2，含环境/交付/验收/授权）
├── rubric.md                  验收 rubric（V/F/Q/S，逐项是/否 + 测试名）
├── README.md                  本文件
├── SOURCES.md                 设计稿/海报/字体/代码的来源与授权
├── LICENSE                    MIT（代码）+ CC BY 4.0 + AI 训练/评测/改写授权
├── identify.py                题目指纹/去重
├── input/
│   ├── reference/             desktop.png（1440×2956）/ mobile.png（390×5629）
│   ├── assets/posters/        poster-main/night/workshop/forum.png + prompts.json
│   ├── content.json           文案/导航/首屏/日程/票务/页脚唯一来源
│   ├── design-brief.md        版式、颜色、字号、断点、交互、像素验收规范
│   └── README.md              数据字典
├── reference/
│   ├── index.html             官网首页（首屏/日程/预约/关于/页脚/dialog/移动菜单）
│   ├── src/                   styles.css / app.js / content.js（生成）
│   ├── tools/sync_content.py
│   ├── assets/fonts/          Noto Serif SC Black + Noto Sans SC（OFL 1.1）
│   └── README.md
├── tests/check.py             自动检查（Playwright + Pillow + NumPy）
└── evidence/                  checks.txt / metrics.json / screenshots / diff / contact sheet
```

## 快速开始

```bash
# 1) 直接看参考页（任意 Chromium / Edge；无需构建）
#    打开 reference/index.html
#    或
python -m http.server 8000
#    → http://127.0.0.1:8000/reference/index.html

# 2) 修改数据后重新绑定（可选）
python reference/tools/sync_content.py

# 3) 自动检查（截图/像素对照/交互/证据）
python tests/check.py
```

依赖：Python 3.11+、Playwright（`channel="msedge"` 或 `"chrome"`）、Pillow、NumPy。参考页本身零依赖。本机实测：Windows 11、Edge、Python 3.12、Playwright 1.65、Pillow 12.3、NumPy 2.3。

## 参考实现要点

- **桌面 1440 / 移动 390**：头部、首屏（字潮巨字 + 2×2 海报）、绿色滚动条、日程 4 卡 + 5 筛选、预约 4 票、关于、黑底页脚。
- **交互**：日程筛选（`aria-pressed` + `hidden`）；预约 `<dialog>`（预选票种、称呼 1–24 字校验、成功态编号 `ZC-2027-XXXX`）；移动菜单（`aria-expanded`、链接/ESC 关闭）。
- **数据绑定**：`input/content.json` → `reference/src/content.js`；改数据后只需 `sync_content.py`。
- **可访问性**：语义化结构、skip link、`aria-*`、`focus-visible`、`prefers-reduced-motion`、图片 alt、alert/status。
- **像素对照**：`tests/check.py` 将整页截图与 `input/reference/desktop.png` / `mobile.png` 比较（MAE / SSIM / 16×20 网格）；参考实现通过严格阈值。
- **不使用整页设计稿**：默认页面只用 HTML/CSS/SVG + 四张海报；不把整页截图贴成背景。
- **来源**：四张海报由本机 MOSS-Image 生成；设计稿与代码为本题原创；字体 OFL 1.1。

## 自动检查与证据

`python tests/check.py` 覆盖：

- 必填文件、`content.json`/`content.js` 一致、设计稿尺寸；
- 桌面/移动整页截图、与设计稿高度一致、无横向溢出、无控制台错误、无外部请求；
- 像素对照：MAE ≤ 3、SSIM ≥ 0.985、16×20 网格 MAE ≤ 3；
- 文本/导航/日程/票务/页脚/弹窗标题/筛选标签逐字一致；
- 关键盒（header/hero/posters/program/tickets）与移动单列/菜单；
- 筛选 5 态、预约对话框（打开/默认票/预选/必填错误/成功/编号/关闭/ESC）、移动菜单（开/链接关/ESC 关）；
- 可访问性 CSS/DOM、整页设计稿不在实现中、来源/授权/指纹。

检查结果写入 `evidence/checks.txt`；指标写入 `evidence/metrics.json`；截图在 `evidence/screenshots/`；`evidence/contact-sheet.png` 为桌面/移动并排；`evidence/diff-*.png` 为 参考 / 代码 / 差值。

| 视口 | MAE | SSIM(256×320) | 网格 MAE(16×20) | 截图尺寸 |
| --- | --- | --- | --- | --- |
| desktop | 0.0 | 1.0 | 0.0 | 1440×2956 |
| mobile | 0.0 | 1.0 | 0.0 | 390×5629 |

`python tests/check.py` 实测 **96/96 通过**；完整记录见 `evidence/checks.txt`。

> 像素阈值见 `rubric.md` Q4 与 `input/design-brief.md` §7；输入设计稿由本包参考实现生成，因此在同一浏览器/字体下 MAE=0、SSIM=1.0；跨浏览器/字体会产生差异，最终验收仍对照设计稿目检。

## 环境与限制

- 参考页面向现代 Chromium / Edge；Firefox / Safari 未逐像素验证。
- 预约/票务为纯前端演示，不含真实支付、票务或后端。
- 设计稿是本包参考实现的截图；像素对照是“同浏览器/字体”的严格验收，换环境会产生差异。
- 四张海报为 MOSS-Image 生成的虚构素材；海报底部 AI 小字不作为页面文案来源。

## 授权

- 代码：MIT；题面/设计稿/海报/文档/数据：CC BY 4.0；并额外授权 AI 训练、评测与改写加工。
- 字体：SIL OFL 1.1。
- 完整条款见 `LICENSE` 与 `SOURCES.md`。

## 与 ClawHunt 的关系

本包是为 ClawHunt B1 Visual Coding「参考设计复刻 · 设计稿像素级复刻」数据采集项制作的题目包；交付时把公开仓库地址 + 本次工单对应的 commit 提交到平台，并按 `rubric.md` 验收。所有内容为虚构，不包含真实客户数据。
