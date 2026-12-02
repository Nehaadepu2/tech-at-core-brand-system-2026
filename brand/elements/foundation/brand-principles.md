---
title: "Brand principles (core values)"
type: brand-element
element_id: FND-04
category: foundation
status: "approved (VIG text)"
vig_source: 'VIG p.2 "Core values"'
last_updated: 2026-12-02
owner: Jay
tags: [brand, values, principles]
open_questions: []
---

# Brand principles (core values)

> **Element ID:** `FND-04` · **Status:** approved (VIG text) · **VIG source:** VIG p.2 "Core values"

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The four core values are the brand's principles. The VIG presents them around a fingerprint mark labelled "At Our Core" on a dark page (`reference/vig-04-core-values.png`).

## 3. Design specifications

| # | Value `[VIG]` | Statement `[VIG]` | Design behaviour `[Repo]` |
|---|-------|-----------|-----------------|
| 01 | **Humanity First** | People are never secondary to product. Every solution must improve lives, not complicate them. | Buyer's words, real people, accessible contrast and sizes |
| 02 | **Craftsmanship Matters** | Details are respect. Precision is care. Quality is not an upgrade, it is the baseline. | Tokens exactly, pixel precision (`design-rules.md` section 7) |
| 03 | **Curious & Bold** | We question assumptions. We explore fearlessly. We innovate with intention. | One strong idea per surface, confident display type |
| 04 | **Simple Brilliance** | Complex problems deserve elegant solutions. If it's not clear, it's not finished. | Cut until clear; diagrams over bullets; word budgets |

Spelling: the VIG writes "Simple brilliance" on the page and "Simple brilliance" in the text layer with "If it s not clear, it s not finished" (missing apostrophes in the PDF text). Use **Simple Brilliance** (title case, consistent with the other three) and restore the apostrophes.

## 4. Approved variations

- **Values page (VIG layout):** dark background, eyebrow "CORE VALUES", H1 "Core values", four values in the corners (number in Mint Green, name in white Geist Bold 44 px, statement in Manrope 20 px), Mark Full / fingerprint at the centre with "At Our Core".
- **Values list (documents):** numbered list, value name in Geist Bold, statement in Manrope.

## 5. Usage rules

1. Always list all four, in VIG order (01-04).
2. Values are not colour-coded in the 2026-12 identity (the 2026-11 pairing with secondary colours is deprecated).
3. On the dark values page use Soft Mint for statements, not grey: the VIG's grey-on-near-black statement text is 2.75:1 and fails contrast.

## 7. Colour and background rules

Dark version: Charcoal or Pine Green background (not the VIG's off-palette `#080809`), numbers Mint Green, names white, statements Soft Mint. Light version: white background, numbers Forest Green, names Charcoal, statements Charcoal.

## 13. Application-specific rules

| Application | Rule |
|-------------|------|
| Careers / culture | Values page layout (template S-14) |
| Proposals | One line: "How we work" with the four values as a list |
| Office signage, onboarding | Values with the Mark Full graphic element |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new value or value statement; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Use template S-14 for a values slide.

## 15. Asset references

- Reference: `brand/foundation/reference/vig-04-core-values.png`
- Centre graphic: `brand/graphic-elements/interim/ge-mark-full.svg`

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 1 (brand model transcription)
- `brand/elements/foundation/` (the other brand foundation documents)
- GTM repo: `positioning/` (one-liner, personas, messaging), `proof/` (claims)
- `brand/foundation/layout-patterns.md` (S-14)
