---
title: "Colour combinations and contrast"
type: brand-element
element_id: COL-09
category: colour
status: "computed; rules [Repo]"
vig_source: 'VIG pp.6-7, applications'
last_updated: 2026-12-02
owner: Jay
tags: [colour, contrast, accessibility, combinations]
open_questions: [N-09]
---

# Colour combinations and contrast

> **Element ID:** `COL-09` · **Status:** computed; rules [Repo] · **VIG source:** VIG pp.6-7, applications · **Open questions:** N-09 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Which text-on-background pairs are allowed, computed from the VIG hex values (WCAG 2.x). Incorrect combinations are listed explicitly.

## 3. Design specifications

**Approved text pairs**

| Text | Background | Ratio | Allowed for |
|------|------------|-------|-------------|
| Charcoal | Pure White / Soft Mint / Warm Off-White | 15.33 / 14.61 / 13.62 | All text |
| Pine Green | Pure White / Soft Mint / Warm Off-White | 10.19 / 9.71 / 9.06 | All text |
| Graphite Grey | Pure White / Soft Mint / Warm Off-White | 5.57 / 5.31 / 4.95 | Supporting text |
| Pure White / Soft Mint | Pine Green | 10.19 / 9.71 | All text |
| Pure White / Soft Mint | Charcoal | 15.33 / 14.61 | All text |
| Mint Green | Charcoal / Pine Green | 9.63 / 6.40 | All text (accents) |
| Charcoal / Pine Green | Mint Green | 9.63 / 6.40 | All text (tags) |
| Forest Green | Pure White / Soft Mint / Warm Off-White | 3.96 / 3.78 / 3.52 | **Large text only** |
| Pure White / Soft Mint | Forest Green | 3.96 / 3.78 | **Large text only** |

**Incorrect combinations (never)**

| Text | Background | Ratio |
|------|------------|-------|
| Mint Green | Pure White, Soft Mint, Warm Off-White | 1.59, 1.52, 1.41 |
| Pure White / Soft Mint / Warm Off-White | each other | 1.05-1.13 |
| Graphite Grey | Charcoal, Pine Green, Forest Green | 2.75, 1.83, 1.41 |
| Pine Green | Charcoal, Forest Green | 1.50, 2.57 |
| Forest Green | Pine Green, Mint Green | 2.57, 2.49 |
| Any small text | Forest Green | 3.96 max |

## 5. Usage rules

1. Large text = 24 px+ regular or 18.66 px+ bold (18 pt / 14 pt bold in print).
2. Non-text graphics (icons, pattern lines, chart marks) need 3:1 when they carry meaning; decorative patterns are exempt but must not reduce text contrast.
3. Text over Core Flow Ambient: compute against the darkest line pixel; if it drops below the pair's minimum, move the text or reduce the pattern.
4. The VIG's own social posts set small white text (URLs, details) on Forest Green; do not copy at small sizes (N-09). Use 28 px+ bold on 1080 px images.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new colour pair; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Report the contrast ratio of every text/background pair used.

## 15. Asset references

- `brand/tokens/contrast.json`

## 16. Related documentation

- `brand/foundation/design-tokens.md` sections 1-3 (palette, roles, contrast)
- `brand/elements/colour/colour-system.md` (hierarchy and application)
- `brand/elements/colour/colour-combinations-and-contrast.md`
- `brand/tokens/colors.json`, `brand/tokens/contrast.json`
