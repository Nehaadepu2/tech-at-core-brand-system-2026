---
title: "Brand personality"
type: brand-element
element_id: FND-03
category: foundation
status: "partial (derived from VIG language)"
vig_source: 'VIG cover, pp.1-2, 16'
last_updated: 2026-12-02
owner: Jay
tags: [brand, personality]
open_questions: [N-29]
---

# Brand personality

> **Element ID:** `FND-03` · **Status:** partial (derived from VIG language) · **VIG source:** VIG cover, pp.1-2, 16 · **Open questions:** N-29 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Personality is how the brand would behave if it were a person. The VIG lists no personality traits explicitly, but its own words describe one consistently. This document collects those words so design and writing express the same character.

## 3. Design specifications

**Traits drawn from VIG wording `[Measured]`** (each trait cites the VIG words it comes from):

| Trait | VIG evidence | Looks like | Never |
|-------|--------------|-----------|-------|
| **Confident** | "confident, curious, and always in motion" (cover) | Big two-tone display type, decisive colour fields, clear hierarchy | Loud, boastful, cluttered |
| **Curious** | "Curious & Bold: We question assumptions. We explore fearlessly." | Open layouts, honest diagrams, questions in headlines | Gimmicky, trend-chasing |
| **Human** | "Tech that feels human", "Humanity First", fingerprint pattern | Fingerprint lines, a single human figure in imagery, plain words | Cold, robotic, stock-smiley |
| **Calm and considered** | "Our photography feels calm, considered and human." | White space, deep tones, quiet architecture | Hyped, noisy, saturated |
| **Precise** | "Details are respect. Precision is care." | Exact alignment, consistent spacing, correct type sizes | Sloppy, approximate |
| **In motion** | "always in motion", Core Flow | Flowing lines, forward-looking language | Static, dated |

Formal sign-off of these traits is pending (N-29).

## 5. Usage rules

1. Every piece should show at least confident + human; precise is non-negotiable.
2. Balance: confident but calm; curious but precise.

## 9. Do's

- Let one strong idea carry a page.
- Use the fingerprint and human-scale imagery for warmth.

## 10. Don'ts

- Do not use mascots, cartoon characters or googly eyes (deprecated 2026-11 devices) to signal friendliness.
- Do not use hype words ("revolutionary", "magic") to signal confidence.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new personality trait or mascot; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. When choosing between two layouts, pick the calmer, more precise one.

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 1 (brand model transcription)
- `brand/elements/foundation/` (the other brand foundation documents)
- GTM repo: `positioning/` (one-liner, personas, messaging), `proof/` (claims)
- `brand/elements/foundation/voice-and-tone.md`
