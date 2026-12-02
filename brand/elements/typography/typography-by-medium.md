---
title: "Typography across web, presentations, social media and documents"
type: brand-element
element_id: TYP-05
category: typography
status: "approved hierarchy; medium scales [Measured]/[Repo]"
vig_source: 'VIG pp.8-10, 17-19'
last_updated: 2026-12-02
owner: Jay
tags: [typography, web, presentations, social, documents]
open_questions: [N-11, N-15]
---

# Typography across web, presentations, social media and documents

> **Element ID:** `TYP-05` · **Status:** approved hierarchy; medium scales [Measured]/[Repo] · **VIG source:** VIG pp.8-10, 17-19 · **Open questions:** N-11, N-15 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

How the type system maps to each medium. One hierarchy, four scales.

## 13. Application-specific rules

**Web and UI:** the VIG hierarchy (`type-scale-and-hierarchy.md`) as-is, with the responsive steps; body 16/24; minimum 14 px. CSS: `font: var(--tac-type-h2);` etc. from `tokens.css`.

**Presentations (1920 x 1080):** slide scale `design-tokens.md` 4.5 `[Measured]`: mega 200, section number 300, H1 72, H2 54 (slide titles), H3 44, H4 36, subhead 24 bold, body 24/36, small body 20/30, eyebrow 16, footer 20. Minimum 20 px. PowerPoint: px x 0.5 = pt (body 12 pt on a 13.333 in slide).

**Social media (1080 px wide):** headline Geist Bold 88-120 px, subline Manrope 32-40 px, labels and handles 28 px minimum, button text 28-32 px Manrope Medium `[Repo]` scaled from the VIG posts.

**Documents and print (pt):** `design-tokens.md` 4.6: Title 28, Heading 1 18, Heading 2 13 (Geist Bold), body Manrope 10/14 (letters 10/15), caption 8, nothing under 6.5 pt; business card name 10 pt Geist Bold caps, details 7 pt.

**Email:** headings Geist where web fonts load, fallback Arial; body 16 px Manrope/Arial; signatures use system fonts only (`brand/artifacts/email.md`).

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new typeface, weight or size; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Load fonts from `brand/templates/html/fonts.css` (HTML) or the installed static files (Office); never fall back silently. If Geist or Manrope is unavailable, stop and say so.
7. Use the `type.*` / `slide.*` tokens; do not pick sizes by eye.

## 16. Related documentation

- `brand/foundation/design-tokens.md` section 4 (all type tokens)
- `brand/foundation/brand-design-system.md` section 4
- `brand/elements/typography/` (all typography documents)
- `brand/tokens/typography.json`; font files `brand/typography/files/`
- `brand/elements/applications/` (per-medium documents)
