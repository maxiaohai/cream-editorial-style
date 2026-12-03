# In-article diagrams

Every figure is an inline `<svg class="diagram">` inside `<figure>`, followed by a `<figcaption>`. The classes below live in `assets/article.css`, so a diagram is mostly geometry plus class names.

## Canvas

- `viewBox="0 0 1400 H"`. Width is always 1400 (it displays at about 633px, so 28px type reads as about 13px). Pick H to fit: 450 for one row, 700 for two rows.
- The canvas colour (`#f0eee6`) and the 12px corner radius come from CSS. Keep 24 units of margin on every side.
- Give the SVG `role="img"` and an `aria-label` that says what the diagram shows in one sentence.

## Vocabulary

| Class | Looks like | Means |
|---|---|---|
| `d-node` | near-white box, thin grey border | an ordinary step or component |
| `d-accent` | pale clay fill, clay border | the subject of the article, or the one step to notice. One or two per diagram |
| `d-ghost` | no fill, dashed grey border | outside the system, untrusted, optional, or out of reach |
| `d-group` | darker oat panel | a container that holds other nodes |
| `d-boundary` | dotted clay outline | a security or scope boundary (sandbox, VM, network) |
| `d-solid` / `d-dark` | solid clay / solid ink block | heavy emphasis in schematic figures (timelines, layer stacks). Text on these is white or ink |
| `d-title` + `d-sub` | bold line, regular line under it | node name, then a few words of description. Centre-anchored; add `left` for left-aligned |
| `d-eyebrow` | small spaced capitals | a label above a region ("INPUTS IN"). Add `clay` when it names a boundary |
| `d-label` | small text sitting on an edge | what flows along the edge. It masks the line behind it, so place it at the line's midpoint and draw it after the edge |
| `d-edge` | clay line | the main flow. `gray` for secondary flow, `dash` for blocked or indirect |
| `d-badge` + `d-badge-n` | clay disc with a white number | reading order, or a reference the prose uses ("at step 3…"). Centre it on the node's top-left corner |

Node geometry: `rx="14"`, about 300 × 164 for a two-line node, 60 to 100 units between nodes. Title baseline sits about 74 below the node top, subtitle 40 below the title. For a two-line title, keep the lines 34 apart.

## Skeleton

```html
<figure>
  <svg class="diagram" viewBox="0 0 1400 450" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="…">
    <defs>
      <marker id="f1-clay" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#c6613f"/></marker>
      <marker id="f1-gray" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#87867f"/></marker>
    </defs>

    <text class="d-eyebrow" x="24" y="120">Inputs in</text>
    <rect class="d-node" x="24" y="144" width="300" height="164" rx="14"/>
    <text class="d-title" x="174" y="218">Web page</text>
    <text class="d-sub" x="174" y="258">with hidden text</text>

    <rect class="d-accent" x="550" y="144" width="300" height="164" rx="14"/>
    <text class="d-title" x="700" y="218">Classifier</text>
    <text class="d-sub" x="700" y="258">checks the action</text>
    <circle class="d-badge" cx="550" cy="144" r="19"/><text class="d-badge-n" x="550" y="152">1</text>

    <path class="d-edge" d="M324 226H546" marker-end="url(#f1-clay)"/>
    <text class="d-label" x="435" y="234">fetched</text>

    <!-- blocked path: dashed line with a cross at its midpoint -->
    <path class="d-edge dash" d="M700 308V380H324"/>
    <path d="M500 368l24 24M524 368l-24 24" stroke="#30302e" stroke-width="2.5" fill="none"/>
  </svg>
  <figcaption>One sentence that says what the reader should take from the figure.</figcaption>
</figure>
```

Marker ids must be unique per page: prefix them with the figure number (`f1-`, `f2-`).

## Layout rules

- Flow runs left to right, then wraps to a second row. Use straight segments with right-angle turns: `M x y H x2 V y2`. No curves, no diagonals unless two nodes are genuinely offset.
- End each arrow 4 units short of the target box so the head touches the border.
- At most seven or eight nodes. If there are more, split the figure or group nodes in a `d-group`.
- Node text is a noun phrase of one to three words, plus at most one short line under it. Sentences belong in the caption or the prose.
- Colour carries meaning, so use it sparingly: clay for the main path and the one or two nodes that matter, grey and dashes for everything outside or blocked. Do not introduce other hues in flow diagrams.
- Number nodes only when the prose refers to the numbers.

## Bar chart

Same canvas. Gridlines `d-grid`, baseline `d-base`, axis ticks `d-axis`, an eyebrow as the chart title. The bar that carries the point is solid clay (`fill="#c6613f"`), the comparison bar is `d-node`. Bars are 265 wide with the top corners rounded by 14. The value sits above each bar in the serif (`d-value`, plus `clay` on the highlighted one), and the category label below the baseline is a `d-title`.

```html
<svg class="diagram" viewBox="0 0 1400 520" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="…">
  <text class="d-eyebrow" x="24" y="50">Dangerous commands caught</text>
  <g>
    <text class="d-axis" x="92" y="108">100%</text><path class="d-grid" d="M108 101H1352"/>
    <text class="d-axis" x="92" y="277">50%</text><path class="d-grid" d="M108 270H1352"/>
    <text class="d-axis" x="92" y="446">0%</text>
  </g>
  <path class="d-node" d="M290 438V407a14 14 0 0 1 14-14h237a14 14 0 0 1 14 14v31z"/>
  <text class="d-value" x="422" y="378">13.6%</text>
  <path d="M905 438V152a14 14 0 0 1 14-14h237a14 14 0 0 1 14 14v286z" fill="#c6613f"/>
  <text class="d-value clay" x="1037" y="124">89%</text>
  <path class="d-base" d="M108 438H1352"/>
  <text class="d-title" x="422" y="480">Human review</text>
  <text class="d-title" x="1037" y="480">Auto mode</text>
</svg>
```

Bar height = value × (baseline y − 100% gridline y). Compute it; do not eyeball it.

## Concept card (for feature announcements)

When the figure introduces one named feature, not a flow, use a card: set the SVG background to the page colour (`style="background:#faf9f5"`), draw one `d-group` panel inset 88 units, and inside it put a bold title (`d-title left`, 44px), a one-line subtitle, the schematic, and a bold takeaway sentence along the bottom. The schematic uses flat blocks in three tones only, clay (`d-solid`), ink (`d-dark`) and near-white, with 5px connector lines. A timeline of squares, a stack of layers and a before/after pair are the usual shapes.

## Product mock

To show an interface, draw a simplified one: a white panel with `rx="16"` and a soft shadow, centred on a flat pastel backdrop (peach `#ebc9b7`, cactus `#bcd1ca`, heather `#cbcadb` or oat `#dedcd1`) with generous margin. Keep only the elements the paragraph talks about, and say "illustrative" in the caption when the screen is not a real screenshot. Real screenshots get the same backdrop treatment.

## Using a diagram outside the page

The classes depend on the page stylesheet. To export a standalone `.svg` (for a slide or a platform that strips CSS), copy the `svg.diagram` and `.d-*` rules from `article.css` into a `<style>` element inside the SVG and replace the `var(--…)` references with their hex values.
