---
title: "Iconography"
type: brand-element
element_id: ICO-01
category: iconography
status: "approved style; stroke and library pending"
vig_source: 'VIG p.11 "Icons"'
last_updated: 2026-12-02
owner: Jay
tags: [icons, iconography]
open_questions: [N-14, N-16]
---

# Iconography

> **Element ID:** `ICO-01` · **Status:** approved style; stroke and library pending · **VIG source:** VIG p.11 "Icons" · **Open questions:** N-14, N-16 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The VIG: "Iconography provides a consistent visual language that supports navigation, communication, and user understanding. The icons should follow a unified style, maintain visual clarity, and align with the brand's overall personality and design system."

"Our iconography is designed with simplicity, consistency, and clarity at its core. Using clean outlines, balanced proportions, and a minimal visual style, the icons ensure intuitive recognition across digital experiences. They complement the brand's modern aesthetic while maintaining readability at any size. Consistent stroke weight and spacing create a cohesive visual language throughout the interface." 

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Style | Outline (line) icons; minimal | `[VIG]` |
| Grid | 16 x 16 px, keyline construction (circle + square) | `[VIG]` |
| Stroke weight | Consistent across the set; about 1/16 of the icon size (1 px at 16 px, 1.5 px at 24 px) | `[VIG]` consistency, `[Measured]` value, N-14 |
| Line consistency | One weight per set and per size; no mixed weights within an icon | `[VIG]` |
| Caps and joins | Rounded | `[Measured]` |
| Corner treatment | Rounded corners on rectangles (radius about 2/16 of the grid) | `[Measured]`, N-14 |
| Proportions | Glyph fills the live area of the keyline grid; circles slightly larger than squares for optical balance | `[VIG]` keyline, `[Measured]` |
| Filled vs outlined | Outlined only; no filled, duotone or 3D icons | `[VIG]` style, `[Repo]` rule |
| VIG examples | Home, search, location pin, leaf (sprout), mail, phone, music note, cursor | `[VIG]` |

## 4. Approved variations

Outline only. Two colourways shown in the VIG: dark strokes on Soft Mint, white strokes on Forest Green.

## 5. Usage rules

1. One icon set per artifact; all icons from the same set and grid.
2. Icons support a label; they never replace one (except universally understood UI icons with an accessible name).
3. Library: none approved (N-16). Interim `[Repo]` (decision D-M4): **Lucide**, which matches the VIG style (outline, round caps and joins, 24 px grid), scaled so stroke = 1/16 of the rendered size.
4. Custom icons must be drawn on the 16 px keyline grid with the same stroke, caps and corner radius; they need brand-owner approval.

## 6. Placement and composition

- Align icons to the text baseline grid; centre vertically with the first line of a label.
- Spacing between icon and label: 0.5x icon size (8 px for 16 px icons) `[Repo]`.
- Icon rows: equal spacing, optical alignment (VIG icon panel spaces 8 icons evenly across the panel).

## 7. Colour and background rules

| Background | Icon colour |
|------------|-------------|
| Pure White, Soft Mint, Warm Off-White | Charcoal (VIG renders `#1E1C1A`; use Charcoal, N-05) |
| Forest Green, Pine Green, Charcoal | Pure White |
| Interactive / accent on light | Forest Green (icons are non-text graphics: 3:1 needed, Forest Green gives 3.96) |
| Mint Green | Charcoal |

One colour per icon. Containers optional (C-08): 64 px Soft Mint or Pine Green circle.

## 8. Sizing and proportions

| Size | Stroke | Use `[Repo]` |
|------|--------|-----|
| 16 px | 1 px | UI inline, dense tables |
| 20 px | 1.25 px | Buttons, inputs |
| 24 px | 1.5 px | Default UI, lists |
| 32 px | 2 px | Cards, feature lists |
| 48 px | 3 px | Slides, hero features |
| Print | 4-8 mm, stroke 0.25-0.5 pt | Documents |

## 9. Do's

- Outline icons in Charcoal on Soft Mint cards.
- White icons on a Forest Green band.

## 10. Don'ts

- Filled, duotone, gradient, 3D or emoji-style icons.
- Mixing icon libraries.
- Icons in Mint Green on white (1.59).
- Different stroke weights in one row.

## 13. Application-specific rules

| Application | Rule |
|-------------|------|
| UI screens | 16/20/24 px; interactive icons with accessible names |
| Presentations | 48 px, optional circle container |
| Social | 48-64 px on 1080 px images |
| Documents | 4-6 mm, Charcoal |
| Diagrams | Actor and category icons (`diagrams.md`) |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new icon style; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Use Lucide (interim) or icons from `brand/icons/`; set `stroke-width` to size/16 and `stroke-linecap`/`stroke-linejoin` to round.

## 15. Asset references

- VIG example icons (vector, extracted): `brand/icons/vig-reference/vig-icon-*.svg` (reference only; not a full set)
- Reference: `brand/foundation/reference/vig-17-icons.png`

## 16. Related documentation

- `brand/icons/README.md`
- `brand/tokens/iconography.json`
- `brand/foundation/component-specifications.md` (C-08)
