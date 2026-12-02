---
title: "Graphic elements system"
type: brand-element
element_id: GE-00
category: graphic-elements
status: "approved; interim files"
vig_source: 'VIG p.15 "Graphic elements"'
last_updated: 2026-12-02
owner: Jay
tags: [graphic-elements, system, marks, frames, lines, accents]
open_questions: [N-18]
---

# Graphic elements system

> **Element ID:** `GE-00` · **Status:** approved; interim files · **VIG source:** VIG p.15 "Graphic elements" · **Open questions:** N-18 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The VIG: "Small elements built from Core Flow for everyday assets: marks, frames, lines and accents. Use one or two per layout."

Twelve elements in four categories `[VIG]`. They are the brand's illustration and ornament vocabulary: the 2026-12 VIG has no other illustration style (`brand/illustrations/README.md`).

## 3. Design specifications

| Element | Category `[VIG]` | Concept `[Measured]` | Document |
|---------|----------|---------|----------|
| Mark Full | Marks | A complete small fingerprint | `mark-full.md` |
| Mark Half | Marks | The upper half: nested arches | `mark-half.md` |
| Mark Quarter | Marks | A quarter: nested quarter arcs | `mark-quarter.md` |
| Bullet | Marks | A tiny three-ridge fingerprint | `bullet.md` |
| Bracket Frame | Framing | Four double-line corner brackets | `bracket-frame.md` |
| Corner Accent | Framing | Dashed quarter arcs radiating from a corner | `corner-accent.md` |
| Number Holder | Framing | Double-outline rounded square with gaps | `number-holder.md` |
| Pill Frame | Framing | Double-outline pill with gaps | `pill-frame.md` |
| Badge Seal | Accents | Small fingerprint inside a dashed ring | `badge-seal.md` |
| Border Strip | Lines | A row of small arches | `border-strip.md` |
| Underline | Lines | Three stacked, gently curved strokes | `underline.md` |
| Wave Strip | Lines | Three wavy broken lines | `wave-strip.md` |

Line: same family as Core Flow (monoline, rounded ends, broken ridges). In the VIG they are drawn black on white for presentation.

## 5. Usage rules

1. **One or two per layout** `[VIG]`.
2. One colour per element, from: Charcoal, Pine Green or Forest Green on light; Soft Mint, Mint Green or white on dark `[Repo]` (N-18).
3. Scale uniformly; keep line weight visually equal to body-text stems (about 1.5-3 px on screen, 0.5-0.75 pt in print) `[Repo]`.
4. Never redraw; never combine elements into new composite marks.
5. Graphic elements may be complete (they are objects), unlike patterns which bleed.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new graphic element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Count graphic elements per layout; stop at two.
7. Use the SVG file; recolour all paths together to one approved colour.

## 15. Asset references

- `brand/graphic-elements/interim/` (12 SVG files)
- Reference: `brand/foundation/reference/vig-22-graphic-elements.png`

## 16. Related documentation

- `brand/elements/graphic-elements/graphic-elements-system.md` (shared rules)
- `brand/elements/patterns/pattern-system.md` (the Core Flow line family)
- `brand/graphic-elements/README.md` (files)
- `brand/tokens/patterns.json`
