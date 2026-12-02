---
title: "Primary logomark"
type: brand-element
element_id: LOGO-01
category: logo
status: "approved design; interim files"
vig_source: 'VIG p.3 "Primary Logotype"'
last_updated: 2026-12-02
owner: Jay
tags: [logo, logomark, primary]
open_questions: [N-03, N-04, N-34]
---

# Primary logomark

> **Element ID:** `LOGO-01` · **Status:** approved design; interim files · **VIG source:** VIG p.3 "Primary Logotype" · **Open questions:** N-03, N-04, N-34 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The primary logomark is the compact symbol of tech.at.core: a lowercase **`t`** joined to a **`c`** that is split into two rounded segments. The VIG: "a simplified visual representation of the brand, designed for app icons, favicons, social media profiles, and other compact applications." 

## 2. Purpose

Recognition where space is small or the name is already present: app icons, favicons, avatars, merchandise, document continuation pages, the back of the business card.

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Construction | `t` with a rounded stem and a notched crossbar; `c` split into an upper and a lower rounded segment, separated from the `t` by a narrow gap | `[Measured]` |
| Colours (full colour) | `t` Pine Green `#064B32`; both `c` segments Forest Green `#00943C` | `[Measured]` |
| Colours (white) | All parts Pure White | `[VIG]` |
| Aspect ratio | 0.822 (width : height = 169.3 : 206.1) | `[Measured]` |
| Gap `t` to `c` | about 2% of mark width | `[Measured]` |
| VIG naming | Heading "Primary Logotype"; labels "Primary Black Logotype" (shows the full-colour mark) and "Primary White Logotype" | `[VIG]`, N-34 |

## 4. Approved variations

| Variation | File | Use on |
|-----------|------|--------|
| Full colour (mark only, transparent) | `tac-logomark-color.svg` | Pure White, Soft Mint, Warm Off-White |
| White (mark only, transparent) | `tac-logomark-white.svg` | Forest Green, Pine Green, Charcoal, dark imagery |
| App icon, Forest Green tile | `tac-logomark-tile-forest.svg` | App stores, favicons, avatars on any background |
| App icon, white tile | `tac-logomark-tile-white.svg` | Avatars and icons on dark or mid backgrounds |

No one-colour (single Pine Green, Charcoal or black) version exists yet for embossing, engraving, fax or single-colour print (N-04).

## 5. Usage rules

1. Use the logomark when the horizontal logotype would fall below 120 px wide, or when the name is already nearby.
2. Full colour on light, white on dark. Nothing else.
3. Use the files; never redraw, retrace or rebuild in a font.
4. On merchandise the logomark stands alone (VIG goodies and T-shirts).

## 6. Placement and composition

- Clearspace: 1/3 of the logomark width on all sides (`logo-clearspace.md`).
- Default position: top-left or centred when it is the only brand signal (app icon, avatar, merchandise front).
- Optical centring: centre the mark's bounding box; do not shift for the split `c`.

## 7. Colour and background rules

| Background | Version |
|------------|---------|
| Pure White, Soft Mint, Warm Off-White | Full colour |
| Forest Green, Pine Green, Charcoal | White |
| Mint Green | Neither is approved; avoid (N-04) |
| Photography | White on dark, calm areas only, contrast checked |

## 8. Sizing and proportions

- Minimum: **10 mm (0.4 in) wide** in print, **45 px wide** digital `[VIG]`.
- Scale uniformly only (`logo-scaling-and-proportions.md`).
- Typical: favicon 32 px tile, social avatar 400 px tile, business card back 10-12 mm, T-shirt chest about 60-80 mm `[Repo]`.

## 9. Do's

- Use the white version on Pine Green merchandise, the full-colour version on Soft Mint merchandise (as in the VIG).
- Keep the gap between `t` and `c` exactly as drawn.

## 10. Don'ts

- Do not re-align, separate or re-space the `t` and `c` (VIG don't 1).
- Do not add outlines, glows or effects (VIG don't 2).
- Do not crowd it (VIG don't 3); do not skew, rotate or stretch it (VIG don't 4).
- Do not recolour the `t` and `c` in other combinations (for example both Forest Green, or Mint Green `c`).
- Do not use the deprecated 2026-11 `t`-in-a-tile logo.

## 11. Correct usage examples

- Full-colour mark, 48 px wide, top-left of a white app header with 16 px clearspace.
- White mark centred on a Pine Green tote bag (VIG goodies).

## 12. Incorrect usage examples

- Full-colour mark on Forest Green (the `c` disappears).
- Mark at 30 px wide in a web footer (below 45 px).
- Mark rotated 15 degrees as a "dynamic" accent.

## 13. Application-specific rules

| Application | Rule |
|-------------|------|
| App icon / favicon | Tile files; `png/tac-app-icon-forest-*.png`, `png/favicon.ico` |
| Social avatar | Forest Green tile (`logo-on-dark-backgrounds.md`) |
| Business card back | Full colour, top-right, at least 10 mm wide |
| Merchandise | Mark only, centred (bags, bottles, mugs) or left chest (T-shirts) |
| Document continuation pages | Full colour, 10 mm, top-left |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new logo, lockup or logo colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Insert logo files as images (`<img>`, SVG `<use>`, picture placeholders); never rebuild the logo with text, shapes or icon fonts.
7. State in your summary which logo file you used and its rendered width.

## 15. Asset references

- `brand/logos/interim/tac-logomark-color.svg`, `brand/logos/interim/tac-logomark-white.svg`
- `brand/logos/interim/tac-logomark-tile-forest.svg`, `brand/logos/interim/tac-logomark-tile-white.svg`
- PNG and PDF exports: `brand/logos/interim/png/`, `brand/logos/interim/pdf/`
- Reference: `brand/foundation/reference/vig-06-logo-primary-logomark.png`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 2
- `brand/logos/README.md` (files and status)
- `brand/elements/logo/` (all logo documents)
- `brand/tokens/logo.json`
