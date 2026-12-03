# cream-editorial-style

[中文](README.md) | English

A Claude Code skill that writes an article and renders it as one self-contained HTML page in a warm, quiet editorial style: cream background, serif headlines, a narrow reading column, a cut-paper hero tile and clay-accented SVG diagrams. Works for Chinese and English.

> **Unofficial project.** This skill is not affiliated with, sponsored by or endorsed by Anthropic. "Claude" and "Anthropic" are trademarks of Anthropic, PBC, and are mentioned here only to describe what the style was inspired by and which tool the skill runs in.
>
> **非官方项目。** 本项目与 Anthropic 没有任何关联，也未获其认可或授权。“Claude”和“Anthropic”是 Anthropic, PBC 的商标，此处仅用于说明风格的灵感来源和本 skill 的运行环境。

## Demo

An article written and laid out by the skill from a one-line prompt (in Chinese): what widespread autonomous driving does to car ownership, parking, city size and congestion. The full page is in [`examples/autonomous-driving.zh-CN.html`](examples/autonomous-driving.zh-CN.html); download it and open it in a browser.

The hero: tile, headline, dek, and metadata in the margin.

![Hero section of the demo article](examples/demo-hero.png)

A bar chart drawn as inline SVG.

![Bar chart in the demo article](examples/demo-chart.png)

A flow diagram, with numbered badges that the text refers to.

![Flow diagram in the demo article](examples/demo-diagram.png)

The figures in the demo article are the author's rough estimates, there to show the layout.

## What is and is not in here

- The stylesheet, template, diagram vocabulary and writing rules were written from scratch. The look is inspired by the articles on claude.com; no page source, illustration, logo, icon or text from that site is included.
- Fonts are open-licensed substitutes (Source Serif 4, DM Sans, Inter, JetBrains Mono, Noto Serif SC, Noto Sans SC), loaded from Google Fonts. No proprietary font files are bundled.
- Every hero tile and diagram is drawn fresh for each article.

## Using it responsibly

- Put your own site name on the pages you make. Do not use Anthropic's or Claude's name, logo or spark mark as page branding.
- Do not present a page made with this skill as published by, or connected with, Anthropic.
- Do not copy Anthropic's illustrations or wording into your articles.

## Install

```sh
git clone <this repo> ~/.claude/skills/cream-editorial-style
```

Then ask Claude Code for an article "in cream editorial style", or run `/cream-editorial-style <topic>`.

## Layout

| Path | Purpose |
|---|---|
| `SKILL.md` | Workflow, components and writing rules |
| `assets/template.html` | Page skeleton with every component |
| `assets/article.css` | All styling, including diagram classes |
| `references/diagrams.md` | How to draw in-article figures |
| `references/hero-tile.md` | How to draw the hero tile |
| `scripts/inline_css.py` | Inlines the stylesheet into an article |
| `examples/` | The demo article and its screenshots |

## License

MIT, see `LICENSE`. If you are a rights holder and believe something here should be changed, please open an issue.
