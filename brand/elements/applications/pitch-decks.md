---
title: "Pitch decks"
type: brand-element
element_id: APP-07
category: applications
status: "[Repo]"
vig_source: 'not in VIG'
last_updated: 2026-12-02
owner: Jay
tags: [application, pitch-decks]
open_questions: [N-30]
---

# Pitch decks

> **Element ID:** `APP-07` · **Status:** [Repo] · **VIG source:** not in VIG · **Open questions:** N-30 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Sales and partner pitch decks (A-D01 first meeting, A-D04 partner pitch). Presentation rules apply, with a fixed narrative skeleton.

## 3. Design specifications

| # | Slide | Template |
|---|-------|----------|
| 1 | Cover | S-01 |
| 2 | Their problem | S-05 statement |
| 3 | What we heard / stakes | S-04 |
| 4 | How we build | S-09 process or S-07 three pillars |
| 5 | Proof | S-08 case study, S-06 stats |
| 6 | Plan (first weeks) | S-09 |
| 7 | Team | S-04 with documentary photos |
| 8 | Next step | S-12 |

## 5. Usage rules

1. Intensity 3 default (A-D01); 2 for decision stage.
2. Every claim from `proof/`; no price unless the spec allows (A-D03).

## 9. Do's

- One strong idea per slide.

## 10. Don'ts

- Tech logo walls; service catalogues.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new layout system, colour or brand element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Start from the named template or layout in section 3; fill content from `brand/data/` and the GTM repo, never invent facts.
7. Run `ai/design-review-checklist.md` for this application before presenting.

## 16. Related documentation

- `brand/artifacts/decks.md` (A-D01, A-D04)
- `brand/foundation/design-rules.md` (MUST / NEVER, checklist)
- `brand/adaptation.md` (intensity)
