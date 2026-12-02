---
title: "Brand positioning"
type: brand-element
element_id: FND-02
category: foundation
status: "partial (positioning lives in the GTM repo)"
vig_source: 'VIG cover line, p.1'
last_updated: 2026-12-02
owner: Jay
tags: [brand, positioning]
open_questions: [N-29]
---

# Brand positioning

> **Element ID:** `FND-02` · **Status:** partial (positioning lives in the GTM repo) · **VIG source:** VIG cover line, p.1 · **Open questions:** N-29 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Positioning says who we are for, what we do for them and why we are different. The VIG does not contain a positioning statement. It contains the inputs: the purpose, the tagline and the cover line. The approved positioning line lives in the GTM repo (`positioning/one-liner.md`), which this repo never retypes.

## 2. Purpose

- Stop brand files from inventing positioning.
- Show designers which VIG ideas the visual identity is built to express.

## 3. Design specifications

**What the VIG provides `[VIG]`:**

| Input | Text |
|-------|------|
| Cover line | "An identity for people shaping what comes next: confident, curious, and always in motion." |
| Tagline | "Tech that feels human." |
| Purpose (core idea) | "We exist at the intersection of humanity and technology, where code meets character and innovation serves real lives." |

**Audience `[Repo]`** (from the previous foundation, unchanged): enterprise technology leaders (CTOs, VPs of Engineering, Chief AI Officers), founders of scale-ups, procurement and legal reviewers.

**Positioning line:** `{one-liner}` placeholder; always pulled from `positioning/one-liner.md` (GTM repo). Status there: drafted, awaiting approval.

**Not provided (N-29):** competitive frame, proof pillars, category name. Owned by the positioning workstream, not by brand.

## 5. Usage rules

1. Never type a positioning line into a brand file or template; use the `{one-liner}` placeholder.
2. Visual decisions must support the VIG ideas: human (fingerprint, human-scale imagery), confident (two-tone display type, strong greens), curious (bold, open layouts), in motion (flowing pattern lines).

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new positioning statement; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. If a task needs a positioning line and you do not have `positioning/one-liner.md`, leave `{one-liner}` in place and flag it.

## 16. Related documentation

- `brand/foundation/brand-design-system.md` section 1 (brand model transcription)
- `brand/elements/foundation/` (the other brand foundation documents)
- GTM repo: `positioning/` (one-liner, personas, messaging), `proof/` (claims)
