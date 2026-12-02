---
title: "Business cards"
type: brand-element
element_id: APP-11
category: applications
status: "approved design; specs [Repo]"
vig_source: 'VIG p.17 "Business cards"'
last_updated: 2026-12-02
owner: Jay
tags: [application, business-cards]
open_questions: [N-02, N-22, N-32]
---

# Business cards

> **Element ID:** `APP-11` · **Status:** approved design; specs [Repo] · **VIG source:** VIG p.17 "Business cards" · **Open questions:** N-02, N-22, N-32 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The VIG: "Designed with clarity and consistency in mind, the t.a.c business card combines clean layouts, modern typography, and signature brand colors to present a polished identity. Every detail reinforces trust, professionalism, and brand recognition." 

## 3. Design specifications

**What the VIG shows `[Measured]`** (`reference/vig-26-app-business-cards.jpg`):

| Side | Design |
|------|--------|
| Front | Pine Green; white horizontal logotype with tagline; Core Arches / fingerprint lines in a lighter green at the lower right, bleeding |
| Back | White; name in Geist Bold capitals on two lines (e.g. "JAY / SAGAR"); role (e.g. "CEO"); labelled lines "Website:", "Email:", "Phone no:"; company address block (legal entity, area, city, postcode, state, country); full-colour logomark; Forest Green and Mint Green strip along the bottom edge |

**Production `[Repo]`** (N-22): 85 x 55 mm (EU/IN) or 3.5 x 2 in (US); 3 mm bleed; 5 mm safe; layout per `layout-patterns.md` 3.1.

## 5. Usage rules

1. Contact data from `brand/data/`; VIG sample data (e.g. `+91 98300 00000`) is placeholder, never print it.
2. Phone numbers in international format.
3. Logo minimums: logomark 10 mm, horizontal 30 mm (N-02).

## 6. Placement and composition

Back: name top-left, contact lines below, address block right-aligned, logomark top-right, strip on the bottom edge.

## 7. Colour and background rules

Front Pine Green with white logo and Soft Mint lines at 30%; back white with Charcoal text and Forest Green / Mint Green strip.

## 8. Sizing and proportions

Name 10 pt Geist Bold caps; details 7 pt Manrope; nothing below 6.5 pt.

## 9. Do's

- Soft-touch matte stock; spot UV on the pattern lines (`[Repo]`, N-22).

## 10. Don'ts

- Pattern behind contact text; full-colour logo on the Pine Green front.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new layout system, colour or brand element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Start from the named template or layout in section 3; fill content from `brand/data/` and the GTM repo, never invent facts.
7. Run `ai/design-review-checklist.md` for this application before presenting.

## 15. Asset references

- Reference: `brand/foundation/reference/vig-26-app-business-cards.jpg`, `brand/applications/vig-reference/vig-app-business-cards.jpg`
- Logos: `brand/logos/interim/tac-logo-horizontal-tagline-white.svg`, `tac-logomark-color.svg`

## 16. Related documentation

- `brand/artifacts/print.md` (A-R03)
- `brand/boilerplates.md`
- `brand/foundation/design-rules.md` (MUST / NEVER, checklist)
- `brand/adaptation.md` (intensity)
