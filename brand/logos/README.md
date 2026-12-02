# Logos

SVG first. PDF for print and Office. PNG for email and quick use.

Name: `tac-logo<mark|-horizontal...>-<colourway>.<ext>` (existing convention).

## Status

**Designer master files for the 2026-12 `tc` logo: not yet received (E-01, N-04).**

### Interim files (`interim/`)

Extracted **unchanged** from the official 2026-12 VIG PDF (`brand/tac-vig-2026-12.pdf`, pages 3-4) on 2026-12-02 with `scripts/vig_extract.py`: original vector paths and colours, not redrawn, not retyped. They are reliable for screen and normal print sizes, but they are **not designer masters**: replace every use when masters arrive and move `interim/` to `_archive/`.

| File | What | Use on | Source frame |
|------|------|--------|--------------|
| `interim/tac-logomark-color.svg` | Pine Green `t` + Forest Green `c` | Pure White, Soft Mint, Warm Off-White | VIG p.3 |
| `interim/tac-logomark-white.svg` | White mark | Forest Green, Pine Green, Charcoal | VIG p.3 |
| `interim/tac-logomark-tile-forest.svg` | White mark on Forest Green rounded tile | App icon, avatar | VIG p.3 |
| `interim/tac-logomark-tile-white.svg` | Full-colour mark on white rounded tile (VIG hairline outline removed: presentation only) | Avatar on dark | VIG p.3 |
| `interim/tac-logo-horizontal-color.svg` | Full-colour horizontal logotype | Light backgrounds | VIG p.4 (minimum-size example, vector) |
| `interim/tac-logo-horizontal-white.svg` | White horizontal logotype | Dark backgrounds | VIG p.4 |
| `interim/tac-logo-horizontal-on-forest.svg` | White horizontal logotype on Forest Green tile | Badge use | VIG p.4 |
| `interim/tac-logo-horizontal-tagline-white.svg` | White lockup with `TECH THAT FEELS HUMAN` | Dark backgrounds | VIG p.4 |
| `interim/tac-logo-horizontal-tagline-on-forest.svg` | Same on Forest Green tile | Badge use | VIG p.4 |
| `interim/pdf/*.pdf` | PDF of every SVG (converted, vector) | Print, Office | |
| `interim/png/*` | PNG exports: marks 512 px high, lockups 1200 px wide, app icons 1024/512/180/32/16 px, `favicon.ico` | Office, email, web | |

**Missing (N-04):** full-colour tagline lockup, one-colour versions (Pine Green, Charcoal, black), embroidery files, CMYK/spot versions (N-01).

Rules: `brand/elements/logo/`. Never recolour these files; never use the 2026-11 `t`-tile logos (archived in `brand/_archive/2026-11-previous-identity/logos/`).
