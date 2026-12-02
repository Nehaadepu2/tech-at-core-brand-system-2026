---
title: "Logo on dark backgrounds"
type: brand-element
element_id: LOGO-06
category: logo
status: "approved"
vig_source: 'VIG pp.3-4, 17-22'
last_updated: 2026-12-02
owner: Jay
tags: [logo, background, dark]
open_questions: [N-04]
---

# Logo on dark backgrounds

> **Element ID:** `LOGO-06` · **Status:** approved · **VIG source:** VIG pp.3-4, 17-22 · **Open questions:** N-04 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Which logo to use on the dark and saturated colours of the palette and on photography.

## 3. Design specifications

| Background | Logo | VIG evidence |
|------------|------|--------------|
| Forest Green `#00943C` | White (3.96:1) | Logo page tiles, letterhead header, hiring post, closing |
| Pine Green `#064B32` | White (10.19:1) | Business card front, diary, goodies, T-shirt |
| Charcoal `#252525` | White (15.33:1) | Event social post |
| Dark photography | White on a calm dark area | (not shown; `[Repo]`) |
| Mint Green `#4EE796` | No approved version (white 1.59:1, full colour fails) | n/a |

## 5. Usage rules

1. White versions only on Forest Green, Pine Green and Charcoal.
2. Never place the full-colour logo on Forest Green or Pine Green: the matching greens disappear.
3. On photography, the clearspace area must be a calm, dark region with at least 3:1 against white.

## 10. Don'ts

- Full-colour logo on Pine Green (the `t` vanishes); white logo on Mint Green; logo over a bright sky in a photo.

## 13. Application-specific rules

| Application | Logo |
|-------------|------|
| Social avatar | `tac-logomark-tile-forest.svg` (works on any feed background) |
| Business card front, diary | White horizontal logotype with tagline on Pine Green |
| Event screens | White on Charcoal or Pine Green |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new logo, lockup or logo colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Insert logo files as images (`<img>`, SVG `<use>`, picture placeholders); never rebuild the logo with text, shapes or icon fonts.
7. State in your summary which logo file you used and its rendered width.

## 15. Asset references

- `brand/logos/interim/tac-logomark-white.svg`, `brand/logos/interim/tac-logo-horizontal-white.svg`, `brand/logos/interim/tac-logo-horizontal-tagline-white.svg`, `brand/logos/interim/tac-logomark-tile-forest.svg`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 2
- `brand/logos/README.md` (files and status)
- `brand/elements/logo/` (all logo documents)
- `brand/tokens/logo.json`
