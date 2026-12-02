---
title: "Mint Green #4EE796"
type: brand-element
element_id: COL-03
category: colour
status: "approved"
vig_source: 'VIG p.7'
last_updated: 2026-12-02
owner: Jay
tags: [colour, mint-green, secondary]
open_questions: [N-01]
---

# Mint Green #4EE796

> **Element ID:** `COL-03` · **Status:** approved · **VIG source:** VIG p.7 · **Open questions:** N-01 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Mint Green** is a **secondary** colour of the 2026-12 palette. A small, bright accent. Same hex as the 2026-11 "Fresh Mint Green", now a secondary colour.

## 2. Purpose

VIG meaning `[VIG]`: Mint Green "adds vibrancy and energy, representing progress, creativity, and innovation."

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Name | Mint Green | `[VIG]` |
| HEX | `#4EE796` | `[VIG]` |
| RGB | 78, 231, 150 | computed from HEX |
| CMYK | Not specified; do not derive (N-01) | |
| Pantone | Not specified (N-01) | |
| Classification | Secondary | `[VIG]` |
| Token | `color.mint-green` / `var(--tac-mint-green)` | `design-tokens.md` |

## 5. Usage rules

**Background usage**

| As a background | Allowed | VIG evidence |
|-----------------|---------|--------------|
| Tags and pills on dark (Charcoal text) | Yes | "Tech Talks" tag |
| Small highlight shapes, edge strips | Yes | Business card bottom strip |
| Full-bleed pages or large areas | No `[Repo]` (overpowering, prints poorly) | |
| Behind logos | No (no approved logo version works on it) | |

**Text usage**

| As text | Allowed |
|---------|---------|
| On Charcoal (9.63) and Pine Green (6.40): numbers, eyebrows, short highlights | Yes |
| On any light background (1.41-1.59) | **Never** |
| On Forest Green (2.49) | No |

## 7. Colour and background rules

**Recommended combinations**

- Charcoal background + Mint Green tag with Charcoal text
- Pine Green background + Mint Green numbers or eyebrow
- Forest Green field + Mint Green pattern lines at 30% (letterhead)
- Forest Green + Mint Green edge strip (business card back)

**Contrast requirements:** body text needs 4.5:1, large text 3:1 (WCAG 2.x AA). Full matrix: `design-tokens.md` section 3.

**Accessibility:** never use colour alone to carry meaning; the palette is green-led, so pair colour with labels, icons or position (`design-rules.md` section 6).

## 10. Don'ts

**Incorrect combinations and restrictions**

- Mint Green text on white, Soft Mint or Warm Off-White
- White text on Mint Green
- Mint Green as a page background
- Mint Green chart bars on white without outline or labels
- Tints, shades or opacity variants not listed in `design-tokens.md` section 7

## 13. Application-specific rules

| Application | Use |
|-------------|-----|
| Social | Event and topic tags on dark posts |
| Presentations | Numbers and eyebrows on dark slides; AI-step accent |
| Print | Small accents only (out of CMYK gamut; Pantone advised, N-01) |
| Web | Focus rings on dark, tags; never body text |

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
