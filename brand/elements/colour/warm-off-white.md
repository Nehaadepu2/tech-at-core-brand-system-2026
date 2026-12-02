---
title: "Warm Off-White #F4F1EE"
type: brand-element
element_id: COL-06
category: colour
status: "approved"
vig_source: 'VIG p.7'
last_updated: 2026-12-02
owner: Jay
tags: [colour, warm-off-white, secondary]
open_questions: [N-01]
---

# Warm Off-White #F4F1EE

> **Element ID:** `COL-06` · **Status:** approved · **VIG source:** VIG p.7 · **Open questions:** N-01 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Warm Off-White** is a **secondary** colour of the 2026-12 palette. A warm light surface. Adds softness where pure white feels clinical.

## 2. Purpose

VIG meaning `[VIG]`: Pure White and Warm Off-White "provide clean, open spaces for a refined visual experience."

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Name | Warm Off-White | `[VIG]` |
| HEX | `#F4F1EE` | `[VIG]` |
| RGB | 244, 241, 238 | computed from HEX |
| CMYK | Not specified; do not derive (N-01) | |
| Pantone | Not specified (N-01) | |
| Classification | Secondary | `[VIG]` |
| Token | `color.warm-off-white` / `var(--tac-warm-off-white)` | `design-tokens.md` |

## 5. Usage rules

**Background usage**

| As a background | Allowed |
|-----------------|---------|
| Warm page background, panels, data-store nodes in diagrams `[Repo]` | Yes |
| Print stock colour reference for premium paper `[Repo]` | Yes (match by stock, not by ink) |

**Text usage**

| As text | Allowed |
|---------|---------|
| Display text on Pine Green / Charcoal (the VIG uses it for divider display text) | Yes |
| On light backgrounds | Never |

## 7. Colour and background rules

**Recommended combinations**

- Warm Off-White page + Charcoal text + Pine Green headings
- Pine Green divider + Warm Off-White display caps (VIG Typography and Merchandise dividers)

**Contrast requirements:** body text needs 4.5:1, large text 3:1 (WCAG 2.x AA). Full matrix: `design-tokens.md` section 3.

**Accessibility:** never use colour alone to carry meaning; the palette is green-led, so pair colour with labels, icons or position (`design-rules.md` section 6).

## 10. Don'ts

**Incorrect combinations and restrictions**

- Warm Off-White next to Soft Mint as two adjacent surfaces (cool vs warm clash, 1.07 contrast)
- Text in Warm Off-White on white
- Tints, shades or opacity variants not listed in `design-tokens.md` section 7

## 13. Application-specific rules

| Application | Use |
|-------------|-----|
| Documents | Optional page or panel tint (prints as a light tint; prefer paper colour) |
| Web | Alternate warm section |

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
