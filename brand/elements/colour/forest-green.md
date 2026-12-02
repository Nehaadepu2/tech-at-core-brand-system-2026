---
title: "Forest Green #00943C"
type: brand-element
element_id: COL-01
category: colour
status: "approved"
vig_source: 'VIG p.6'
last_updated: 2026-12-02
owner: Jay
tags: [colour, forest-green, primary]
open_questions: [N-01, N-09]
---

# Forest Green #00943C

> **Element ID:** `COL-01` · **Status:** approved · **VIG source:** VIG p.6 · **Open questions:** N-01, N-09 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

**Forest Green** is a **primary** colour of the 2026-12 palette. The vibrant, signature brand green. The colour people should remember.

## 2. Purpose

VIG meaning `[VIG]`: "Forest Green (#00943C) represents growth, progress, and forward-thinking innovation. Inspired by the vitality of nature, it brings energy, optimism, and a sense of possibility to the brand. Its vibrant character reflects continuous evolution, collaboration, and technology designed to create meaningful impact."

## 3. Design specifications

| Property | Value | Source |
|----------|-------|--------|
| Name | Forest Green | `[VIG]` |
| HEX | `#00943C` | `[VIG]` |
| RGB | 0, 148, 60 | computed from HEX |
| CMYK | Not specified; do not derive (N-01) | |
| Pantone | Not specified (N-01) | |
| Classification | Primary | `[VIG]` |
| Token | `color.forest-green` / `var(--tac-forest-green)` | `design-tokens.md` |

## 5. Usage rules

**Background usage**

| As a background | Allowed | VIG evidence |
|-----------------|---------|--------------|
| Full-bleed brand field (closing, social posts, letterhead header band, logo tiles, app icon) | Yes | Closing page, hiring post, letterhead, logo page |
| Large content areas with body text | No (white body text is large-text only on it) | |
| Buttons and pills | Yes, with white text at 20 px+ medium/bold | "Register Now" |

**Text usage**

| As text | Allowed |
|---------|---------|
| Display words, two-tone headlines, section numbers, H1-H3 on white / Soft Mint / Warm Off-White | Yes (large text: 3.96 / 3.78 / 3.52) |
| Bold labels 18.66 px+ (e.g. signature title, list numbers) | Yes |
| Body text, captions, small labels | **No** (fails 4.5:1) |
| Text on Pine Green, Mint Green, Charcoal | No (2.57, 2.49, 3.87: below body contrast and visually muddy) |

## 7. Colour and background rules

**Recommended combinations**

- Forest Green field + Pure White / Soft Mint headline (large)
- Pure White page + Forest Green display accent + Charcoal text
- Forest Green field + Mint Green pattern lines at 30%
- Forest Green + Pine Green (logo, merchandise strips) side by side, never text on each other

**Contrast requirements:** body text needs 4.5:1, large text 3:1 (WCAG 2.x AA). Full matrix: `design-tokens.md` section 3.

**Accessibility:** never use colour alone to carry meaning; the palette is green-led, so pair colour with labels, icons or position (`design-rules.md` section 6).

## 10. Don'ts

**Incorrect combinations and restrictions**

- Forest Green body text on white
- Small white text (URLs, captions under 18.66 px bold) on Forest Green (N-09)
- Forest Green text on Mint Green or Pine Green
- Full-colour logo on Forest Green
- Tints, shades or opacity variants not listed in `design-tokens.md` section 7

## 13. Application-specific rules

| Application | Use |
|-------------|-----|
| Web | Primary buttons, links on hover, hero brand bands, section numbers |
| Social | Default brand background for hiring and announcements |
| Print | Letterhead band, card edge strip; proof carefully in CMYK |
| Presentations | Closing slide, display accents, numbers |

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
