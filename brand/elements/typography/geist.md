---
title: "Geist (primary typeface)"
type: brand-element
element_id: TYP-01
category: typography
status: "approved"
vig_source: 'VIG p.8'
last_updated: 2026-12-02
owner: Jay
tags: [typography, geist, primary]
open_questions: [N-10]
---

# Geist (primary typeface)

> **Element ID:** `TYP-01` · **Status:** approved · **VIG source:** VIG p.8 · **Open questions:** N-10 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The VIG: "Geist is the primary typeface for tech.at.core. Its clean geometry, balanced proportions, and modern character reflect our technology-first approach while maintaining exceptional readability. From product interfaces to presentations and marketing communications, Geist ensures a consistent, accessible, and professional visual language." 

## 3. Design specifications

| Property | Value |
|----------|-------|
| Designer / licence | Vercel; SIL Open Font License (`brand/typography/files/OFL-Geist.txt`) |
| Weights shown in the VIG specimen | X-Light, Light, Regular, Medium `[VIG]` |
| Weights used by the VIG hierarchy | Bold 700 (H2-H5), ExtraBold 800 (Display, H1) `[VIG]` |
| "X-Light" mapping | ExtraLight 200 (N-10) |
| Files | Static: ExtraLight, Light, Regular, Medium, SemiBold, Bold, ExtraBold, Black. Variable: 100-900 |

## 5. Usage rules

1. Display, H1-H5, eyebrows, labels, numbers, data, buttons in UI where Manrope is not specified.
2. Two-tone display headlines (`brand-design-system.md` 10.1 rule 4) are Geist ExtraBold.
3. X-Light / Light only at 36 px / 24 pt and above.

## 8. Sizing and proportions

Sizes per `type-scale-and-hierarchy.md`.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new typeface, weight or size; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Load fonts from `brand/templates/html/fonts.css` (HTML) or the installed static files (Office); never fall back silently. If Geist or Manrope is unavailable, stop and say so.
7. Use the `type.*` / `slide.*` tokens; do not pick sizes by eye.

## 15. Asset references

- `brand/typography/files/static/Geist-*.ttf`, `variable/Geist-Variable.ttf`

## 16. Related documentation

- `brand/foundation/design-tokens.md` section 4 (all type tokens)
- `brand/foundation/brand-design-system.md` section 4
- `brand/elements/typography/` (all typography documents)
- `brand/tokens/typography.json`; font files `brand/typography/files/`
