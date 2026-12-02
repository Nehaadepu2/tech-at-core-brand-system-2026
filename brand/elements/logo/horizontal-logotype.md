---
title: "Horizontal logotype (secondary logo)"
type: brand-element
element_id: LOGO-02
category: logo
status: "approved design; interim files"
vig_source: 'VIG p.4 "Horizontal Logotype"'
last_updated: 2026-12-02
owner: Jay
tags: [logo, horizontal, wordmark, secondary]
open_questions: [N-02, N-04, N-26]
---

# Horizontal logotype (secondary logo)

> **Element ID:** `LOGO-02` · **Status:** approved design; interim files · **VIG source:** VIG p.4 "Horizontal Logotype" · **Open questions:** N-02, N-04, N-26 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The horizontal logotype is the mark followed by the **`tech.at.core`** wordmark on one line. The VIG: "the preferred version when the logo needs to fit within wide layouts or limited vertical space. It ensures maximum readability while maintaining the integrity and consistency of the tech.at.core brand across all touchpoints."

This repo calls it the **secondary logo** because the VIG lists the logomark first; in practice it is the most-used lockup (covers, headers, social, letterhead).

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Structure | Mark left, wordmark right, both vertically centred | `[VIG]` |
| Wordmark | `tech.at.core`, lowercase, custom-drawn letterforms (rounded, geometric sans); not a typeset font | `[Measured]` |
| Aspect ratio | 6.53 : 1 (333.1 x 51 units) | `[Measured]` |
| X (mark height) | Unit for clearspace | `[VIG]` |
| Mark-to-wordmark gap | about 0.25 X | `[Measured]` |
| Wordmark width | about 5.35 X | `[Measured]` |
| Mark in this lockup | Shorter `t` ascender than the standalone logomark (aspect about 0.92) | `[Measured]`, N-26 |

## 4. Approved variations

| Variation | File | Use on |
|-----------|------|--------|
| Full colour (Pine Green `t`, Forest Green `c` and wordmark) | `tac-logo-horizontal-color.svg` | Pure White, Soft Mint, Warm Off-White |
| White | `tac-logo-horizontal-white.svg` | Forest Green, Pine Green, Charcoal, dark imagery |
| White on Forest Green tile (VIG presentation) | `tac-logo-horizontal-on-forest.svg` | Where a self-contained badge is needed (partner pages, event screens) |
| With tagline | see `horizontal-logotype-tagline.md` | |

## 5. Usage rules

1. Default lockup for covers, website headers, email headers, social posts, letterheads.
2. Do not use below 120 px wide on screen; switch to the logomark.
3. Never typeset `tech.at.core` next to the mark to imitate the lockup.

## 6. Placement and composition

- Clearspace: 1/2 X on all sides (`logo-clearspace.md`).
- Placement: top-left on covers, headers and social posts (VIG letterhead, social), centred-left on the business card front.
- Align the left edge of the mark to the layout margin; align the wordmark baseline region with nothing else.

## 7. Colour and background rules

Full colour on Pure White, Soft Mint, Warm Off-White. White on Forest Green, Pine Green, Charcoal. The VIG shows white on Forest Green (letterhead, social, logo page), on Pine Green (business card, diary) and on Charcoal (social).

## 8. Sizing and proportions

- Digital minimum **120 px wide** `[VIG]`.
- Print minimum: VIG states **10 mm wide** (N-02, likely copied from the logomark). `[Repo]` interim: **30 mm**.
- Typical: website header 140-180 px, slide cover 260-320 px, social post 180-240 px on 1080 wide, letterhead 40-50 mm.

## 9. Do's

- Use the white version top-left on Forest Green social posts.
- Keep the gap and proportions exactly as drawn.

## 10. Don'ts

- Do not stack the wordmark under the mark (no stacked lockup exists).
- Do not swap in the standalone logomark (different `t` height).
- Do not change the wordmark colour to Pine Green or Charcoal.
- Do not place it on Mint Green.

## 12. Incorrect usage examples

- `tech.at.core` typed in Geist next to the mark.
- Horizontal logotype at 90 px wide in a mobile header (use the logomark).

## 13. Application-specific rules

| Application | Size / position |
|-------------|-----------------|
| Website header | 140-180 px wide, top-left, white or full colour per header colour |
| Slide cover (S-01) | 260-320 px, top-left, white on Pine Green |
| Social post | 180-240 px, top-left |
| Letterhead | white, in the Forest Green header band, left margin |
| Email signature | 160 px PNG (2x asset 320 px) |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new logo, lockup or logo colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Insert logo files as images (`<img>`, SVG `<use>`, picture placeholders); never rebuild the logo with text, shapes or icon fonts.
7. State in your summary which logo file you used and its rendered width.

## 15. Asset references

- `brand/logos/interim/tac-logo-horizontal-color.svg`, `brand/logos/interim/tac-logo-horizontal-white.svg`, `brand/logos/interim/tac-logo-horizontal-on-forest.svg`
- PNG 1200 px wide and PDF: `brand/logos/interim/png/`, `brand/logos/interim/pdf/`
- Reference: `brand/foundation/reference/vig-07-logo-horizontal.png`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 2
- `brand/logos/README.md` (files and status)
- `brand/elements/logo/` (all logo documents)
- `brand/tokens/logo.json`
