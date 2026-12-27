# reference/ · 参考实现说明

零依赖 HTML / CSS / 原生 JS 的官网首页参考实现。打开 `index.html` 即可；不需要 Node、构建工具或网络。

## 快速使用

```bash
# 直接打开（Chromium / Edge）
# file:///.../reference/index.html

# 或本地静态服务器
python -m http.server 8000
# → http://127.0.0.1:8000/reference/index.html
```

- 三视口：桌面 1440 × 900；平板 768 × 1024；移动 390 × 844。
- 页面默认状态：**浅色主题**、全部日程可见、预约对话框关闭、移动菜单关闭；`input/reference/desktop.png` / `tablet.png` / `mobile.png` 是三张锁定设计稿。
- 字体：`assets/fonts/` 下 Noto Serif SC Black / Noto Sans SC（OFL 1.1）。
- 海报：`../input/assets/posters/` 下四张海报素材（MOSS-Image 生成，见 `prompts.json`）；默认页面只引用四张海报，不引用整页设计稿。

## 文件

| 文件 | 作用 |
| --- | --- |
| `index.html` | 语义化页面骨架（header / main / sections / footer / dialog） |
| `src/styles.css` | 版式、颜色、字体、断点、可访问性、交互样式 |
| `src/app.js` | 数据绑定、导航/海报/日程/**阵容**/票务渲染、筛选、预约对话框（含焦点陷阱）、移动菜单、**主题切换** |
| `src/content.js` | **自动生成**自 `../input/content.json`，不要手改 |
| `tools/sync_content.py` | 生成 `src/content.js` |
| `assets/fonts/` | Noto Serif SC / Noto Sans SC（OFL 1.1） |

## 实现要点

- **数据绑定**：`content.json` 是文案/日程/阵容/票务/主题/页脚的唯一来源；`app.js` 通过 `[data-bind]` 与渲染函数注入；`tests/check.py` 校验 `content.js` 与 `content.json` 一致。
- **版式**：桌面容器 1280；头部 84；首屏双列；海报 2×2 错落；绿色滚动条；日程 4 列；阵容 4 列；预约 2×2；**平板 768** 海报 4 列 / 日程 2 列 / 阵容 2 列 / 票务 2 列；移动断点 900 单列。
- **交互**：
  - 日程筛选：`[data-filter]` → `hidden` + `aria-pressed`；
  - 预约：原生 `<dialog>`；预选票种；称呼 1–24 字校验；成功态 `预约成功 · 编号 ZC-2027-XXXX`；**显式焦点陷阱**（Shift+Tab/Tab 循环）；
  - 移动菜单：`#menuToggle` + `#mobileNav`；点击链接 / ESC 关闭；
  - 主题：`#themeToggle` 切换 `html[data-theme="dark"]`，同步文案 / `aria-pressed` / `aria-label`；默认浅色，不持久化。
- **可访问性**：语义化结构、`aria-*`、`focus-visible`、`prefers-reduced-motion`、skip link、图片 alt、`role=alert/status`。
- **确定性**：预约编号由称呼 + 票种字符串哈希得到，同一输入得到同一编号；无随机数、无外链。
- **参考稿不复用**：默认页面不使用 `input/reference/desktop.png` / `tablet.png` / `mobile.png`；设计稿只作为输入对照。

## 运行检查

```bash
python tools/sync_content.py
python ../tests/check.py
```

`tests/check.py` 会截取桌面/平板/移动整页、与 `input/reference/` 对照、跑筛选/弹窗（含焦点陷阱）/移动菜单/主题切换，并写入 `../evidence/`（实测 157 项）。

## 已知限制

- 只面向 Chromium / Edge；Firefox / Safari 未逐像素验证。
- 预约/票务为纯前端演示，不产生真实付款、真实票务或后端记录。
- 字体采用随包 Noto 字体；系统回退字体会改变像素对照结果。
- 设计稿为本题参考实现截图；像素阈值（MAE ≤ 3、SSIM ≥ 0.985）是“同一浏览器/字体下”的严格对照，跨浏览器会放宽。
- 四张海报为 MOSS-Image 生成的虚构素材；底部少量 AI 小字不作为页面文案来源。
