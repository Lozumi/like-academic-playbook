# Figure palette: restrained, hand-designed colour for paper figures

Distilled on 2026-12-04 from the figures of four papers (vector colours extracted by area with
`templates/palette_scan.py`, raster figures by hue histogram, then inspected page by page):

- **FineCog-Nav**, *Integrating Fine-grained Cognitive Modules for Zero-shot Multimodal UAV Navigation*, CVPR 2026
  Findings, arXiv:2604.16298.
- **FineTec**, *Fine-Grained Action Recognition Under Temporal Corruption via Skeleton Decomposition and Sequence
  Completion*, AAAI 2026, arXiv:2512.25067.
- **UAV-DualCog**, *A Dual-Cognition Benchmark for Grounded UAV Agent-World Reasoning with MLLMs*, arXiv:2607.16193.
- **LFM-UAV survey**, *Large foundation models empowering unmanned aerial vehicle intelligence: Progress, applications
  and perspectives*, Acta Aeronautica et Astronautica Sinica 2026, DOI 10.7527/S1000-6893.2026.33148.

## 1. What the reference figures do

| Paper | Structure colour | Category / region colours | Accent | How colour is spent |
|---|---|---|---|---|
| UAV-DualCog | navy `104088` (frames, panel titles, section rules) | cream `F8F0E0` panels; light blue `E8F8FF`/`B8E8FF`; pale green `F0F8E8` | gold `F0B800` (logo, bullets, highlights) | navy + gold pairing carries identity; answers in green `78C040`; tables mark best / second best with dark / light blue cells |
| FineTec | deep navy `082030` headings, steel blue `5070B8` | blue tint `E0F0FF`/`E8F0F8` dominant, cream `FFF0C8`, lavender `E0D8F0` | gold `F0B818`, coral for "missing / corrupted" | mostly white; dashed boxes with coloured dashes; bold-italic coloured keywords; red only for the failure being fixed |
| FineCog-Nav | dark text, mid-blue `2878C8` arrows | one pastel family per module: blue `E8F8FF`/`A8D8FF`, yellow `FFF8E0`/`FFE888`, green `E8F0E8`/`C0E8B0`, lavender `F0E8F8`, pink `FFE0E0` | orange `F89000`, used sparingly | the cognition wheel and the pipeline share module colours, so a module is recognisable across figures |
| LFM-UAV survey | dark text, grey dashed frames | each functional row one hue family (blue / green / coral / lavender): mid-tone label strip on the left, pale tint body, slightly darker chips | the "upgrade" arrow in the row's mid tone | the same tint ladder in every row; Morandi-like, low chroma, nothing pure |

Measured tendencies (area-weighted, neutrals excluded):

- 70-90 % of coloured area is tint (OKLCH L > 0.85); mid tones (L 0.5-0.7) mark small things; deep tones are for
  structure and a few words.
- Per figure, 1 structural dark + 3-4 hue families; each family appears in 2-3 lightness steps of the same hue.
- Saturated primaries (pure red `FF0000`, `00B050` green) appear only in tiny marks (ticks, crosses), never as fills.

## 2. Why default palettes look "AI-generated"

- Library defaults (Open Color `F76707 / 2B9348 / 1C7ED6`, Tailwind 500s, matplotlib tab10, Office theme) sit at OKLCH
  chroma 0.15-0.20 with uneven lightness; reviewers see them in every generated slide and chart.
- Each element picks its own colour, so the same hue shows up in five unrelated tints.
- Colour is spread over text, borders and fills at once, so nothing stands out and the figure looks busy.
- Pure red / green for wrong / right adds two more saturated hues.

## 3. Building a palette

1. **Structural dark**: a navy (`1F3A68`, OKLCH 0.35 / 0.087 / 260) for frames, headers, badges, routes, rules.
   Text stays black (`000000`); neutrals are navy-tinted (`DEE5F0` rules, `F3F6FB` panel backgrounds), no warm greys.
2. **Category hues by meaning.** Assign by what the category is about, not by order:
   - action / how / interaction / affordance -> warm **amber gold** (hue ~78);
   - thing / what / object / identity -> **jade** (hue ~168);
   - space / where / route / path -> **cerulean** (hue ~232; keep >= 25 deg and >= 0.2 L away from the navy, or it
     reads as structure);
   - a fourth, secondary category (recovery, other, misc) -> muted **plum** (hue ~330, L 0.55, C 0.065);
   - right = the jade, wrong = muted brick (OKLCH 0.55 / 0.12 / 28, `AD5349`).
   Validated set: `BC9047` amber gold, `599880` jade, `4F88A5` cerulean, with navy `1F3A68`.
   Alternatives that also work with navy: terracotta / sage / steel blue (`B97155 / 69926A / 537FA4`), more "Morandi",
   less semantic.
3. **Equal weight**: same OKLCH lightness (0.60-0.68; amber may sit 0.05 higher because yellow looks darker on white)
   and chroma 0.07-0.11. Check in greyscale: categories should be distinguished by hue, but none may disappear.
4. **Ladder per hue** (OKLCH, same hue angle): main (L, C); deep (L-0.14, C) for coloured words; card tint
   (0.975, 0.012); card border (0.86, 0.045); chip fill (0.93, 0.03). `templates/palette.py` computes it.
5. **Accent**: the warm category can double as the brand accent (logo word, one highlight); do not add a separate one.

## 4. Restraint checklist (run before showing a figure)

- [ ] Count distinct hues (excluding navy, black, white, neutrals): <= 3, plus right/wrong.
- [ ] Every coloured element encodes something; decorative colour removed.
- [ ] All tints of a hue come from its ladder (no stray `FFE8CC` next to `FFF4E6`).
- [ ] Coloured text only in the deep step and only for highlighted words; captions refer to colours by meaning.
- [ ] Icons that are not category-coded (e.g. skill or tool icons) use the structural navy, so they cannot be confused
      with categories.
- [ ] Raster parts (screenshots with drawn overlays, exported SVG-as-PNG) recoloured too.
- [ ] The same category has the same colour in every figure, the logo and the slides.
- [ ] Looks calm at 100 % zoom in print size; greyscale still readable.

## 5. Recolouring an existing pipeline

1. Inventory: grep all hex literals in the figure sources (`"[0-9A-F]{6}"`, `#xxxxxx`, `\definecolor`) and list the
   colours actually present in built outputs (e.g. all `srgbClr` in a .pptx slide).
2. Move every colour into one module (`palette.py`) and import it from each figure script (PowerPoint builder,
   matplotlib, logo); TikZ gets literal `\definecolor`s with a comment naming the module.
3. Keep a `LEGACY` map old hex -> new hex and apply it as a final pass over cloned elements (shapes copied from a source
   deck keep their old colours otherwise).
4. Raster overlays: `recolour_png` maps each old colour, including its anti-aliased blends with white, to the same
   blend of the new colour.
5. Rebuild everything, render, and compare before / after side by side; check page budget if figure size could change.
6. Keep the old sources (backup copies) so the advisor can compare.

## 6. Case study (anonymised)

A benchmark paper had three categories (how / what / where) in
`F76707 / 2B9348 / 1C7ED6` (Open Color) plus violet `7950C8`, red `E03131`, and per-skill icon colours. The advisor
called it "typical AI colours". After: navy structure, amber gold / jade / cerulean categories at equal lightness,
plum for a secondary series, brick for wrong, non-category icons all navy, raster overlay recoloured, title logo recoloured.
Distinct hues went from 7 to 3 (+ plum in one plot); the three figures, logo and title icon share one palette module.
