---
name: cream-editorial-style
description: Write an article and publish it as a self-contained HTML page in a warm, quiet editorial style (unofficial; inspired by the look of the Claude blog) - cream page, serif headlines, narrow reading column, a cut-paper hero tile, and clay-accented SVG diagrams. Use when the user asks for a blog post, article, announcement, or guide "in Claude blog style", "like Anthropic's blog", "Claude 博客风格", or asks for illustrations or diagrams in that look.
---

# Cream editorial style

Produces one HTML file per article: text, layout, hero illustration and diagrams together. This is an unofficial, independent project, not affiliated with or endorsed by Anthropic. The look is inspired by the articles on claude.com: the layout proportions were approximated by looking at public pages in December 2026, and every file here was written from scratch. `assets/article.css` holds the values.

## Files

| File | Use |
|---|---|
| `assets/template.html` | The page skeleton with every component in use. Start every article from a copy of it |
| `assets/article.css` | All styling, including the diagram classes. Do not restyle per article |
| `references/diagrams.md` | Read before drawing any in-article figure |
| `references/hero-tile.md` | Read before drawing the hero tile |
| `scripts/inline_css.py` | Inlines the stylesheet so the article is a single file |

## Workflow

1. **Settle the content first.** Know the one thing the article says, who reads it, and the language. If the user gave only a topic, draft the outline (headline, dek, section headings, where figures go) and proceed; ask only if the point of the article is unclear.
2. **Copy `assets/template.html`** to the destination and replace its content. Set `<html lang>` to `zh-CN` or `en`: it switches line height, heading weight and italics. Replace the placeholder site name with the user's; never use Anthropic's or Claude's name, logo or spark mark as the site brand.
3. **Write the article** following the writing rules below, using only the components in the template.
4. **Draw the hero tile** per `references/hero-tile.md` and **each diagram** per `references/diagrams.md`.
5. **Inline the CSS**: `python3 <skill dir>/scripts/inline_css.py path/to/article.html`.
6. **Look at it.** Open the file in a browser, screenshot it at 1440px and at 390px wide, and fix what is off: text overflowing a diagram node, arrows missing their targets, a tile that reads as noise. Do not report the article as done before seeing it rendered.

## Page anatomy

Top to bottom: a thin top bar; the hero (tile, headline, dek, with category, date and reading time in the right margin); a hairline; then a three-column body with a sticky contents list on the left, the 633px reading column in the middle, and an empty right margin. Under 1180px the side columns fold away.

The page is quiet on purpose. Background `#faf9f5`, ink `#141413`, grey hairlines, and a single accent, clay `#c6613f`, which appears almost only inside diagrams. No shadows, gradients, coloured headings, emoji or decorative icons in the body.

## Components

All are in the template; copy the markup from there.

| Component | Use it for | Notes |
|---|---|---|
| `h2` | Sections | 3 to 6 per article. Each gets an `id`; the side contents list is built from them |
| `h3`, `h4` | Sub-sections | Only inside a long section. Never skip from h2 to h4 |
| `figure` + `svg.diagram` | Architecture, flow, comparison | The main illustration form. Always with a `figcaption` |
| `figure.quote` | A named person's words | Serif text, left rule, attribution under it |
| `.stats` | Two headline numbers | Exactly two, each with a one-line description |
| `aside.tip` | A side note or companion link | At most two per article |
| `pre` / `code` | Commands, config, API names | Inline `code` for any literal the reader might type |
| `.table-wrap` | Comparing options on the same attributes | Add `wide` only for four or more columns |
| `.checklist` | Steps the reader ticks off | Guides only |
| `.chapter`, `.contents` | Numbered chapter openers and an in-body contents list | Long guides (2,500+ words) only |
| `hr` + `p.small` | Footnotes, disclaimers | At the very end |

## Writing rules

**Headline.** Sentence case, under 60 characters (about 20 Chinese characters), and it names the thing: "New ways to build with Claude on AWS", not "Unlocking the future of cloud AI".

**Dek.** One sentence under the headline that says what is new and for whom. It should work as the whole article for someone who reads nothing else.

**Opening.** No heading before the first paragraphs. State the news or the claim in the first sentence, then one short paragraph per main item, each starting with the item's name as a link. A reader who stops after the opening knows what the article covers.

**Sections.** Each `h2` names its content plainly ("How it works", "Getting started", or the feature's own name). The first paragraph of a section states the problem in one or two sentences, then what the thing does about it. Follow with a concrete example: a named kind of user doing a specific task ("a bank that must keep account records in its own data centre could…").

**Paragraphs.** Two to four sentences. Plain declarative statements in the active voice, present tense. Use "we" for the author and "you" or the reader's role for the audience.

**Lists.** For parallel items only, three to five of them, each starting with a bold lead phrase and a colon. Reasoning stays in paragraphs.

**Figures.** Place a figure right after the paragraph that introduces the idea it shows, and refer to its numbered badges in the following text when it has them. One figure per major section is plenty; a short announcement may have none.

**Ending.** The last section is practical: availability, how to start, where to read more. Stop there. No summary and no closing flourish.

**Tone.** Specific and calm. Numbers and names instead of adjectives; no superlatives, no exclamation marks, no rhetorical questions. State limits and caveats where they apply, once.

**Chinese articles.** Write natural Chinese, not translated English: full-width punctuation, a space between Chinese and Latin words or numbers, product and API names left in English. Keep the same structure and restraint; avoid 赋能、打造、助力 and similar filler.

## Fonts

The originals are proprietary, so the stylesheet uses open substitutes: Source Serif 4 for headings, DM Sans for text, Inter in diagrams, JetBrains Mono for code, Noto Serif SC and Noto Sans SC for Chinese, each with system fallbacks. They load from Google Fonts without blocking rendering, so the page still works offline or where Google Fonts is unreachable; it falls back to Songti and PingFang. If the user has licensed fonts of their own, change the three `--serif`, `--sans`, `--mono` variables and nothing else.

## Boundaries

- This reproduces a general style, not a brand. Do not copy Anthropic's illustrations, logo, wording or page source, do not use the names "Claude" or "Anthropic" in a page's branding, and do not present the page as published by, affiliated with or endorsed by Anthropic.
- Draw every tile and diagram fresh for the article; the motifs in the references are categories, not artwork to trace.
- If the user wants another output (Markdown for a CMS, a WeChat article, a PDF), keep the writing rules and the diagrams, export the diagrams as standalone SVG or PNG (see the end of `references/diagrams.md`), and say which parts of the layout that platform cannot carry.
