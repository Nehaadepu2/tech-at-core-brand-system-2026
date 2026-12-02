---
title: "UI screens"
type: brand-element
element_id: APP-03
category: applications
status: "[Repo] from VIG elements"
vig_source: 'VIG mentions product interfaces (Geist, icons)'
last_updated: 2026-12-02
owner: Jay
tags: [application, ui-screens]
open_questions: [N-11, N-15, N-30]
---

# UI screens

> **Element ID:** `APP-03` · **Status:** [Repo] from VIG elements · **VIG source:** VIG mentions product interfaces (Geist, icons) · **Open questions:** N-11, N-15, N-30 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Product and app interfaces built by t.a.c under its own brand (not niha, which has its own foundation, decision D-01). The VIG says Geist serves "product interfaces" and icons "support navigation" across "digital experiences".

## 3. Design specifications

| Element | Spec |
|---------|------|
| Type | Geist for UI labels, headings, numbers; Manrope for body and help text; VIG sizes (H5 20, body 16, small 14) |
| Colour | Surfaces white / Soft Mint; text Charcoal; secondary text Graphite Grey; primary action Pine Green (small text) or Forest Green (large); selection and success Forest Green with icon + text |
| Icons | Outline, 16/20/24 px, stroke size/16 |
| Radius | Inputs and buttons 8 px `[Repo]`; cards 16 px; pills 999 px |
| States | Hover: darken by switching to Pine Green; focus 3 px ring; disabled: Graphite Grey text + label, never colour alone |
| Errors and warnings | The palette has no red: errors use Charcoal text, an icon and a message; `[Repo]` pending a functional colour decision |

## 5. Usage rules

1. Functional colours (error, warning) are not defined by the VIG; do not invent reds or ambers. Use icon + text, and log the need (N-30).
2. Patterns only on empty states, onboarding and login screens (Ambient), never behind data.
3. Minimum text 14 px; touch targets 44 px.

## 6. Placement and composition

8 px spacing grid; 12/8/4 column layouts.

## 7. Colour and background rules

Accessible pairs only; Mint Green for focus rings on dark.

## 9. Do's

- Empty states with Core Flow Ambient and a Mark Full element.

## 10. Don'ts

- Red error banners; Mint Green text; decorative patterns behind tables.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new layout system, colour or brand element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Start from the named template or layout in section 3; fill content from `brand/data/` and the GTM repo, never invent facts.
7. Run `ai/design-review-checklist.md` for this application before presenting.

## 15. Asset references

- Icons: Lucide (interim), `brand/icons/vig-reference/`
- Tokens: `brand/tokens/*.json`

## 16. Related documentation

- `brand/elements/iconography/iconography.md`
- `brand/elements/layout/responsive-behaviour.md`
- `brand/foundation/design-rules.md` (MUST / NEVER, checklist)
- `brand/adaptation.md` (intensity)
