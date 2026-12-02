---
title: "Soft Mint #E9FFEF"
type: brand-element
element_id: COL-04
category: colour
status: "approved"
vig_source: 'VIG p.7'
last_updated: 2026-12-02
owner: Jay
tags: [colour, soft-mint, secondary]
open_questions: [N-01]
---

# Soft Mint #E9FFEF

> **Element ID:** `COL-04` · **Status:** approved · **VIG source:** VIG p.7 · **Open questions:** N-01 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Soft Mint** is a **secondary** colour of the 2026-12 palette. The light brand tint. Light section backgrounds, cards and text on dark.

## 2. Purpose

VIG meaning `[VIG]`: Soft Mint "introduces a light, calming touch that supports clarity and approachability."

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Name | Soft Mint | `[VIG]` |
| HEX | `#E9FFEF` | `[VIG]` |
| RGB | 233, 255, 239 | computed from HEX |
| CMYK | Not specified; do not derive (N-01) | |
| Pantone | Not specified (N-01) | |
| Classification | Secondary | `[VIG]` |
| Token | `color.soft-mint` / `var(--tac-soft-mint)` | `design-tokens.md` |

## 5. Usage rules

**Background usage**

| As a background | Allowed | VIG evidence |
|-----------------|---------|--------------|
| Light section dividers and feature pages (with Core Flow Ambient) | Yes | Brand model, Colour, Iconography, Imagery dividers |
| Panels behind visuals (type specimens, icon rows) | Yes | Geist and Manrope panels, icon panel |
| Cards and zebra rows on white | Yes `[Repo]` | |
| Merchandise colourway | Yes | Soft Mint tote, mug, bottle, T-shirt |

**Text usage**

| As text | Allowed |
|---------|---------|
| On Pine Green (9.71) and Charcoal (14.61): headlines, body, display | Yes |
| On Forest Green (3.78) | Large text only (display, headlines) |
| On light backgrounds (1.05-1.52) | Never |

## 7. Colour and background rules

**Recommended combinations**

- Soft Mint page + Charcoal text + Forest Green display accent
- Pine Green field + Soft Mint headline and body
- Charcoal social post + Soft Mint highlight word
- Soft Mint card on white page

**Contrast requirements:** body text needs 4.5:1, large text 3:1 (WCAG 2.x AA). Full matrix: `design-tokens.md` section 3.

**Accessibility:** never use colour alone to carry meaning; the palette is green-led, so pair colour with labels, icons or position (`design-rules.md` section 6).

## 10. Don'ts

**Incorrect combinations and restrictions**

- Soft Mint text on white or Warm Off-White
- Soft Mint and Pure White as the only contrast between two adjacent areas (1.05: separate with a rule or spacing)
- Tints, shades or opacity variants not listed in `design-tokens.md` section 7

## 13. Application-specific rules

| Application | Use |
|-------------|-----|
| Web | Alternate section background, cards, input fills |
| Presentations | Light dividers (S-03), panels |
| Social | Text and highlights on dark posts; "Apply Now" pill |
| Merchandise | Light colourway |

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
