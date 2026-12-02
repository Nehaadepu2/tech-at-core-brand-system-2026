---
title: "Email signatures"
type: brand-element
element_id: APP-10
category: applications
status: "[Repo]"
vig_source: 'not in VIG'
last_updated: 2026-12-02
owner: Jay
tags: [application, email-signatures]
open_questions: [N-30]
---

# Email signatures

> **Element ID:** `APP-10` · **Status:** [Repo] · **VIG source:** not in VIG · **Open questions:** N-30 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Personal email signatures (A-E01). Constrained by email clients: system fonts, small images, intensity 1.

## 3. Design specifications

```
{First Last}                   Arial bold 14 px, Charcoal #252525
{Role} · tech.at.core          Arial 13 px, Graphite Grey #686868
{phone} · {booking link text}  Arial 13 px, Pine Green #064B32 link, underlined
[horizontal logotype PNG]      160 px wide display (320 px asset), full colour
```

## 5. Usage rules

1. Data from `brand/data/people.json`; never typed.
2. No patterns, banners, quotes or social icons beyond LinkedIn.
3. Max 600 px wide; logo is the only image.

## 7. Colour and background rules

Full-colour logo on white email background.

## 8. Sizing and proportions

Logo 160 px wide (above the 120 px minimum).

## 10. Don'ts

- Images of text; animated GIFs; Mint Green text.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new layout system, colour or brand element; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Start from the named template or layout in section 3; fill content from `brand/data/` and the GTM repo, never invent facts.
7. Run `ai/design-review-checklist.md` for this application before presenting.

## 15. Asset references

- `brand/logos/interim/png/tac-logo-horizontal-color-1200w.png` (resize to 320 px)

## 16. Related documentation

- `brand/artifacts/email.md` (A-E01)
- `brand/foundation/design-rules.md` (MUST / NEVER, checklist)
- `brand/adaptation.md` (intensity)
