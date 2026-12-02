---
title: "Manrope (secondary typeface)"
type: brand-element
element_id: TYP-02
category: typography
status: "approved"
vig_source: 'VIG p.9'
last_updated: 2026-12-02
owner: Jay
tags: [typography, manrope, secondary]
open_questions: [N-10]
---

# Manrope (secondary typeface)

> **Element ID:** `TYP-02` · **Status:** approved · **VIG source:** VIG p.9 · **Open questions:** N-10 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The VIG: "Manrope is the Secondary typeface of the tech.at.core, chosen for its exceptional readability, clean aesthetics, and modern versatility. It complements our primary typeface, Geist, by bringing clarity and warmth to longer content while maintaining a consistent and professional visual language." 

## 3. Design specifications

| Property | Value |
|----------|-------|
| Licence | SIL Open Font License (`brand/typography/files/OFL-Manrope.txt`) |
| Weights shown in the VIG specimen | X-Light, Light, Regular, Medium `[VIG]` |
| Weight used by the VIG hierarchy | Regular 400 (all body sizes) `[VIG]` |
| Files | Static: ExtraLight, Light, Regular, Medium, SemiBold, Bold, ExtraBold. Variable: 200-800 |

## 5. Usage rules

1. Body Large, Regular, Small; long-form text; captions; footers; buttons and pills (Medium 500, `[Measured]` from social posts).
2. Inline emphasis: Manrope Bold 700 for a few words (the VIG purpose text bolds its opening clause), never whole paragraphs.
3. Never for display or H1-H3.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new typeface, weight or size; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Load fonts from `brand/templates/html/fonts.css` (HTML) or the installed static files (Office); never fall back silently. If Geist or Manrope is unavailable, stop and say so.
7. Use the `type.*` / `slide.*` tokens; do not pick sizes by eye.

## 15. Asset references

- `brand/typography/files/static/Manrope-*.ttf`, `variable/Manrope-Variable.ttf`

## 16. Related documentation

- `brand/foundation/design-tokens.md` section 4 (all type tokens)
- `brand/foundation/brand-design-system.md` section 4
- `brand/elements/typography/` (all typography documents)
- `brand/tokens/typography.json`; font files `brand/typography/files/`
