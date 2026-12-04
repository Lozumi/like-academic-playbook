---
name: like-academic-playbook
description: Restrained, hand-designed colour palettes and figure styling for academic papers (teasers, method diagrams, statistics plots, scene/benchmark overviews), distilled from published figures of the FineCog-Nav, FineTec, UAV-DualCog and LFM-for-UAV papers. Use when choosing or revising figure colours, when an advisor or reviewer says colours look "default", "AI-like", too saturated or too many, when mapping categories to hues, or when recolouring an existing figure pipeline (PowerPoint, TikZ, matplotlib, raster overlays) consistently.
---

# Like's academic playbook: figure colour

Read `references/figure-palette.md` (English, agent edition) before picking colours; `references/figure-palette.zh.md`
is the same content in Chinese for the author. Reply to the author in their language.

## When to read what

| Task | Read / use |
|---|---|
| New figure family, choose a palette | figure-palette sections 1-3; `templates/swatch.py` to compare candidate sets |
| Learn the palette of reference papers | section 1; `templates/palette_scan.py <paper.pdf>` (vector colours by area + raster hue summary) |
| "Colours look default / AI-like" | section 2 (why) and section 4 (checklist) |
| Map categories to hues by meaning | section 3 |
| Recolour an existing pipeline | section 5; `templates/palette.py` (OKLCH ladder, legacy map, `recolour_png` for raster overlays) |

## Core rules (short form)

1. One structural dark (navy), at most three category hues, one warm accent that may coincide with a category.
2. Category hues share OKLCH lightness (0.60-0.68) and low chroma (0.07-0.11); never library defaults at chroma > 0.15
   (Open Color, Tailwind, tab10, Office).
3. Every hue has a derived ladder: main / deep (text) / tint (background) / border / chip; nothing off-ladder.
4. Area is mostly pale tints; saturated-looking colour only on small marks (icons, arrows, bars, numbers).
5. Text is black. Coloured text only for highlighted words, in the deep step.
6. Right / wrong come from the palette (jade / muted brick), not pure green / red.
7. Choose hues by meaning (how = warm amber, what = jade, where = cerulean), and keep any category hue at least
   25 degrees and 0.2 lightness away from the structural navy.
8. Centralise the palette in one module and generate every figure from it; recolour cloned or raster parts too.
