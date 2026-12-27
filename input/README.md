# input/ 数据字典与素材说明

## 文件

| 路径 | 内容 |
| --- | --- |
| `content.json` | 唯一数据源：活动信息、导航、首屏、日程、**阵容**、票务、**主题**、弹窗、页脚文案。 |
| `design-brief.md` | 版式、颜色、字号、断点、阵容、主题、焦点陷阱、可访问性与像素验收规范（R2 专家版锁定）。 |
| `reference/desktop.png` | 桌面 1440 宽整页设计稿（1440 × 3482，锁定）。 |
| `reference/tablet.png` | 平板 768 宽整页设计稿（768 × 4420，锁定）。 |
| `reference/mobile.png` | 移动 390 宽整页设计稿（390 × 6953，锁定）。 |
| `assets/posters/poster-main.png` | 主视觉海报，MOSS-Image 生成，1024 × 1280。 |
| `assets/posters/poster-night.png` | 夜场海报。 |
| `assets/posters/poster-workshop.png` | 工作坊海报。 |
| `assets/posters/poster-forum.png` | 论坛海报。 |
| `assets/posters/prompts.json` | 四张海报的生成 prompt / seed / 模型与采样参数。 |

## content.json 字段

- `task`：标题、场景、视口信息（桌面 1440×900；平板 768×1024；移动 390×844）。
- `event`：活动名、英文名、年份、副标题、tagline、城市、场地、英文场地、日期。
- `nav[]`：顶部/移动导航项（label/href）。
- `hero`：eyebrow、标题、副标题、日期、地点、主/次按钮、note。
- `program`：eyebrow、标题、`filters[]`、`items[]`（id/kind/label/date/venue/poster/blurb）。
- `artists`：eyebrow、标题、说明、`items[]`（id/name/latin/role/quote/monogram/tone）——4 位虚构创作者。
- `theme`：`toLight/toDark/ariaLight/ariaDark` 主题按钮文案。
- `tickets`：eyebrow、标题、说明、`items[]`（id/name/price/note）、弹窗标题、确认按钮、成功前缀。
- `footer`：左/中/右/说明。
- `copyNotes`：设计与素材说明。

## 参考稿与素材的来源

- 四张海报由本机 ComfyUI 0.42.5 的 MOSS-Image 生成（`moss_image_sft_int8_convrot` + `qwen3.5_9b_heretic_bf16` + `flux2-vae_small`），1024×1280，25 步，`er_sde` / simple，cfg 2.5；seed：main 20261227、night 20261228、workshop 20261229、forum 20261230；prompt 见 `assets/posters/prompts.json`。全部为虚构设计稿。
- `reference/desktop.png` / `mobile.png` 是本包参考实现的两张整页设计稿（由参考实现截图锁定）；它们是**输入设计稿**，不是实现：解题者必须用 HTML/CSS/SVG 重绘，不得把整页截图贴进页面。海报素材可以作为页面内容使用。
- `content.json` 中的文案/日期/地点/票务与 `design-brief.md` 是锁定口径；海报底部少量 AI 生成错字不复制。
- 所有内容为虚构；不含真实生产数据、联系方式、凭证或隐私。授权覆盖 AI 训练、评测与改写加工，详见 `../SOURCES.md` 与 `../LICENSE`。

## 字体

`reference/assets/fonts/` 随包提供：

- `NotoSerifSC-Black.otf`（标题）
- `NotoSansSC-Regular.otf`、`NotoSansSC-Bold.otf`（信息文字）
- 许可证：`OFL-NotoSerifSC.txt`、`OFL-NotoSansSC.txt`（SIL Open Font License 1.1）

## 重建数据绑定

修改 `content.json` 后运行：

```bash
python reference/tools/sync_content.py
```

会重新生成 `reference/src/content.js`；`tests/check.py` 会检查两者一致。
