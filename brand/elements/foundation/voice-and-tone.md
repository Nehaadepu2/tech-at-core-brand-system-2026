---
title: "Voice and tone"
type: brand-element
element_id: FND-05
category: foundation
status: "partial (VIG gives examples, not rules)"
vig_source: 'VIG copy throughout; applications pp.17-19'
last_updated: 2026-12-02
owner: Jay
tags: [brand, voice, tone, writing]
open_questions: [N-29]
---

# Voice and tone

> **Element ID:** `FND-05` · **Status:** partial (VIG gives examples, not rules) · **VIG source:** VIG copy throughout; applications pp.17-19 · **Open questions:** N-29 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

How t.a.c sounds in writing. The VIG has no voice-and-tone section, but its own copy and application examples show a consistent voice. This document turns that evidence, plus the repo's existing writing rules, into usable guidance. It replaces the planned `brand/voice-and-tone.md`.

## 3. Design specifications

**Voice (constant) `[Repo]`, evidenced by VIG copy:**

| Quality | Meaning | Example from the VIG |
|---------|---------|----------------------|
| Human | Plain, warm, people first | "Tech that feels human." |
| Confident | Short declarative sentences | "Details are respect. Precision is care." |
| Clear | No jargon; complex made simple | "If it's not clear, it's not finished." |
| Purposeful | Every sentence earns its place | "Innovation is driven by purpose." |

**Tone (varies by context):**

| Context | Tone | Example |
|---------|------|---------|
| Brand / campaign | Confident, short, rhythmic | "Designing technology that feels human." (VIG social post) |
| Hiring and culture | Direct, inviting | "We are hiring." (VIG social post) |
| Proposals, letters | Warm, professional, specific | VIG letterhead sample letter |
| Legal, security, procurement | Neutral, exact | (intensity 1) |

**Mechanics `[Repo]`:**

- Sentence case for headlines in running text; display caps only at display sizes.
- British spelling for India, UK and EU audiences (the VIG purpose uses "organisations"); US spelling for US audiences (GTM repo `conventions.md`). The VIG mixes both ("color", "organizations" in the letter): follow the audience's geo.
- Numbers as numerals; dates as "10 July 2026" on cross-border material.
- Name: `tech.at.core` formally, `t.a.c` in running text; never "Tech At Core" or "TAC" in copy (`TechAtCore Pvt. Ltd.` only as the legal entity, N-32).
- Plain words: "measured quality", not "evals"; no unexplained acronyms; never "not slides".

## 5. Usage rules

1. Headlines state the point.
2. One idea per sentence; average sentence under 20 words.
3. Write to "you"; speak as "we".
4. Claims only from `proof/`.

## 9. Do's

- "We build software your team can run." (plain, specific)
- "A live session on building products people love to use." (VIG event post subline)

## 10. Don'ts

- "Leveraging cutting-edge AI synergies to revolutionise digital transformation."
- Exclamation marks, emoji in formal material, hype words, unexplained acronyms.

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new tagline or slogan; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Draft copy to the voice table above; flag any claim that lacks a `proof/` source.
7. Never write instructions for our team onto buyer-facing artwork.

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 1 (brand model transcription)
- `brand/elements/foundation/` (the other brand foundation documents)
- GTM repo: `positioning/` (one-liner, personas, messaging), `proof/` (claims)
- `brand/foundation/design-rules.md` (plain words rule)
