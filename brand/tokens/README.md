# Design tokens (JSON)

**Generated files. Do not edit.** Source: `brand/foundation/design-tokens.md` section 10 (decisions D-M10, D-M14). Regenerate: `python3 brand/templates/html/build_tokens.py`. Check: `python3 brand/templates/html/build_tokens.py --check`.

| File | Content |
|------|---------|
| `colors.json` | 8 palette colours (W3C design-token style: `$value`, `$type`), roles, non-token values to avoid |
| `contrast.json` | WCAG contrast ratios for every allowed pair |
| `typography.json` | Families, weights, VIG hierarchy, supporting roles, slide/print/social scales |
| `spacing.json` | Spacing scale (px) and print spacing (mm) |
| `layout.json` | Slide frame, web grid, social and A4 grids |
| `radius.json` | Radii, strokes, effects (none) |
| `opacity.json` | Pattern and rule opacities |
| `logo.json` | Clearspace, minimum sizes, aspect ratios, colourways |
| `iconography.json` | Grid, style, stroke, sizes, colours |
| `patterns.json` | Pattern and graphic-element registry with files and colourways |

Every token carries a `status`: `approved` (VIG), `measured`, `repo`, `needs-confirmation` (with an `N-xx` question).
