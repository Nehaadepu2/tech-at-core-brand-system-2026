---
title: "Logo colour variations"
type: brand-element
element_id: LOGO-04
category: logo
status: "approved (two colourways)"
vig_source: 'VIG pp.3-4'
last_updated: 2026-12-02
owner: Jay
tags: [logo, colour]
open_questions: [N-04]
---

# Logo colour variations

> **Element ID:** `LOGO-04` · **Status:** approved (two colourways) · **VIG source:** VIG pp.3-4 · **Open questions:** N-04 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The logo exists in exactly **two colourways**: full colour and white. The VIG: "Use the dark version on light backgrounds and the light version on dark backgrounds while maintaining the approved brand colors and proportions." 

## 3. Design specifications

| Colourway | Mark `t` | Mark `c` | Wordmark | Tagline |
|-----------|----------|----------|----------|---------|
| **Full colour** ("dark version") | Pine Green `#064B32` | Forest Green `#00943C` | Forest Green `#00943C` | not supplied |
| **White** ("light version") | Pure White | Pure White | Pure White | Pure White |

Presentation tiles in the VIG: white rounded tile behind the full-colour mark; Forest Green rounded tile behind white versions. The tiles are used as app icons (`app-icon-and-favicon.md`).

## 5. Usage rules

1. Choose by background: full colour on light, white on dark (`logo-on-light-backgrounds.md`, `logo-on-dark-backgrounds.md`).
2. No one-colour, black, grey, Mint Green, gold-foil or gradient versions (N-04). If production needs one-colour (embroidery, engraving, emboss), ask the designer; do not make one.
3. Foil, spot UV, emboss or deboss are production finishes of an approved colourway, not new colourways (N-25).

## 10. Don'ts

- All-Forest-Green mark; Pine Green wordmark; Mint Green mark; black logo; outlined logo; gradient logo.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new logo, lockup or logo colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Insert logo files as images (`<img>`, SVG `<use>`, picture placeholders); never rebuild the logo with text, shapes or icon fonts.
7. State in your summary which logo file you used and its rendered width.

## 15. Asset references

- Full colour: `brand/logos/interim/tac-logomark-color.svg`, `brand/logos/interim/tac-logo-horizontal-color.svg`
- White: `brand/logos/interim/tac-logomark-white.svg`, `brand/logos/interim/tac-logo-horizontal-white.svg`, `brand/logos/interim/tac-logo-horizontal-tagline-white.svg`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 2
- `brand/logos/README.md` (files and status)
- `brand/elements/logo/` (all logo documents)
- `brand/tokens/logo.json`
