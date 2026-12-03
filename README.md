# cream-editorial-style

中文 | [English](README.en.md)

一个 Claude Code skill：根据一个主题写出一篇文章，并排版成一个独立的 HTML 页面。页面是安静的编辑风格：米色底、衬线标题、窄阅读栏、剪纸风格的题图，以及带陶土色点缀的 SVG 图表。支持中文和英文。

> **非官方项目。** 本项目与 Anthropic 没有任何关联，也未获其认可或授权。“Claude”和“Anthropic”是 Anthropic, PBC 的商标，此处仅用于说明风格的灵感来源和本 skill 的运行环境。

## 效果展示

下面这篇文章由一句话的要求生成：自动驾驶普及之后，买车、停车、城市大小和拥堵会怎样变化。完整页面在 [`examples/autonomous-driving.zh-CN.html`](examples/autonomous-driving.zh-CN.html)，下载后用浏览器打开即可。同一篇文章的英文版在 [`examples/autonomous-driving.en.html`](examples/autonomous-driving.en.html)，截图见[英文说明](README.en.md)。

首屏：题图、标题、导语，右侧是分类、日期和阅读时间。

![示例文章的首屏](examples/demo-hero.zh-CN.png)

正文中的柱状图，用内联 SVG 绘制。

![示例文章中的柱状图](examples/demo-chart.zh-CN.png)

流程图，节点上的编号与正文的说明对应。

![示例文章中的流程图](examples/demo-diagram.zh-CN.png)

示例文章里的数字是作者的粗略估算，只用来展示版式。

## 包含什么，不包含什么

- 样式表、模板、图表规范和写作规则都是从零编写的。视觉上受 claude.com 文章页的启发，但没有包含该网站的任何页面源码、插画、logo、图标或文字。
- 字体使用开源替代：Source Serif 4、DM Sans、Inter、JetBrains Mono、Noto Serif SC、Noto Sans SC，从 Google Fonts 加载。仓库里没有打包任何专有字体文件。
- 每篇文章的题图和图表都是为这篇文章重新绘制的。

## 使用时请注意

- 生成的页面请写上你自己的站点名。不要把 Anthropic 或 Claude 的名称、logo 或星芒标志用作页面品牌。
- 不要把用这个 skill 生成的页面说成是 Anthropic 发布的，或与 Anthropic 有关联。
- 不要把 Anthropic 的插画或文案复制到你的文章里。

## 安装

```sh
git clone git@github.com:maxiaohai/cream-editorial-style.git ~/.claude/skills/cream-editorial-style
```

然后在 Claude Code 里说“用 cream editorial 风格写一篇文章”，或者运行 `/cream-editorial-style <主题>`。

## 目录结构

| 路径 | 用途 |
|---|---|
| `SKILL.md` | 工作流程、组件和写作规则 |
| `assets/template.html` | 页面骨架，包含全部组件 |
| `assets/article.css` | 全部样式，包括图表用的类 |
| `references/diagrams.md` | 正文图表的画法 |
| `references/hero-tile.md` | 题图的画法 |
| `scripts/inline_css.py` | 把样式表内联进文章 |
| `examples/` | 中英文示例文章和截图 |

`SKILL.md` 和 `references/` 下的文件是写给模型看的指令，保持英文。

## 许可证

MIT，见 `LICENSE`。如果你是权利人，认为这里有内容需要修改，请提 issue。
