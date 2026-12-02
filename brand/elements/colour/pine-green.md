---
title: "Pine Green #064B32"
type: brand-element
element_id: COL-02
category: colour
status: "approved"
vig_source: 'VIG p.6'
last_updated: 2026-12-02
owner: Jay
tags: [colour, pine-green, primary]
open_questions: [N-01]
---

# Pine Green #064B32

> **Element ID:** `COL-02` · **Status:** approved · **VIG source:** VIG p.6 · **Open questions:** N-01 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Pine Green** is a **primary** colour of the 2026-12 palette. The deep, grounding brand green. The dark surface of the identity and the colour of the `t`.

## 2. Purpose

VIG meaning `[VIG]`: "Pine Green (#064B32) represents stability, clarity, and grounded thinking. Inspired by the depth of evergreen landscapes, it communicates trust, confidence, and lasting strength. Its deep, composed tone reflects a brand built on reliability, thoughtful decisions, and sustainable growth."

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Name | Pine Green | `[VIG]` |
| HEX | `#064B32` | `[VIG]` |
| RGB | 6, 75, 50 | computed from HEX |
| CMYK | Not specified; do not derive (N-01) | |
| Pantone | Not specified (N-01) | |
| Classification | Primary | `[VIG]` |
| Token | `color.pine-green` / `var(--tac-pine-green)` | `design-tokens.md` |

## 5. Usage rules

**Background usage**

| As a background | Allowed | VIG evidence |
|-----------------|---------|--------------|
| Section dividers, covers, tagline panels | Yes | Logo, Typography, Patterns, Applications dividers; tagline panel |
| Business card front, diary, merchandise | Yes | Business cards, diary, goodies, T-shirt |
| Document covers, footer bands, header bands | Yes `[Repo]` | |
| Long reading areas | Avoid; dark backgrounds are punctuation | |

**Text usage**

| As text | Allowed |
|---------|---------|
| Headings and body on Pure White (10.19), Soft Mint (9.71), Warm Off-White (9.06) | Yes |
| Text on Mint Green (6.40) | Yes |
| Links on light | Yes, underlined |
| Text on Forest Green or Charcoal | No (2.57, 1.50) |

## 7. Colour and background rules

**Recommended combinations**

- Pine Green field + Soft Mint or white text + Soft Mint pattern lines at 30%
- Pine Green field + white horizontal logotype with tagline (business card, diary)
- Pine Green text on Soft Mint cards
- Pine Green + Mint Green highlight (tags, AI-step accents)

**Contrast requirements:** body text needs 4.5:1, large text 3:1 (WCAG 2.x AA). Full matrix: `design-tokens.md` section 3.

**Accessibility:** never use colour alone to carry meaning; the palette is green-led, so pair colour with labels, icons or position (`design-rules.md` section 6).

## 10. Don'ts

**Incorrect combinations and restrictions**

- Pine Green text on Forest Green or Charcoal
- Full-colour logo on Pine Green
- Pine Green and Charcoal as adjacent large fields (too close in value, 1.50)
- Tints, shades or opacity variants not listed in `design-tokens.md` section 7

## 13. Application-specific rules

| Application | Use |
|-------------|-----|
| Web | Dark sections, footer, link colour on light |
| Presentations | Covers (S-01), dark dividers (S-03d), feature panels (S-10) |
| Print | Business card front, document covers, diary, merchandise |
| Social | Alternative dark background |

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
- Reference: `brand/foundation/reference/vig-10-colour-primary.png`

## 16. Related documentation

- `brand/foundation/design-tokens.md` sections 1-3 (palette, roles, contrast)
- `brand/elements/colour/colour-system.md` (hierarchy and application)
- `brand/elements/colour/colour-combinations-and-contrast.md`
- `brand/tokens/colors.json`, `brand/tokens/contrast.json`
