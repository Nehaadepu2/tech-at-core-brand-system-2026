---
title: "Typography system"
type: brand-element
element_id: TYP-00
category: typography
status: "approved typefaces and hierarchy; supporting roles [Repo]"
vig_source: 'VIG pp.8-10'
last_updated: 2026-12-02
owner: Jay
tags: [typography, system, pairing]
open_questions: [N-10, N-11, N-12, N-13]
---

# Typography system

> **Element ID:** `TYP-00` · **Status:** approved typefaces and hierarchy; supporting roles [Repo] · **VIG source:** VIG pp.8-10 · **Open questions:** N-10, N-11, N-12, N-13 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Two typefaces: **Geist** (primary) and **Manrope** (secondary). The VIG: "Typography defines the brand's visual voice through a consistent selection of typefaces, sizes, and styles. It enhances readability, reinforces the brand's personality, and ensures a clear, cohesive experience across all digital and print communications." 

## 3. Design specifications

| Typeface | Role `[VIG]` | Used for | Weights in use |
|----------|------|----------|----------------|
| Geist | Primary | Display, headings, labels, numbers, UI | 600 (labels `[Repo]`), 700 Bold, 800 ExtraBold; 200-500 at large sizes |
| Manrope | Secondary | Body, long content, captions, buttons | 400 Regular; 500 Medium for buttons `[Measured]` |
| Geist Mono | `[Repo]` | Code, IDs, terminal | 400, 500 |

**Pairing `[VIG]`:** Manrope "complements our primary typeface, Geist, by bringing clarity and warmth to longer content while maintaining a consistent and professional visual language." Headings Geist, body Manrope, always.

**Alignment `[Measured]`:** left-aligned everywhere in the VIG except the closing page (centred tagline) and centred labels on merchandise. Body text is never centred or justified.

## 5. Usage rules

1. Geist for anything 20 px+ that is a heading or a label; Manrope for anything that is read as running text.
2. Maximum two weights of each family per surface (e.g. Geist Bold + ExtraBold, Manrope Regular + Medium).
3. Sentence case for headings by default; uppercase only for display (slide covers, dividers), eyebrows and the logo tagline.
4. No faux bold/italic; use real weights. No italics are shown in the VIG; use them only for titles of works and quotes `[Repo]`.
5. Line length: 45-80 characters for body text.
6. Fallback stacks only when the font cannot load (`Inter`, `Helvetica Neue`, `Arial`); editable Word files for legal may use Arial (intensity 1).

## 10. Don'ts

- Other typefaces (including the deprecated Nunito, Poppins, Montserrat, Clash Display).
- Geist Black 900 (the 2026-11 display weight; not in the 2026-12 hierarchy).
- Light weights for small text; letter-spaced lowercase; outlined or shadowed type.

## 13. Application-specific rules

Per medium: `typography-by-medium.md`.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new typeface, weight or size; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Load fonts from `brand/templates/html/fonts.css` (HTML) or the installed static files (Office); never fall back silently. If Geist or Manrope is unavailable, stop and say so.
7. Use the `type.*` / `slide.*` tokens; do not pick sizes by eye.

## 15. Asset references

- `brand/typography/files/static/` (Geist ExtraLight-Black, Manrope ExtraLight-ExtraBold, Geist Mono)
- `brand/typography/files/variable/`
- `brand/templates/html/fonts.css`
- References: `brand/foundation/reference/vig-13-type-geist.png`, `vig-14-type-manrope.png`, `vig-15-type-hierarchy.png`

## 16. Related documentation

- `brand/foundation/design-tokens.md` section 4 (all type tokens)
- `brand/foundation/brand-design-system.md` section 4
- `brand/elements/typography/` (all typography documents)
- `brand/tokens/typography.json`; font files `brand/typography/files/`
