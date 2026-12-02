---
title: "Pure White #FFFFFF"
type: brand-element
element_id: COL-05
category: colour
status: "approved"
vig_source: 'VIG p.7'
last_updated: 2026-12-02
owner: Jay
tags: [colour, pure-white, secondary]
open_questions: [N-01]
---

# Pure White #FFFFFF

> **Element ID:** `COL-05` · **Status:** approved · **VIG source:** VIG p.7 · **Open questions:** N-01 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Pure White** is a **secondary** colour of the 2026-12 palette. The default page and the colour of the logo on dark.

## 2. Purpose

VIG meaning `[VIG]`: Pure White and Warm Off-White "provide clean, open spaces for a refined visual experience."

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Name | Pure White | `[VIG]` |
| HEX | `#FFFFFF` | `[VIG]` |
| RGB | 255, 255, 255 | computed from HEX |
| CMYK | Not specified; do not derive (N-01) | |
| Pantone | Not specified (N-01) | |
| Classification | Secondary | `[VIG]` |
| Token | `color.pure-white` / `var(--tac-pure-white)` | `design-tokens.md` |

## 5. Usage rules

**Background usage**

| As a background | Allowed | VIG evidence |
|-----------------|---------|--------------|
| Default content page, documents, letter body, card back | Yes | Every VIG content page, letterhead, card back |
| Cards on Soft Mint or Warm Off-White | Yes | |

**Text usage**

| As text | Allowed |
|---------|---------|
| On Pine Green (10.19), Charcoal (15.33) | Yes, any size |
| On Forest Green (3.96) | Large text only |
| On Graphite Grey (5.57) | Yes, but avoid Graphite as a background |
| On Mint Green, Soft Mint, Warm Off-White | Never |

## 7. Colour and background rules

**Recommended combinations**

- White page + Charcoal text + Forest Green accents
- Pine Green or Charcoal + white text and white logo

**Contrast requirements:** body text needs 4.5:1, large text 3:1 (WCAG 2.x AA). Full matrix: `design-tokens.md` section 3.

**Accessibility:** never use colour alone to carry meaning; the palette is green-led, so pair colour with labels, icons or position (`design-rules.md` section 6).

## 10. Don'ts

**Incorrect combinations and restrictions**

- White text on Mint Green or Soft Mint
- Small white text on Forest Green
- Tints, shades or opacity variants not listed in `design-tokens.md` section 7

## 13. Application-specific rules

| Application | Use |
|-------------|-----|
| Everywhere | Default surface, logo on dark, text on dark |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new colour, tint or shade; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Reference the CSS variable (`var(--tac-...)`) or JSON token, never a raw hex typed from memory.
7. Check every text/background pair against `brand/tokens/contrast.json` before presenting.

## 15. Asset references

- Swatches: `brand/colours/` (GPL, ASE, CSS, PNG)
- Reference: `brand/foundation/reference/vig-11-colour-secondary.png`

## 16. Related documentation

- `brand/foundation/design-tokens.md` sections 1-3 (palette, roles, contrast)
- `brand/elements/colour/colour-system.md` (hierarchy and application)
- `brand/elements/colour/colour-combinations-and-contrast.md`
- `brand/tokens/colors.json`, `brand/tokens/contrast.json`
