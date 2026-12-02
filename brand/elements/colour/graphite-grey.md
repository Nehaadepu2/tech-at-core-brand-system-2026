---
title: "Graphite Grey #686868"
type: brand-element
element_id: COL-08
category: colour
status: "approved"
vig_source: 'VIG p.7'
last_updated: 2026-12-02
owner: Jay
tags: [colour, graphite-grey, secondary]
open_questions: [N-01]
---

# Graphite Grey #686868

> **Element ID:** `COL-08` · **Status:** approved · **VIG source:** VIG p.7 · **Open questions:** N-01 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Graphite Grey** is a **secondary** colour of the 2026-12 palette. Secondary text, captions, metadata and rules (at 40%).

## 2. Purpose

VIG meaning `[VIG]`: Graphite Grey "offers a balanced neutral for supporting text, icons, and subtle details."

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Name | Graphite Grey | `[VIG]` |
| HEX | `#686868` | `[VIG]` |
| RGB | 104, 104, 104 | computed from HEX |
| CMYK | Not specified; do not derive (N-01) | |
| Pantone | Not specified (N-01) | |
| Classification | Secondary | `[VIG]` |
| Token | `color.graphite-grey` / `var(--tac-graphite-grey)` | `design-tokens.md` |

## 5. Usage rules

**Background usage**

| As a background | Allowed |
|-----------------|---------|
| Large backgrounds | No `[Repo]` (dull; white text 5.57 passes but the palette has better darks) |
| Rules and dividers at 40% opacity | Yes (VIG contents page, imagery list) |

**Text usage**

| As text | Allowed |
|---------|---------|
| Captions, metadata, page ranges, secondary labels on Pure White (5.57), Soft Mint (5.31), Warm Off-White (4.95) | Yes |
| On Mint Green (3.50) | Large only |
| On Charcoal, Pine Green, Forest Green | Never (2.75, 1.83, 1.41) |

## 7. Colour and background rules

**Recommended combinations**

- White page + Charcoal headings + Graphite Grey captions
- Graphite Grey 40% rules between list rows

**Contrast requirements:** body text needs 4.5:1, large text 3:1 (WCAG 2.x AA). Full matrix: `design-tokens.md` section 3.

**Accessibility:** never use colour alone to carry meaning; the palette is green-led, so pair colour with labels, icons or position (`design-rules.md` section 6).

## 10. Don'ts

**Incorrect combinations and restrictions**

- Graphite Grey body text on dark backgrounds (the VIG core-values page does this at 2.75; do not copy)
- Graphite Grey as the main body colour for long text (use Charcoal)
- Tints, shades or opacity variants not listed in `design-tokens.md` section 7

## 13. Application-specific rules

| Application | Use |
|-------------|-----|
| Web / UI | Helper text, placeholders (check 4.5:1), disabled states with a label |
| Documents | Captions, running footer |
| Diagrams | Connector labels, external-system borders |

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
