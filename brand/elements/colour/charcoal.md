---
title: "Charcoal #252525"
type: brand-element
element_id: COL-07
category: colour
status: "approved"
vig_source: 'VIG p.7'
last_updated: 2026-12-02
owner: Jay
tags: [colour, charcoal, secondary]
open_questions: [N-01, N-05]
---

# Charcoal #252525

> **Element ID:** `COL-07` · **Status:** approved · **VIG source:** VIG p.7 · **Open questions:** N-01, N-05 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Charcoal** is a **secondary** colour of the 2026-12 palette. The text colour and the neutral dark surface. Replaces every near-black the VIG file renders (`#080809`, `#1E1C1A`).

## 2. Purpose

VIG meaning `[VIG]`: Charcoal "adds depth and contrast."

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Name | Charcoal | `[VIG]` |
| HEX | `#252525` | `[VIG]` |
| RGB | 37, 37, 37 | computed from HEX |
| CMYK | Not specified; do not derive (N-01) | |
| Pantone | Not specified (N-01) | |
| Classification | Secondary | `[VIG]` |
| Token | `color.charcoal` / `var(--tac-charcoal)` | `design-tokens.md` |

## 5. Usage rules

**Background usage**

| As a background | Allowed | VIG evidence |
|-----------------|---------|--------------|
| Neutral dark social posts, event screens | Yes | "Tech Talks" post |
| Dark brand pages (core values, imagery) | Yes (VIG renders `#080809`; use Charcoal, N-05) | |

**Text usage**

| As text | Allowed |
|---------|---------|
| Headings and body on Pure White (15.33), Soft Mint (14.61), Warm Off-White (13.62), Mint Green (9.63) | Yes, default text colour |
| On Forest Green (3.87) | Large only; prefer white |
| On Pine Green / Graphite Grey | No |

## 7. Colour and background rules

**Recommended combinations**

- Charcoal text on white (body default)
- Charcoal background + white text + Mint Green tag + Forest Green button
- Charcoal text on Mint Green tags

**Contrast requirements:** body text needs 4.5:1, large text 3:1 (WCAG 2.x AA). Full matrix: `design-tokens.md` section 3.

**Accessibility:** never use colour alone to carry meaning; the palette is green-led, so pair colour with labels, icons or position (`design-rules.md` section 6).

## 10. Don'ts

**Incorrect combinations and restrictions**

- Pure black `#000000` or `#080809` instead of Charcoal
- Charcoal text on Pine Green
- Graphite Grey text on Charcoal (2.75)
- Tints, shades or opacity variants not listed in `design-tokens.md` section 7

## 13. Application-specific rules

| Application | Use |
|-------------|-----|
| All | Body and heading text, icons on light, table rules (2 px) |
| Social / events | Neutral dark background |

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
