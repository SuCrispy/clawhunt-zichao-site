# 来源、授权与合规 · 字潮 ZICHAO 2027 官网首页题包

## 1. 设计稿与海报素材

- **站点设计稿**：`input/reference/desktop.png`（1440×3482）、`input/reference/tablet.png`（768×4420）、`input/reference/mobile.png`（390×6953）是本包参考实现的三张锁定整页截图；它们由本题参考实现生成，作为「设计稿像素级复刻·专家」的输入。参考实现 `reference/` 由 HTML / CSS / 原生 JS 重绘，默认页面不使用这三张整页截图；仅使用 `input/assets/posters/` 的四张海报作为内容素材；阵容四位创作者均为虚构。
- **四张海报**：`input/assets/posters/poster-main.png`、`poster-night.png`、`poster-workshop.png`、`poster-forum.png` 由本机 **MOSS-Image** 生成（ComfyUI 0.42.5；`moss_image_sft_int8_convrot` + `qwen3.5_9b_heretic_bf16` + `flux2-vae_small`；1024×1280；25 步；`er_sde` / simple；cfg 2.5；seed 20261227/20261228/20261229/20261230；prompt 见 `input/assets/posters/prompts.json`）。全部为虚构设计稿，不包含真实人物、真实品牌、真实活动或生产数据。
- **AI 生成瑕疵**：四张海报底部少量小字可能带有生成模型瑕疵（前版包已按正确文案处理）；本官网只把海报作为视觉内容使用，页面文案/日期/日程/票务一律以 `input/content.json` 为准。
- 网站设计稿中的「字潮 ZICHAO 2027」「西岸艺术中心」等均为虚构；不含真实客户数据。

## 2. 字体

| 字体 | 文件 | 来源 | 许可证 |
| --- | --- | --- | --- |
| Noto Serif SC Black | `reference/assets/fonts/NotoSerifSC-Black.otf` | [googlefonts/noto-cjk](https://github.com/googlefonts/noto-cjk) | SIL Open Font License 1.1；见 `OFL-NotoSerifSC.txt` |
| Noto Sans SC Regular / Bold | `reference/assets/fonts/NotoSansSC-Regular.otf`、`NotoSansSC-Bold.otf` | Google Noto（本机 Windows 字体目录） | SIL Open Font License 1.1；见 `OFL-NotoSansSC.txt` |

字体随仓库提供，供离线渲染；OFL 允许嵌入、再分发与商业使用，须保留许可证与版权声明。除这两个字体外，未使用其他字体文件。

## 3. 代码与工具

- `reference/index.html`、`reference/src/styles.css`、`reference/src/app.js`、`reference/src/content.js`（生成）、`reference/tools/sync_content.py`、`tests/check.py`、`identify.py`：本题原创代码（2026-12-27）。
- 参考页**零第三方运行时依赖**：不引入框架、CDN、远程字体或远程图片；只用 HTML / CSS / 原生 JS。
- 离线检查工具（不随仓库捆绑）：Playwright（Apache-2.0）、Pillow（HPND）、NumPy（BSD-3-Clause）。各自保留许可证。
- 参考实现未从其他仓库复制代码；`tests/check.py` 的 SSIM / 网格误差为本题自行实现。

## 4. 授权范围（覆盖训练、评测与改写）

- **代码**（`reference/`、`tests/`、`identify.py`）：**MIT License**；详见 `LICENSE`。
- **题面、设计稿、参考海报、说明文档、数据、证据**（`TASK.md`、`input/`、`rubric.md`、`README.md`、`SOURCES.md`、`evidence/`）：**CC BY 4.0**，并**额外明确授权**用于 AI 模型的 **training（训练）、evaluation（评测）与 modification / modify（改写加工）**，包括训练数据制备、模型评测、再标注、再创作与衍生作品；非独占、全球、免版税。
- 允许对设计稿、文案、版式、代码进行改写、翻译、重排、再分发；保留来源说明与许可证文本（CC BY 4.0 署名）。用于模型训练/评测时，建议以本仓库 URL 与 `SOURCES.md` 作为署名来源。
- 字体按其 OFL 1.1 授权，不因本仓库声明而改变。
- 用于商业产品前，请自行确认所在司法辖区对 AI 训练数据与合成内容的要求；本包不包含真实个人信息或第三方版权素材。

## 5. 不包含的内容

- 不含真实人物、真实品牌、真实活动、真实生产数据、联系方式、有效凭证、个人隐私。
- 不含未获授权的第三方图片、字体、音乐、商标或代码。
- 不含真实票务、支付、后端、用户账户或订单系统；预约弹窗为纯前端演示，不产生真实付款或预约。
- 不含对任何真实活动、品牌或地点的暗示或背书。

## 6. 引用

- ClawHunt（平台）：https://clawhunt.store
- Noto CJK 字体仓库：https://github.com/googlefonts/noto-cjk
- MOSS-Image（本地部署）：本机 ComfyUI 环境；模型/参数见 `input/assets/posters/prompts.json`。

如对授权范围有疑问，请以 `LICENSE` 与 `SOURCES.md` 为准。
