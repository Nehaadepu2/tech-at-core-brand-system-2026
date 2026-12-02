---
title: "Colour system and hierarchy"
type: brand-element
element_id: COL-00
category: colour
status: "approved palette; hierarchy [Repo]/[Measured]"
vig_source: 'VIG pp.6-7 and applications'
last_updated: 2026-12-02
owner: Jay
tags: [colour, hierarchy, system]
open_questions: [N-01, N-05]
---

# Colour system and hierarchy

> **Element ID:** `COL-00` · **Status:** approved palette; hierarchy [Repo]/[Measured] · **VIG source:** VIG pp.6-7 and applications · **Open questions:** N-01, N-05 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The 2026-12 palette has **two primary greens** and **six secondary colours**. The VIG: "The brand color palette is a key element of our visual identity, ensuring consistency across all brand touchpoints. Each color has a defined purpose and should be used according to the brand guidelines. Always use the approved color values to maintain a cohesive, recognizable, and professional brand presence." 

## 3. Design specifications

| Class | Colour | Hex | Document |
|-------|--------|-----|----------|
| Primary | Forest Green | `#00943C` | `forest-green.md` |
| Primary | Pine Green | `#064B32` | `pine-green.md` |
| Secondary (accent) | Mint Green | `#4EE796` | `mint-green.md` |
| Secondary (light) | Soft Mint | `#E9FFEF` | `soft-mint.md` |
| Secondary (light) | Pure White | `#FFFFFF` | `pure-white.md` |
| Secondary (light) | Warm Off-White | `#F4F1EE` | `warm-off-white.md` |
| Secondary (dark neutral) | Charcoal | `#252525` | `charcoal.md` |
| Secondary (mid neutral) | Graphite Grey | `#686868` | `graphite-grey.md` |

## 5. Usage rules

**Hierarchy `[Repo]`** (how much of each colour a typical layout uses, from the VIG's own pages):

| Level | Colours | Typical share | Job |
|-------|---------|---------------|-----|
| 1 Surface | Pure White, Soft Mint, Warm Off-White | 60-80% | Space and calm |
| 2 Brand | Forest Green, Pine Green | 10-30% | Recognition: fields, dividers, display accents, logo |
| 3 Text | Charcoal, Graphite Grey | as needed | Reading |
| 4 Accent | Mint Green | under 5% | Energy: tags, numbers on dark, strips |

Dark-led surfaces (dividers, covers, business card front, social) invert this: Pine Green / Forest Green / Charcoal surface, Soft Mint / white text, Mint Green accent.

**Rules:**

1. Only these eight colours. No tints (`design-tokens.md` 1.3); opacity only where specified (7).
2. One brand field per surface (Forest Green or Pine Green), not both as large adjacent areas.
3. Mint Green is an accent, never a field.
4. Never use the off-palette values rendered in the VIG file (`design-tokens.md` 1.2).

## 13. Application-specific rules

**Digital (RGB/hex):** use hex or CSS variables exactly. sRGB colour profile on all exports.

**Print (CMYK):** no official CMYK or Pantone values exist (N-01). The printer converts from hex with their profile; always hard-proof Forest Green, Pine Green and Mint Green together on the real stock. Mint Green is outside common CMYK gamuts; prefer a Pantone spot for business cards and merchandise once supplied.

**Merchandise and textiles:** match garment/product colours physically to Pine Green and Soft Mint swatches (VIG goodies and T-shirts); request supplier lab dips (N-25).

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new colour; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Keep a colour budget: count the surface share and confirm Mint Green stays under 5%.

## 15. Asset references

- `brand/colours/` swatch files
- `brand/tokens/colors.json`

## 16. Related documentation

- `brand/foundation/design-tokens.md` sections 1-3 (palette, roles, contrast)
- `brand/elements/colour/colour-system.md` (hierarchy and application)
- `brand/elements/colour/colour-combinations-and-contrast.md`
- `brand/tokens/colors.json`, `brand/tokens/contrast.json`
