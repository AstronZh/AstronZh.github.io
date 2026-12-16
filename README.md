# Ewan的神奇Tools

GitHub Pages 个人工具站：https://zhaoyuhang.github.io

## 页面

- `index.html` — 单文件入口页，内含两套牌卡学习工具，点击顶部品牌名按钮互相切换：
  - **雷诺曼**：36 张古典雷诺曼牌（1799 年 Hechtel 原版，公共领域），意象/核心词/塔罗对应 + 牌阵抽牌
  - **塔罗**：78 张韦特塔罗牌（Rider-Waite-Smith），正位/逆位牌义 + 塔罗牌阵抽牌
- 纯 HTML/CSS/JS 单文件，零外部依赖，牌面图片以 base64 内嵌

## 维护

源码在 `src/`。**不要直接编辑 index.html**，改 `src/template.html` 后重新构建：

```bash
python src/build.py
```

脚本会把 `src/cards/`（雷诺曼 36 张 webp）和 `src/tarot_cards/`（塔罗 78 张 jpg）转成 base64，注入模板，生成根目录 `index.html`。牌义数据写在 `src/template.html` 的 `CARDS` / `TAROT_CARDS` 两个数组里。

如需替换牌面图：保持文件名一致放进对应目录再重建。改动后 `git add` 并提交即可发布。
