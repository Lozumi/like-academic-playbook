# like-academic-playbook

A Claude Code / Agent skill for restrained, hand-designed colour in academic paper figures.

It was distilled from the published figures of FineCog-Nav (arXiv:2604.16298), FineTec (arXiv:2512.25067),
UAV-DualCog (arXiv:2607.16193) and a 2026 survey on large foundation models for UAV intelligence (Acta Aeronautica et
Astronautica Sinica, DOI 10.7527/S1000-6893.2026.33148).

| Path | What it is |
|---|---|
| `SKILL.md` | Entry point: when to use it, core rules |
| `references/figure-palette.md` | Agent edition: what the reference figures do, why default palettes look "AI-generated", how to build a palette by meaning, restraint checklist, recolouring workflow |
| `references/figure-palette.zh.md` | 中文版，内容相同 |
| `templates/palette.py` | OKLCH palette module: hue ladder (main / deep / tint / border / chip), legacy colour map, `recolour_png` for raster overlays |
| `templates/palette_scan.py` | Extract the palette of a paper PDF (vector colours by area, rendered-page hue histogram) |
| `templates/swatch.py` | Render candidate palettes as mock cards for side-by-side comparison |

## Install

Copy or clone this folder to `~/.claude/skills/like-academic-playbook`.

```bash
git clone https://github.com/Lozumi/like-academic-playbook ~/.claude/skills/like-academic-playbook
```

Templates need Python 3 with `pymupdf` and `pillow`.

No paper PDFs or figures are redistributed here, only the measured colour values and observations.
