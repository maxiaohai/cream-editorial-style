# Hero tile

The square illustration above the headline. It is the article's only decorative image, and it reads as paper cut-outs with a marker drawing on top.

## Recipe

- A 176px tile with 32px corners in one flat tile colour: `tile--heather` (#cbcadb), `tile--peach` (#ebc9b7), `tile--cactus` (#bcd1ca) or `tile--oat` (#dedcd1). Choose by topic and keep it consistent within a series: peach for product news, cactus for security and trust, heather for platforms and infrastructure, oat for everything else.
- Inside it, a 144px SVG with `viewBox="0 0 1000 1000"` and exactly three layers:
  1. **Cut-outs**: two to five cream (`#FAF9F5`) shapes, big and blunt: slightly irregular polygons, blobs, rectangles that are not quite square. They carry the composition and should cover a third to a half of the tile.
  2. **Line drawing**: ink (`#141413`) strokes, width 26 to 32, round caps and joins, no fill. A few confident lines, drawn as if with one marker.
  3. **Dots**: filled ink circles, radius 34 to 42, at line ends and joints.
- Two colours only, cream and ink, on the tile colour. No gradients, shadows, outlines on the cut-outs, or text.

## The hand-made edge

Draw clean geometry and let two displacement filters roughen it: a slow, large one for the scissor-cut paper and a finer one for the pen.

```html
<defs>
  <filter id="cut" x="-10%" y="-10%" width="120%" height="120%">
    <feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="1" seed="7"/>
    <feDisplacementMap in="SourceGraphic" scale="36"/>
  </filter>
  <filter id="ink" x="-10%" y="-10%" width="120%" height="120%">
    <feTurbulence type="fractalNoise" baseFrequency="0.01" numOctaves="1" seed="3"/>
    <feDisplacementMap in="SourceGraphic" scale="12"/>
  </filter>
</defs>
<g fill="#FAF9F5" filter="url(#cut)"> …cut-outs… </g>
<g stroke="#141413" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#ink)"> …lines… </g>
<g fill="#141413" filter="url(#ink)"> …dots… </g>
```

Change `seed` per article so no two tiles wobble the same way. If the edges look torn instead of cut, lower `baseFrequency`; if they look machine-straight, raise `scale`.

## Choosing a motif

One concrete object or one simple relation, never a scene. Ask what the article is about in a single noun, then draw that noun with the fewest lines that still read at 144px.

| Topic | Motif |
|---|---|
| agents, workflows, integrations | dots joined by a path across separate cut-outs |
| collaboration, teams, projects | three dots in a triangle, each on its own blob |
| guides, documentation, learning | an open book on two cream pages |
| security, privacy, compliance | a padlock or a keyhole on a cream block |
| apps, interfaces, releases | a window outline with a cursor |
| building, composing, migration | a hand placing one block next to another |
| access, credentials, handover | a hand holding a key |
| limits, budgets, measurement | a dial or gauge with a pointer |
| data, storage, memory | stacked slabs with a line threading through them |

Hands are drawn as a few parallel finger strokes and a thumb, with no outline around the palm.

## Checks

- Squint: the tile should read as two or three light masses and one dark gesture.
- The drawing is centred with at least 60 units of clear tile around it.
- The motif is your own. Do not trace or reproduce an existing illustration from another site.
