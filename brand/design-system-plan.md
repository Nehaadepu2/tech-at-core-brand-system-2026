---
title: Design system plan (brand, artifacts, adaptation, templates, rollout)
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, design-system, plan, roadmap, governance, rollout]
---

# Design System Plan

The plan for turning t.a.c's brand into a system every team can use to produce consistent, on-brand, target-specific work: sales decks, proposals, one-pagers, LinkedIn posts, print, landing pages, video and more.

> **2026-12-02: identity update.** The 2026-12 VIG (`brand/tac-vig-2026-12.pdf`) supersedes the 2026-11 VIG this plan was written against (decision D-M12). The plan's structure, principles, phases, decisions and ownership still apply. Visual values quoted in sections 5, 19 and the session log (section 20) before this date describe the **superseded** identity and are history, not rules; the foundation files win. New work: Phase 8 (section 11). Open specification questions: `NEEDS_CONFIRMATION.md`.

This file is the **single place to see what we are building, why, in what order, and what is done.** If you are starting a new session, a new hire, or picking this up after a break, read sections 1, 2 and 15, then take the next task from the status board.

---

## Contents

1. How to use this file
2. Why we are doing this
3. Goals, non-goals and success measures
4. Principles (the rules of the system itself)
5. Where we are today (2026-11-15)
6. Target architecture
7. Ownership map: who owns which truth
8. The design brief: how every artifact is specified
9. The adaptation model (agreed)
10. Artifact catalogue
11. Work plan: phases and tasks
12. Dependencies and critical path
13. External dependencies and asks
14. Decisions: made and open
15. Status board
16. How teams use the system
17. How an artifact gets made (workflow and review gates)
18. Governance: change, exceptions, audits
19. Risks and mitigations
20. Session log

---

## 1. How to use this file

### For people (sales, marketing, content, brand, leadership)

- **To make something today:** go to `brand/foundation/README.md` (quick reference) and `brand/foundation/design-rules.md` (rules and checklist). This plan is about building the system, not about using it.
- **To understand what is coming and when:** sections 10, 11 and 15.
- **To know what your team must do:** section 16.
- **To ask for a change or an exception:** section 18.

### For an AI session picking this up (resume protocol)

1. Read `CLAUDE.md`, then this file, sections 1-9 once, then section 15.
2. Pick the **first task in section 15 whose status is `todo` and whose dependencies are all `done`.** Follow phase order unless the user names a task.
3. Before writing, re-read the task's acceptance criteria in section 11 and the principles in section 4.
4. While working: never invent facts (names, numbers, contact details, client permissions). Use `{placeholder}` and list it in the task's notes.
5. After finishing a task:
   - set its status in section 15 (`done`, or `blocked` with the reason),
   - add a line to section 20 (session log),
   - if `brand/foundation/` changed, add a line to its change log (`brand/foundation/README.md` section 7),
   - if files were added, update `map.md`, the folder `README.md` and `INDEX.md`.
6. If a task needs a decision listed as open in section 14, stop and ask the user. Do not decide it yourself.

### Status values

| Status | Meaning |
|--------|---------|
| `todo` | Not started |
| `doing` | In progress (name who/which session) |
| `done` | Acceptance criteria met |
| `blocked` | Waiting on a decision (D-xx) or an external dependency (E-xx) |
| `dropped` | Decided not to do; reason in session log |

---

## 2. Why we are doing this

### The problem

1. **Inconsistency is a credibility leak.** We sell "AI shipped into production, not slides" to CTOs and engineering leaders at enterprises like Bosch, Zeiss and BMG. Sloppy, inconsistent collateral tells them we ship sloppy, inconsistent software. Craftsmanship is one of our four brand values; our materials must prove it.
2. **The brand changed, and old material is still around.** The 2026 VIG (first the 2026-11 edition, Pine Teal + Fresh Mint; since 2026-12-02 the December edition, Forest Green + Pine Green; both Geist + Manrope) replaced a blue identity (royal blue, Nunito/Poppins, outlined blue `t`). The old brochure and deck are archived in this repo, but copies almost certainly live in Drive, Canva, laptops, email signatures and social profiles.
3. **Everyone designs from scratch.** Without specs and templates, every deck, post and one-pager is a fresh design decision. That is slow and it drifts.
4. **Claims drift too.** When numbers and stories are retyped into each artifact, they stop matching `proof/`. Non-negotiable #1 in `context.md` (every claim has proof) cannot be enforced by goodwill alone.
5. **AI generation will multiply whatever we have.** Recipes in `recipes/` will produce decks, posts and documents at volume. Without machine-readable specs, tokens and templates, AI improvises the design each time, and inconsistency scales.
6. **One size does not fit every buyer.** A CTO first meeting, a procurement security pack and a LinkedIn awareness post need different design treatment. Today that difference is taste, not rule.

### What the system gives each team

| Team | What they get |
|------|--------------|
| Sales | Decks, one-pagers and proposals that are fast to assemble, tailored to the account and safe (every claim sourced) |
| Marketing | Campaign and event assets that look like one company across every channel |
| Content | LinkedIn, newsletter, essays and reports with clear formats, so effort goes into ideas, not layout |
| Brand / design | One place to change a rule and have it apply everywhere; fewer one-off requests |
| Leadership | Protection: no off-brand, unsourced or legacy material reaching buyers, press or partners |
| AI agents | Exact specs, tokens and templates to generate on-brand work without guessing |

---

## 3. Goals, non-goals and success measures

### Goals

1. **One source of truth** for every design decision, and a clear owner for every piece of content.
2. **Every artifact type we produce has a spec and a template** before it is produced at volume.
3. **Target-specific design by rule:** persona, vertical, stage, region and channel map to design choices in a documented, repeatable way.
4. **Protection:** a review process that stops off-brand, unsourced, legacy or unapproved material from going out.
5. **AI-native:** specs and templates are machine-readable so recipes produce consistent output.
6. **Exceptional quality:** the system raises the floor (consistency) without lowering the ceiling (great, specific work).

### Non-goals

- Not a niha product UI design system. niha has its own (`ux/foundation/` in the niha platform repo). This system covers t.a.c go-to-market work, and niha only where it appears in t.a.c materials.
- Not a rebrand. The 2026 VIG is fixed input. We extend it; we do not redesign it.
- Not a copywriting system. Claims live in `positioning/` and `proof/`. Voice lives in `brand/elements/foundation/voice-and-tone.md` (first version 2026-12-02; full style guide still planned, task T4.4). This system decides how words are presented, not what they say.
- Not pre-creating every file. `map.md` rule: do not pre-create empty drawers. We build in priority order.

### Success measures (targets)

| Measure | Target | How we check |
|---------|--------|-------------|
| Spec coverage | Every P0 artifact has a spec by end of Phase 2; every P1 by end of Phase 4 | `brand/artifacts/README.md` catalogue |
| Template coverage | Every P0 artifact has a production template by end of Phase 3 | `brand/templates/README.md` |
| First-time pass rate | 90% of audited artifacts pass the checklist first time | Monthly audit (section 18) |
| Unsourced claims | Zero in audited artifacts | Monthly audit |
| Legacy identity in circulation | Zero after the legacy sweep (T6.5) | Sweep inventory |
| Speed | First-meeting deck for a named account composed from atoms in under 60 minutes | Time the first three |

---

## 4. Principles (the rules of the system itself)

These govern how we build the system. Every task must respect them.

1. **One source of truth, one owner.** Every fact, rule and value lives in exactly one file (section 7). Everything else links to it. If you are about to type a value that exists elsewhere, link instead.
2. **Composition vs presentation.** Artifact files in `slide-db/`, `pitches/`, `content/`, `playbooks/` own **what goes in and why** (content, order, audience, use). `brand/` owns **how it looks and is produced** (layout, type, colour, format, paper, export). Neither repeats the other.
3. **Truth before artifact.** Claims, numbers, logos and quotes come from `positioning/` and `proof/`. Design never introduces a claim.
4. **Spec before template, template before volume.** Write the spec (what good looks like), then build the template (how to make it), then produce at volume. No artifact type is produced more than twice without a spec.
5. **Tokens, not values.** Artifacts and templates reference named tokens (`forest-green`, `slide.h1`), never raw values. Change a token once, it changes everywhere.
6. **Provenance is visible.** Every rule is tagged `[VIG]` (from the guidelines), `[Measured]` (measured from the guidelines' own pages) or `[Repo]` (our decision). Only `[Repo]` rules can be changed without a new VIG.
7. **Adapt by rule, not taste.** Target-specific design comes from the adaptation model (section 9), so two people designing for the same brief land in the same place.
8. **Machine-readable by default.** Specs use consistent headings and tables; tokens exist as CSS/JSON; templates exist in a form AI can fill. If an agent cannot follow it, the spec is not finished.
9. **Protect by default.** When unsure: lower intensity, fewer claims, more whitespace, ask for review.
10. **Never delete, archive.** Superseded rules and assets move to `_archive/` with a note, per `conventions.md`.
11. **No fabrication.** Unknown facts are `{placeholders}` and logged as asks (section 13). This includes contact details, client permissions, CMYK values and metrics.
12. **Repo writing style:** kebab-case file names, frontmatter on every content file, no em dash characters (use a hyphen, comma or rephrase).

---

## 5. Where we are today (2026-12-02)

### 2026-12-02 identity update

- New VIG transcribed: `brand/foundation/` rewritten; `brand/elements/` added (one rule document per element, 85 documents); tokens regenerated (`brand/tokens/*.json` + `tokens.css`).
- Logos, patterns, graphic elements and icon examples extracted as vectors from the new VIG (interim, not masters).
- 2026-11 assets, foundation copies, print generator and pilot outputs archived in `brand/_archive/2026-11-previous-identity/`.
- AI instructions added at the repo root (`AGENTS.md`, `AI_BRAND_INSTRUCTIONS.md`, `.github/copilot-instructions.md`, `ai/`).
- Open: 34 specification questions (`NEEDS_CONFIRMATION.md`); print kit generator to rebuild (T8.2).

### Status on 2026-11-15 (superseded identity)

### Done

| Item | Where |
|------|-------|
| 2026 VIG read once and fully transcribed (brand model, logo, colour, type, icons, patterns, illustration) | `brand/foundation/brand-design-system.md` |
| Tokens: colour (VIG + measured neutrals + tints), approximate CMYK, computed contrast table, type scales for slide/print/screen, spacing, shape, opacity, data viz order, CSS and JSON blocks | `brand/foundation/design-tokens.md` |
| Format registry, slide frame, 12 slide templates (S-01 to S-12), booklet, one-pager, business card, document, social and email layouts | `brand/foundation/layout-patterns.md` |
| 17 components (C-01 to C-17) | `brand/foundation/component-specifications.md` |
| Print export matrix, print colour, tools, preflight | `brand/foundation/print-and-production.md` |
| MUST / NEVER rules, review checklist, legacy migration notes | `brand/foundation/design-rules.md` |
| Entry point, quick reference, gaps, conflicts, niha drift note | `brand/foundation/README.md` |
| 13 reference frames from the VIG | `brand/foundation/reference/` |
| Legacy brochure and deck archived (by Jay, parallel work) | `_archive/legacy-collateral/` |
| Root files de-numbered (`context.md`, `ideas-and-actions.md`); `CLAUDE.md` created | root |
| Stale "deep teal + warm amber" references corrected | `context.md`, `map.md`, playbook, booklet |

### Known gaps (from the 2026-11-15 audit)

- **Layer 3, artifact specs:** about 5 of 35 artifact types are well specified (section 10).
- **Layer 4, adaptation:** no rules connecting persona / vertical / stage / region / channel to design.
- **Layer 5, production:** no logo masters, pattern masters, slide masters, Canva kit, Docs templates or HTML templates.
- **Visual language gaps:** diagrams and architecture drawings, product screenshots, photography (stub only), AI imagery policy, co-branding, niha brand architecture, localisation, accessibility.
- **Verbal identity:** `voice-and-tone.md`, `style-guide.md`, `boilerplates.md` planned in `map.md`, not written.

### Single-source-of-truth breaks to fix (Phase 0)

| # | Break | Files |
|---|-------|-------|
| S1 | Physical print specs (format, stock, CMYK, bleed) written in artifact files and in the foundation | `slide-db/decks/mini-booklet.md`, `pitches/templates/one-pager-template.md`, `playbooks/event-attendance.md` vs `brand/foundation/layout-patterns.md`, `print-and-production.md` |
| S2 | Business card front copy and word budgets duplicated | Same files |
| S3 | Positioning line "AI shipped into production, not slides" hardcoded in brand files instead of referencing `positioning/one-liner.md` | `brand/foundation/README.md`, `layout-patterns.md` (business card) |
| S4 | Contact details (name, email, phone, booking link, photo) have no source; every artifact will retype them | none yet |
| S5 | Recipes do not reference any design spec or template | `recipes/README.md` |
| S6 | `slide-db/README.md` format line does not point to brand templates | `slide-db/README.md` |
| S7 | Format registry lives in `layout-patterns.md`; when `brand/artifacts/` exists it would duplicate | `brand/foundation/layout-patterns.md` section 1 |

---

## 6. Target architecture

### 6.1 The five layers

| Layer | Question it answers | Lives in |
|-------|--------------------|----------|
| 1. Identity | What is the brand? | `brand/BRAND GUIDELINES UPDATED.pdf` (source), `brand/foundation/brand-design-system.md` |
| 2. System | What are the exact values, parts and grids? | `brand/foundation/` (tokens, components, layouts, visual language) |
| 3. Artifacts | What does a specific deliverable look like? | `brand/artifacts/` (one spec per artifact family) |
| 4. Adaptation | How does design change for this audience, sector, stage, region and channel? | `brand/adaptation.md` |
| 5. Production | What do I build it from? | `brand/templates/`, `brand/logos/`, `brand/typography/files/`, `brand/patterns/` |
| + Verbal | How does it sound? | `brand/elements/foundation/voice-and-tone.md` (style guide planned, T4.4), `brand/boilerplates.md` |

### 6.2 Target `brand/` tree

Files marked `(exists)` are done. Everything else is created by the task named in brackets.

```
brand/
├── README.md (exists) ............. entry, ownership map [T0.1]
├── design-system-plan.md (exists) . this file
├── BRAND GUIDELINES UPDATED.pdf ... the VIG, source only
│
├── foundation/  (exists) .......... Layer 2, the system
│   ├── README.md, INDEX.md
│   ├── design-rules.md ............ + accessibility section [T1.5]
│   ├── brand-design-system.md
│   ├── design-tokens.md
│   ├── layout-patterns.md ......... registry moves to artifacts/ [T0.8]
│   ├── component-specifications.md
│   ├── print-and-production.md
│   ├── diagrams.md ................ [T1.2]
│   ├── imagery.md ................. photo, screenshots, illustration, AI imagery [T1.3]
│   ├── data-visualisation.md ...... [T5.8]
│   ├── brand-architecture.md ...... t.a.c and niha [T4.1]
│   ├── co-branding.md ............. client, partner, event [T4.2]
│   ├── localisation.md ............ EN/DE, formats, geo [T4.3]
│   └── reference/
│
├── adaptation.md .................. Layer 4 [T1.1]
│
├── artifacts/  .................... Layer 3 [T2.0 onwards]
│   ├── README.md .................. spec template + artifact catalogue
│   ├── linkedin.md ................ [T2.1]
│   ├── decks.md ................... [T2.2, extended T5.1]
│   ├── documents.md ............... [T2.3]
│   ├── print.md ................... [T2.4, extended T5.4]
│   ├── web.md ..................... [T2.5, extended T5.6]
│   ├── email.md ................... [T2.6]
│   ├── long-form.md ............... [T5.2]
│   └── video-audio.md ............. [T5.3]
│
├── templates/  .................... Layer 5 [Phase 3]
│   ├── README.md .................. register of every template, link, owner, version
│   ├── slides/ .................... master deck links/files
│   ├── docx/ ...................... Word templates
│   ├── canva/ ..................... links to Canva templates (README only)
│   └── html/ ...................... tokens.css, base css, per-artifact templates, render script
│
├── logos/ ......................... master files [E-01]
├── patterns/ ...................... Core Flow masters [E-04]
├── typography/files/ .............. Geist, Manrope [T3.0]
├── colors/swatches/ ............... .ase / .clr [T3.0]
├── imagery/ ....................... approved photo library [T1.3, E-07]
│
├── voice-and-tone.md .............. [T4.4]
├── style-guide.md ................. [T4.4]
└── boilerplates.md ................ company facts, contact blocks [T0.4]
```

### 6.3 Boundary rules

| Question | Answer |
|----------|--------|
| Where does a deck's slide order live? | `slide-db/decks/<deck>.md` (composition) |
| Where does a deck's visual profile (intensity, templates allowed, density) live? | `brand/artifacts/decks.md` |
| Where does the booklet's page list live? | `slide-db/decks/mini-booklet.md` |
| Where do the booklet's paper, size, bleed and grid live? | `brand/artifacts/print.md` + `brand/foundation/layout-patterns.md` |
| Where do event print quantities and budgets live? | `playbooks/event-attendance.md` (ops decision, not design) |
| Where does Jay's email address live? | `brand/boilerplates.md` |
| Where does the one-liner live? | `positioning/one-liner.md`. Brand files show `{one-liner}` |
| Where do client logo permissions live? | `proof/logos.md` |
| Where do persona pains and messages live? | `positioning/personas/` and `positioning/messaging-matrix.md` |
| Where does persona design treatment live? | `brand/adaptation.md` |

---

## 7. Ownership map: who owns which truth

| Topic | Owner file | Owner role | Everyone else |
|-------|-----------|------------|---------------|
| Brand identity (logo, colour, type, patterns) | `brand/foundation/brand-design-system.md` | Brand owner | Link, never restate values |
| Exact design values | `brand/foundation/design-tokens.md` (+ `templates/html/tokens.css` once T3.4 decides) | Brand owner | Reference token names |
| Rules and checklist | `brand/foundation/design-rules.md` | Brand owner | Run the checklist |
| Artifact look and production | `brand/artifacts/<family>.md` | Brand owner, with family lead | Artifact files link here |
| Adaptation rules | `brand/adaptation.md` | Brand owner + Sales lead | Set brief fields |
| Templates | `brand/templates/` + register | Designer | Copy, never edit masters |
| Company facts, contact blocks | `brand/boilerplates.md` | Brand owner | Insert by reference |
| Voice and tone | `brand/elements/foundation/voice-and-tone.md` | Content lead | Follow |
| Positioning, one-liner, personas, messaging | `positioning/` | Jay | Never restate in artifacts |
| Claims, metrics, logos, quotes, permissions | `proof/` | Jay / Delivery leads | Trace every claim |
| Artifact content and order | `slide-db/`, `pitches/`, `content/` | Family lead | Compose from truth |
| Event logistics, quantities, budgets | `playbooks/`, `channels/` | Marketing lead | n/a |

### Roles

No team file exists yet (`ops/team.md` is planned). Until it does, roles are:

| Role | Who (until assigned) | Responsibility |
|------|---------------------|----------------|
| Brand owner | Jay | Approves foundation changes, exceptions, print, co-branding, new templates |
| Designer | `{designer}` (internal or agency) | Masters (logo, patterns, slide/doc/Canva templates), print proofs |
| Sales lead | `{sales lead}` | Decks, one-pagers, proposals; adaptation rules for buyers |
| Marketing lead | `{marketing lead}` | Events, campaigns, landing pages, social channels |
| Content lead | `{content lead}` | LinkedIn, newsletter, POV, voice and tone |
| Delivery leads | per project | Case study input, weekly LinkedIn post, proof sign-off |
| AI agents | Claude sessions, recipes | Generate within specs, self-check, never decide open questions |

Task T6.3 assigns real names.

---

## 8. The design brief: how every artifact is specified

Every artifact starts with a brief in its frontmatter. **Fields and allowed values: `conventions.md`** (design brief block, added in T0.7). **How the fields resolve into a design (resolution order, clamp rule): `brand/adaptation.md` sections 1-2.**

---

## 9. The adaptation model (agreed 2026-11-15)

Agreed as decision D-M5 and **written in full in `brand/adaptation.md` (T1.1)**, which now owns it: four intensity levels, the element matrix, stage defaults, family ranges, persona profiles, vertical and geo adjustments, channel limits and four worked examples. This plan no longer restates it.

---

## 10. Artifact catalogue

**Moved to `brand/artifacts/README.md` on 2026-11-15 (task T0.8 / T2.0)** so it exists once. That file owns every artifact ID, composition file, format, word budget, priority and spec status. Summary at the time of the move:

| Family | IDs | P0 items | Spec file |
|--------|-----|----------|-----------|
| Decks | A-D01 to A-D09 | A-D01, A-D02, A-D03, A-D09 | `brand/artifacts/decks.md` (T2.2) |
| Documents | A-P01 to A-P08 | A-P01 to A-P04 | `brand/artifacts/documents.md` (T2.3) |
| Print | A-R01 to A-R06 | A-R01 to A-R03 | `brand/artifacts/print.md` (physical specs done, T2.4 completes) |
| LinkedIn and social | A-L01 to A-L08 | A-L01 to A-L05 | `brand/artifacts/linkedin.md` (T2.1) |
| Email | A-E01 to A-E04 | A-E01, A-E03 | `brand/artifacts/email.md` (T2.6) |
| Web | A-W01 to A-W03 | A-W01 | `brand/artifacts/web.md` (T2.5) |
| Long-form | A-F01 to A-F04 | none | `brand/artifacts/long-form.md` (T5.2) |
| Video and audio | A-V01 to A-V06 | none | `brand/artifacts/video-audio.md` (T5.3) |
| Other | A-O01 to A-O03 | none | see catalogue |

---

## 11. Work plan: phases and tasks

Each task has: what, why, output, acceptance criteria, dependencies, owner role. Effort is in AI-assisted working sessions (one focused session of about 1-2 hours), as a rough guide.

### Phase 0: Stabilise the single source of truth

**Why first:** everything later links to these owners. If we build specs on duplicated facts, the duplication spreads. No external dependencies; can be done immediately.

#### T0.1 Ownership map in `brand/README.md`
- **What:** add section 7's ownership map and section 6.3's boundary rules to `brand/README.md` in short form, linking here for detail.
- **Why:** the first file people open must say who owns what.
- **Output:** updated `brand/README.md`.
- **Acceptance:** every topic in section 7 appears with its owner file; principle 2 (composition vs presentation) stated in one sentence.
- **Depends on:** none. **Owner:** Brand owner. **Effort:** 0.25.

#### T0.2 De-duplicate print specs (fixes S1, S2)
- **What:** in `slide-db/decks/mini-booklet.md`, `pitches/templates/one-pager-template.md` and `playbooks/event-attendance.md`, replace physical spec tables (format, stock, colour, print file, screen file) with a one-line link to `brand/artifacts/print.md#A-R0x`. Keep content-side facts (use case, audience, quantity, page composition, word budget as content rule, delivery notes). Move stock, finish and any value missing from the foundation into `brand/artifacts/print.md` (created early here as a stub with the three print specs, completed in T2.4).
- **Why:** two copies of a spec always drift; print errors cannot be hotfixed.
- **Output:** three edited artifact files; `brand/artifacts/print.md` with A-R01 to A-R03 physical specs.
- **Acceptance:** `grep -n "gsm\|bleed\|CMYK" slide-db pitches playbooks` returns only links, no values. No physical value lost (compare before/after).
- **Depends on:** none. **Owner:** Brand owner. **Effort:** 0.5.

#### T0.3 Remove hardcoded positioning from brand files (fixes S3)
- **What:** replace literal positioning lines in `brand/foundation/README.md` and `layout-patterns.md` with `{one-liner}` and a link to `positioning/one-liner.md`. Note in the business card spec that the line is pulled from positioning.
- **Why:** positioning changes; brand files must not freeze it.
- **Acceptance:** `grep -rn "not slides" brand/` returns only references that say "from `positioning/one-liner.md`".
- **Depends on:** none. **Owner:** Brand owner. **Effort:** 0.1.

#### T0.4 Create `brand/boilerplates.md` (fixes S4)
- **What:** single source for: company names (full, short, legal entities per geo), registered addresses, website, generic contact email, and per-person contact blocks (name, role, email, phone, booking link, headshot path). Plus 1-line, 25-word and 50-word company descriptions as links to `positioning/` (descriptions are positioning; the file holds approved renderings or links).
- **Why:** contact details are retyped in every card, one-pager, booklet, signature and landing page.
- **Output:** `brand/boilerplates.md` with `{placeholders}` for every value not already in the repo.
- **Acceptance:** every artifact spec that needs contact details references this file; no value invented; E-07 raised for Jay to fill.
- **Depends on:** none. **Owner:** Brand owner. **Effort:** 0.25.

#### T0.5 Point `slide-db/README.md` to brand (fixes S6)
- **What:** update the Format section: source of truth is the composition markdown; visual production follows `brand/artifacts/decks.md` and the slide master in `brand/templates/`.
- **Acceptance:** link present; rule "never edit a slide inside a deck" preserved.
- **Depends on:** none. **Effort:** 0.1.

#### T0.6 Add design binding to recipes (fixes S5)
- **What:** update `recipes/README.md` recipe format: add step "Design brief (artifact ID, intensity, format, template)" to Inputs, and "Run `brand/foundation/design-rules.md` checklist, report failures" to the output step.
- **Why:** AI output must be bound to specs, not improvised.
- **Acceptance:** recipe format has both steps; principle 8 cited.
- **Depends on:** none. **Effort:** 0.1.

#### T0.7 Extend frontmatter with design brief fields
- **What:** add `artifact`, `intensity`, `geo`, `lang`, `format`, `template` as optional fields in `conventions.md`, with allowed values and a link to section 8 of this plan (later to `brand/adaptation.md`). Also confirm `brand` type (added 2026-11-15).
- **Acceptance:** fields documented with allowed values; existing frontmatter remains valid.
- **Depends on:** none. **Owner:** Brand owner. **Effort:** 0.1.

#### T0.8 Move the format registry (fixes S7)
- **What:** move the format registry table from `brand/foundation/layout-patterns.md` section 1 into `brand/artifacts/README.md` (artifact catalogue). Leave a link in `layout-patterns.md`. `layout-patterns.md` keeps grids and page templates only.
- **Acceptance:** registry exists once; all IDs match section 10.
- **Depends on:** T2.0 can be done together. **Effort:** 0.25.

**Phase 0 exit:** S1-S7 resolved; `map.md` updated for new files; session log entry.

---

### Phase 1: Adaptation layer and missing visual language

**Why now:** the adaptation model is the core of "target-specific design". Diagrams and imagery are needed by almost every P0 artifact (decks, case studies, LinkedIn), so they must exist before artifact specs reference them.

#### T1.1 Write `brand/adaptation.md`
- **What:** the full adaptation rules from section 9: intensity levels with an allowed-elements matrix (element × level), stage defaults, persona treatment, vertical treatment, geo and language, channel limits, resolution order (section 8), and at least four worked examples:
  1. Bosch CTO first meeting, DACH, consideration (A-D01, intensity 2, A4 handouts, EN with DE option)
  2. Procurement security pack for Zeiss, decision (A-P07, intensity 1)
  3. LinkedIn awareness carousel from a POV essay (A-L03, intensity 3)
  4. BMG media one-pager at an expo, consideration (A-R02, intensity 2-3)
- **Why:** turns "tailor it to the buyer" from taste into rule.
- **Inputs:** section 9; `positioning/personas/` and `positioning/verticals/` if written (if not, design-side profiles stand alone and link to the planned files).
- **Acceptance:** every element in `component-specifications.md` and every graphic device (pattern, ghost `t`, illustration, dark page) appears in the element × level matrix; each worked example states every brief field and the resulting design choices; no message content (that belongs in positioning).
- **Depends on:** T0.7. **Owner:** Brand owner + Sales lead. **Effort:** 1.

#### T1.2 Write `brand/foundation/diagrams.md`
- **What:** visual language for technical and business diagrams: architecture (layers, services, data flows), process flows, before/after, system context, comparison, timelines. Shapes (rounded rectangles, `radius.frame`), line weights, arrow style, colour roles (2026-11 wording, superseded: see `brand/foundation/diagrams.md` section 3 for the 2026-12 semantics), labels (Geist 600 / Manrope), icon use, max elements per diagram, levels of detail per persona (CTO detail vs CEO overview), how to show AI components and human-in-the-loop, how to redact client specifics. Tool guidance (Figma, Excalidraw-style vs clean, Mermaid for drafts).
- **Why:** "production, not slides" is proven with real architecture. Diagrams are the most persuasive asset for CTOs and the least standardised today.
- **Acceptance:** at least 5 diagram types each with a spec and an ASCII sketch; colour roles pass contrast rules; persona detail levels defined; referenced by T2.2 and T2.3.
- **Depends on:** none. **Owner:** Brand owner + Designer. **Effort:** 1.

#### T1.3 Write `brand/foundation/imagery.md`
- **What:** move sections 7-8 of `brand-design-system.md` here and expand: photography (subjects, light, crop, people, consent), product screenshots (niha and client systems: browser/device frames, crop, annotation with C-07, **mandatory redaction of client data and personal data**), illustration (VIG character and blobs, intensity 4 only), icon vs image decisions, **AI-generated imagery policy** (needs D-05), stock policy, image library structure in `brand/imagery/`, alt text.
- **Why:** imagery is where off-brand and risky material most often slips in (stock clichés, unredacted client screens).
- **Acceptance:** sections 7-8 removed from `brand-design-system.md` with a link (no duplication); redaction rule in `design-rules.md` MUST list; AI imagery rule reflects D-05 or is marked blocked.
- **Depends on:** D-05 for one section. **Owner:** Brand owner. **Effort:** 0.75.

#### T1.4 Update `brand/foundation/README.md` and `INDEX.md`
- **What:** add new files to read order and index; update gaps table.
- **Depends on:** T1.1-T1.3. **Effort:** 0.1.

#### T1.5 Accessibility section in `design-rules.md`
- **What:** alt text (LinkedIn images, PDFs, web), colour never the only signal, minimum sizes (already in tokens, link), reading order in PDFs, tagged PDF export where tools allow, captions on video, link text.
- **Why:** enterprise buyers increasingly check accessibility; it also makes content work on phones and projectors.
- **Acceptance:** section added; checklist updated.
- **Depends on:** none. **Effort:** 0.25.

**Phase 1 exit:** adaptation, diagrams, imagery and accessibility exist and are linked from the foundation README.

---

### Phase 2: Artifact specs for P0

**Why:** these are the artifacts in active use (event kit, LinkedIn weekly, first meetings, proposals). Each spec must exist before templates are built (principle 4).

#### T2.0 Spec template and catalogue: `brand/artifacts/README.md`
- **What:** the catalogue (section 10, plus the format registry from T0.8) and the **standard spec structure** every artifact section follows:
  1. ID, name, job to be done (one sentence)
  2. Audience and when to use / not use
  3. Formats and sizes (with geo variants)
  4. Intensity: default and allowed range
  5. Structure: ordered modules (with component IDs C-xx and slide/page template IDs S-xx)
  6. Density and word budgets
  7. Content sources (truth files; composition file)
  8. Adaptation notes (persona, vertical, geo deltas from `adaptation.md`)
  9. Production: tool of record, template, export settings, file naming
  10. Checklist (artifact-specific, on top of `design-rules.md`)
  11. Anti-patterns
  12. Examples (links once they exist)
- **Acceptance:** structure documented; catalogue matches section 10.
- **Depends on:** T0.8. **Effort:** 0.5.

#### T2.1 `brand/artifacts/linkedin.md` (A-L01 to A-L05)
- **What:** text-only post formatting (hook line, line breaks, length, emoji policy, hashtags, links in comments or not, how claims are sourced); single-image archetypes (stat card, quote card, statement, diagram) each with layout on 1080 × 1350; carousel structure (cover, 5-8 content pages, closing CTA, page counter, 30 words per page); event pre-announce and recap; profile banners and photos for Jay, team and company page; posting cadence lives in `channels/linkedin.md` (link, do not repeat).
- **Why:** Jay posts weekly (non-negotiable #3); this is our highest-volume visual channel.
- **Acceptance:** follows T2.0 structure; each archetype has an ASCII layout and token references; 33%-zoom legibility rule; alt text rule.
- **Depends on:** T1.1, T1.2 (diagram posts). **Owner:** Content lead. **Effort:** 1.

#### T2.2 `brand/artifacts/decks.md` (A-D01 to A-D03, A-D09)
- **What:** per-deck visual profile: intensity, allowed templates (S-01 to S-12), dark/light ratio, density, required modules (e.g. first meeting: problem, three pillars, two relevant proofs, how we engage, next step), pricing slide design for proposal review (C-10 table, no decoration), architecture slides (from T1.2), appendix rules, speaker notes, PDF export for email, and persona variants from `adaptation.md`. Atomic slide rules for `slide-db/`.
- **Acceptance:** follows T2.0; each deck lists slide templates in order; links to composition files; no slide copy in the spec.
- **Depends on:** T1.1, T1.2. **Owner:** Sales lead. **Effort:** 1.

#### T2.3 `brand/artifacts/documents.md` (A-P01 to A-P04)
- **What:** proposal (cover, executive summary, problem, approach, plan/timeline, team, commercials, terms, sign-off), SOW, discovery recap, 2-page case study (StoryBrand structure from `proof/case-studies/README.md` mapped to a page layout). Pricing tables, timelines (Gantt-lite), team page, signature block. Sober variant rules for later legal/security docs (A-P06 to A-P08 marked P1, stub only).
- **Acceptance:** follows T2.0; page-by-page layout for each; Google Docs style settings; geo variants (A4 / Letter).
- **Depends on:** T1.1, T1.2. **Owner:** Sales lead. **Effort:** 1.

#### T2.4 `brand/artifacts/print.md` (A-R01 to A-R03 complete)
- **What:** complete the stub from T0.2: physical spec, layout link (`layout-patterns.md` section 3), production and finishing, quantities link to playbook, proofing, reorder rules.
- **Acceptance:** single source for all print physical specs; artifact files link here.
- **Depends on:** T0.2. **Owner:** Marketing lead. **Effort:** 0.5.

#### T2.5 `brand/artifacts/web.md` (A-W01)
- **What:** per-event landing page: URL pattern (`t.a.c/{event-slug}`, needs domain decision in E-07), hero (event name, why we are there, Jay photo), 3 talking points, booking CTA, download of booklet PDF, tracking (UTM, QR source), mobile-first layout (people scan at the event), load-time budget, privacy/cookie notice for EU. Built from the HTML template (T3.4).
- **Why:** the event playbook depends on per-event QR targets for attribution.
- **Acceptance:** follows T2.0; mobile layout sketch; tracking fields defined; GDPR note.
- **Depends on:** T1.1. **Owner:** Marketing lead. **Effort:** 0.5.

#### T2.6 `brand/artifacts/email.md` (A-E01, A-E03)
- **What:** move the email signature spec from `layout-patterns.md` here; outbound and follow-up rule: **plain text, no HTML design, no images, no tracking pixels in first touch**, signature as the only brand element; when an attachment or link to a PDF is used, which artifact.
- **Acceptance:** signature spec exists once; plain-text rule explicit.
- **Depends on:** T0.4. **Effort:** 0.25.

**Phase 2 exit:** every P0 artifact in the catalogue (`brand/artifacts/README.md`) has spec status `good`.

---

### Phase 3: Production templates and AI binding

**Why:** specs say what good looks like; templates make good the default. This is where speed comes from.

#### T3.0 Fonts and swatches into the repo
- **What:** download Geist, Geist Mono and Manrope (SIL OFL) into `brand/typography/files/` with licence files; create `.ase` / `.clr` swatches from `design-tokens.md` (done 2026-12-02 in `brand/colours/`; was planned as brand/colors/swatches/).
- **Acceptance:** fonts install on macOS; licence files present; swatch values match tokens.
- **Depends on:** none. **Effort:** 0.25.

#### T3.1 Slide master (tool of record per D-02)
- **What:** build S-01 to S-12 as master layouts with theme colours and fonts set from tokens; footer, page numbers, placeholders. Record link/version in `brand/templates/README.md`.
- **Acceptance:** a deck built only from master layouts passes the checklist; theme colours equal tokens.
- **Depends on:** E-01 (logo masters), E-04 (patterns), D-02. **Owner:** Designer. **Effort:** 1-2.

#### T3.2 Canva brand kit and templates
- **What:** brand kit (colours, fonts, logos); templates for booklet, one-pager, business card, LinkedIn archetypes and carousel.
- **Depends on:** E-01, E-04, T2.1, T2.4. **Owner:** Designer. **Effort:** 1-2.

#### T3.3 Document templates
- **What:** Word (.dotx) templates for proposal, SOW, discovery recap, case study, and a sober template for legal/security (Microsoft 365, D-M11).
- **Depends on:** E-01, T2.3, D-02. **Owner:** Designer. **Effort:** 1.

#### T3.4 HTML templates for AI rendering: `brand/templates/html/`
- **What:** `tokens.css` (generated from `design-tokens.md`, D-M10), `base-print.css` (A4/A6/Letter page sizes, bleed), `base-screen.css`; templates: one-pager, case study 2-page, LinkedIn stat card, quote card, carousel page, event landing page; a render script (headless Chrome to PDF/PNG) with README; a token-check script that fails if `tokens.css` and `design-tokens.md` differ.
- **Why:** lets recipes and agents produce consistent, brand-exact output deterministically.
- **Acceptance:** each template renders from a sample data file; output passes checklist; token check passes.
- **Depends on:** T2.1, T2.3, T2.4, T2.5, D-M10 (decided); logos (E-01) for final, placeholder mark for development. **Owner:** AI agents + Brand owner review. **Effort:** 2.

#### T3.5 Bind recipes to specs and templates
- **What:** write or update recipes: `first-meeting-deck.md`, `linkedin-post-from-pov.md`, `case-study-from-notes.md`, `proposal-draft.md`, and a new `one-pager-for-account.md`, each with design brief, spec link, template, checklist step.
- **Acceptance:** each recipe run produces an artifact that names its template and passes checklist.
- **Depends on:** T3.4, T0.6. **Owner:** AI agents. **Effort:** 1.

#### T3.6 Template register `brand/templates/README.md`
- **What:** register of every template: ID, artifact ID, tool, link/path, version, owner, last updated, status.
- **Depends on:** T3.1-T3.4 (update as each lands). **Effort:** 0.25.

**Phase 3 exit:** every P0 artifact has a template in the register.

---

### Phase 4: Brand extensions (need decisions)

#### T4.1 `brand/foundation/brand-architecture.md` (t.a.c and niha)
- **What:** relationship model (branded house, endorsed, or separate) per D-01; logo lockups; when t.a.c leads vs niha leads; how niha appears in t.a.c decks and booklet; Product Hunt and demo implications; reconcile with niha's `ux/foundation/` (drift note in foundation README section 6).
- **Depends on:** D-01. **Owner:** Brand owner. **Effort:** 0.75.

#### T4.2 `brand/foundation/co-branding.md`
- **What:** t.a.c × Client lockup (header pattern from the one-pager), client logo permission check against `proof/logos.md`, partner rules (Anthropic, AWS follow their own guidelines, theirs win for their mark), event sponsor rules, logo walls, ordering and sizing.
- **Depends on:** E-01. **Owner:** Brand owner. **Effort:** 0.5.

#### T4.3 `brand/foundation/localisation.md`
- **What:** languages in scope (D-04), text expansion testing, number/date/currency/time formats per geo, paper size, legal entity and imprint per geo, hyphenation and line breaks for German, translation workflow and who approves translated copy.
- **Depends on:** D-04. **Owner:** Brand owner + Sales lead. **Effort:** 0.5.

#### T4.4 Verbal identity: voice and tone (first version `brand/elements/foundation/voice-and-tone.md`) and a style guide (planned)
- **What:** voice attributes mapped to the four values, tone by channel and stage, words we use / avoid, headline patterns, capitalisation, punctuation (including no em dashes), numbers and units, naming of t.a.c, niha and services.
- **Depends on:** E-08 (Jay input). **Owner:** Content lead. **Effort:** 1.

#### T4.5 P1 artifact specs
- **What:** A-D04 partner pitch, A-D08 niha deck (after T4.1), A-P05 mini case study, A-P06 to A-P08 sober documents, A-R04 dinner kit, A-L06 team posts, A-L07 hiring posts, A-E02 newsletter, A-E04 invitations, A-V03 niha demo video.
- **Depends on:** T2.0, T4.1 (for niha items). **Effort:** 2.

---

### Phase 5: P2 artifacts and depth

| Task | What | Depends on |
|------|------|-----------|
| T5.1 | `decks.md` extension: keynote (big-room legibility: min 40 px, one idea, no bullets), investor update, QBR | T2.2 |
| T5.2 | `long-form.md`: POV, blog, guest essays (publisher constraints), report and gated download PDF | T1.2, T1.3 |
| T5.3 | `video-audio.md`: thumbnails, shorts (captions, safe zones), title/lower-third cards, podcast one-sheet, audiograms | T1.3 |
| T5.4 | `print.md` extension: any new print pieces | T2.4 |
| T5.5 | Other social: X, YouTube, GitHub previews | T2.1 |
| T5.6 | `web.md` extension: website pages, gated landing pages | T2.5 |
| T5.7 | Press kit (A-O01) | T0.4, T1.3 |
| T5.8 | `foundation/data-visualisation.md`: chart types, annotation, tables vs charts, expands tokens section 8 | T1.2 |

---

### Phase 6: Rollout and adoption

**Why:** a system nobody uses protects nobody. Rollout can start after Phase 2 for rules and specs, and completes after Phase 3 for templates.

#### T6.1 Brand rules card
- **What:** one-page PDF (A4, intensity 2) built with the HTML template: the 10 MUSTs, 11 NEVERs, colour and type quick reference, where to find things, who approves. Source content is `design-rules.md` (link, do not fork; regenerate when rules change).
- **Depends on:** T3.4. **Effort:** 0.5.

#### T6.2 Team guides
- **What:** section 16 expanded into a team guide file (planned) if it outgrows this plan: per team, what you make, which specs and templates, which gates, common mistakes.
- **Depends on:** Phase 2. **Effort:** 0.5.

#### T6.3 Assign roles and reviewers
- **What:** fill section 7 roles with names; create or update `ops/team.md`; set review turnaround (e.g. peer review same day, brand owner within 2 working days).
- **Depends on:** D-03. **Owner:** Jay. **Effort:** 0.1.

#### T6.4 Walkthrough session
- **What:** 30-minute walkthrough for all teams, recorded; 10-minute version for new joiners. Covers: why, where to start, brief fields, checklist, gates, how to request change.
- **Depends on:** T6.1, T6.3. **Owner:** Brand owner.

#### T6.5 Legacy sweep
- **What:** inventory every place the old identity may live: Google Drive, Canva, Keynote files on laptops, website, LinkedIn banners (company and personal), email signatures, partner directories (Anthropic, AWS listings), event listings, proposal templates, invoice templates, GitHub profile, podcast bios. For each: owner, action (replace, archive, delete externally), due date, status. Keep the inventory in a legacy sweep file (planned).
- **Why:** protection. One old brochure forwarded by a buyer undoes the system.
- **Acceptance:** inventory complete; every item replaced or archived; zero legacy in circulation (success measure).
- **Depends on:** T3.1-T3.3 for replacements. **Owner:** Marketing lead. **Effort:** 1 + follow-up.

#### T6.6 Harvest legacy content into the truth layer
- **What:** the content harvest in `design-rules.md` section 4 and `_archive/legacy-collateral/README.md`: verify and move stats, certifications, case studies into `proof/`.
- **Note:** owned by the proof workstream; tracked here because new artifacts depend on it.
- **Depends on:** Jay / delivery leads for verification. **Owner:** Jay.

---

### Phase 7: Governance (ongoing)

| Task | What | Cadence |
|------|------|---------|
| T7.1 | Monthly audit: sample 5 buyer-facing artifacts, score against checklist, log results in `ops/` monthly review | Monthly |
| T7.2 | Quarterly foundation review: gaps, exceptions granted, rules to change | Quarterly |
| T7.3 | Change log discipline: every foundation or spec change logged | Every change |
| T7.4 | Template version check: templates match current tokens (token-check script) | Monthly |

---

### Phase 8: 2026-12 identity rollout

#### T8.1 Re-render deck and carousel pilots on the new tokens
- **What:** run `render_deck.py`, `build_deck_pptx.py`, `render_carousel.py` with the pilot content (archived inputs in `brand/_archive/2026-11-previous-identity/templates/pilot/`), review against S-01 to S-13.
- **Acceptance:** outputs pass `ai/design-review-checklist.md`; screenshots added to `brand/templates/README.md`.

#### T8.2 Rebuild the print kit generator
- **What:** new `brand/templates/html/print/` generator for booklet, business card (VIG design), letterhead, event one-pager, brochure, using the new patterns instead of motifs M1-M6. Reuse the archived generator's data handling and DRAFT guard.
- **Acceptance:** `check_layout.py` adapted to monoline patterns reports 0 issues; hard proof approved.

#### T8.3 Word templates (letterhead, proposal, SOW) on the new styles
- **Dependencies:** E-01 (or interim logos with sign-off).

#### T8.4 Close the `NEEDS_CONFIRMATION.md` list with the designer
- **What:** one review session; record answers, retag values, regenerate tokens.

#### T8.5 Social templates (hiring, event, stat, quote) from the VIG posts

## 12. Dependencies and critical path

```
Phase 0 (no deps) ──┬──> T1.1 adaptation ──┬──> T2.1 linkedin ──┐
                    │                      ├──> T2.2 decks ─────┤
                    ├──> T1.2 diagrams ────┤                    │
                    │                      ├──> T2.3 documents ─┤
                    ├──> T1.3 imagery (D-05)                    │
                    │                      ├──> T2.5 web ───────┤
                    ├──> T2.4 print ───────┴────────────────────┤
                    └──> T2.6 email                             │
                                                                v
          E-01 logos, E-04 patterns, D-02 tools ──> T3.1-T3.3 templates
                                        D-M10 ──> T3.4 HTML ──> T3.5 recipes ──> T6.1 rules card
                                                                v
                                         D-03 ──> T6.3 roles ──> T6.4 walkthrough
                                         T3.x ──> T6.5 legacy sweep
          D-01 ──> T4.1 niha ──> A-D08, A-V03, A-O02
          D-04 ──> T4.3 localisation
          E-08 ──> T4.4 voice
```

**Critical path to "teams can produce P0 work on-brand with templates":**
Phase 0 → T1.1 + T1.2 → T2.1-T2.6 → (E-01, E-04, D-02) → T3.1-T3.4 → T6.1, T6.3, T6.4.

**The external blocker on that path is E-01 (logo masters).** Request it now; everything up to Phase 3 can proceed without it.

---

## 13. External dependencies and asks

| ID | What | From | Blocks | Status |
|----|------|------|--------|--------|
| E-01 | Master logo files for the 2026-12 `tc` logo: logomark full colour / white, horizontal, horizontal + tagline, one-colour versions; SVG + PDF + PNG (N-04) | Designer | Print, all templates (T3.x), T4.2 | open; partly mitigated by interim vectors extracted from the 2026-12 VIG (`brand/logos/interim/`) |
| E-02 | Full-colour horizontal logotype with tagline; confirm horizontal print minimum (N-02, N-04) | Designer | Light covers, print | open (full-colour horizontal without tagline now exists in the VIG) |
| E-03 | Official CMYK and Pantone values; printer hard proof | Designer, printer | First print run | open |
| E-04 | Pattern masters (Core Flow Hero, Ambient, Core Split, Core Arches, Core Corner) and the 12 graphic elements as SVG (N-17, N-18) | Designer | Covers, booklet, social templates | partly mitigated: interim vectors extracted from the 2026-12 VIG |
| E-05 | Icon set decision or custom set (Lucide is interim) | Designer | Consistency of T3.x | open |
| E-06 | Approved photography: Jay headshot, team photos, client-site photos with permission | Jay, delivery leads | Booklet back cover, landing pages, LinkedIn | open |
| E-07 | Contact facts for `brand/boilerplates.md`: legal entities, addresses, emails, phone, booking link, event URL domain | Jay | T0.4 completion, A-R03, A-W01 | open |
| E-08 | Voice and tone input (examples of writing Jay likes / hates) | Jay | T4.4 | open |
| E-09 | `positioning/one-liner.md` live, personas, verticals | Jay (positioning workstream) | Print (gate), adaptation examples | open |
| E-10 | `proof/logos.md` with client logo permissions | Jay, delivery leads | Logo rows, case studies, co-branding | open |
| E-11 | Answers to the 2026-12 VIG specification questions (`NEEDS_CONFIRMATION.md`, N-01 to N-34) | Designer, Jay | Moving `[Measured]` / `[Repo]` values to approved | open |
| E-12 | Source and licence of the VIG imagery examples; decision D-05 (N-21) | Designer, Jay | External use of brand-atmosphere imagery | open |

---

## 14. Decisions: made and open

### Made

| ID | Decision | Date | Why |
|----|----------|------|-----|
| D-M1 | Design system lives in `brand/` (not a top-level `ux/`) | 2026-11-15 | `brand/` is the declared truth layer for identity in `map.md`; avoids two sources |
| D-M2 | The 2026 VIG overrides older brand references ("deep teal + warm amber") | 2026-11-15 | Newest official source |
| D-M12 | The 2026-12 VIG supersedes the 2026-11 VIG in full; previous foundation and assets archived, not deleted | 2026-12-02 | Newest approved source (user instruction); archive keeps history traceable |
| D-M13 | Element-level documentation in `brand/elements/` with a fixed 16-section structure; foundation keeps system rules and canonical tokens | 2026-12-02 | Every element needs actionable rules without reopening the PDF; one structure helps humans and AI retrieval |
| D-M14 | `design-tokens.md` also generates `brand/tokens/*.json` (extends D-M10) | 2026-12-02 | Machine-readable tokens for code and AI with the same single source |
| D-M3 | ~~Geist 600-900 for headings and display~~ **Superseded 2026-12-02:** the 2026-12 VIG hierarchy specifies Geist Bold 700 / ExtraBold 800 | 2026-11-15 | Matched what the 2026-11 VIG did on its pages |
| D-M4 | Lucide as interim icon library | 2026-11-15 | Closest open set to VIG style; replace if E-05 delivers a custom set |
| D-M5 | Four-level intensity model + resolution order (sections 8-9) | 2026-11-15 | Agreed with Jay as the adaptation approach |
| D-M6 | Composition vs presentation boundary (principle 2) | 2026-11-15 | Fixes duplication found in audit |
| D-M7 | ~~Character illustration and googly eyes only at intensity 4~~ **Superseded 2026-12-02:** both devices are deprecated; the 2026-12 VIG has no illustration style | 2026-11-15 | Enterprise sales audience |
| D-M8 | Outbound email is plain text | 2026-11-15 | Deliverability and credibility; design lives in attachments and landing pages |
| D-M9 | Root files have no number prefixes | 2026-11-15 | Jay's instruction |
| D-M10 | `design-tokens.md` is the canonical token source; `brand/templates/html/build_tokens.py` generates `tokens.css` and `--check` fails on any mismatch (was D-06) | 2026-11-15 | Humans edit docs; machines get a generated file; one source |
| D-M11 | Microsoft 365: Word for documents; HTML for everything AI-generated that nobody edits afterwards; Canva optional, never tool of record where HTML covers it (part of D-02) | 2026-11-15 | Jay's environment; buyers redline in Word; HTML is exact and AI-friendly |

### Open (ask the user; do not decide in a session)

| ID | Question | Options | Recommendation | Blocks |
|----|----------|---------|----------------|--------|
| D-01 | How does niha relate to the t.a.c brand? (Evidence 2026-11-15: the public niha landing page signs "niha by tech.at.core", i.e. the endorsed option; Jay to confirm) | (a) Separate brand with own identity, (b) Endorsed: "niha by tech.at.core", (c) Product name inside t.a.c identity | (b) endorsed, so niha borrows t.a.c trust while it is early, and can stand alone later | T4.1, A-D08, A-V03, A-O02 |
| D-02 | Tool of record for **decks** (the remaining part of D-02; documents and AI output decided in D-M11) | PowerPoint generated from templates; HTML generated PDF; or a split | Split: PowerPoint for decks sales presents and tailors, HTML for deck PDFs. **Pilot running:** `brand/templates/pilot/README.md` (scorecard) | T3.1 |
| D-03 | Who are the brand owner, designer and reviewers? | Names | Jay as brand owner until delegated; name a designer | T6.3, gates in section 17 |
| D-04 | Localisation scope | EN only; EN + DE; EN + DE for DACH accounts only | EN + DE for DACH decision-stage material (proposals, one-pagers); EN elsewhere | T4.3 |
| D-05 | AI-generated imagery policy (the 2026-12 VIG imagery page looks rendered; N-21) | Never; abstract only; atmosphere imagery allowed with review | Brand-atmosphere scenes in the VIG style allowed with review; never identifiable people, client sites or fake product screens (`brand/elements/imagery/ai-image-generation.md`) | T1.3, external imagery |

---

## 15. Status board

Update this table at the end of every task. Resume from the first `todo` whose dependencies are `done`.

| Task | Title | Phase | Depends on | Owner role | Status |
|------|-------|-------|-----------|-----------|--------|
| T0.1 | Ownership map in brand README | 0 | - | Brand owner | done |
| T0.2 | De-duplicate print specs | 0 | - | Brand owner | done |
| T0.3 | Remove hardcoded positioning from brand | 0 | - | Brand owner | done |
| T0.4 | Create boilerplates.md | 0 | - | Brand owner | done |
| T0.5 | slide-db README points to brand | 0 | - | Brand owner | done |
| T0.6 | Design binding in recipes README | 0 | - | Brand owner | done |
| T0.7 | Design brief fields in conventions | 0 | - | Brand owner | done |
| T0.8 | Move format registry | 0 | T2.0 (together) | Brand owner | done |
| T1.1 | adaptation.md | 1 | T0.7 | Brand owner + Sales | done |
| T1.2 | diagrams.md | 1 | - | Brand owner + Designer | done |
| T1.3 | imagery.md | 1 | D-05 (one section) | Brand owner | done (AI imagery section waits on D-05; interim rule: no AI images) |
| T1.4 | Foundation README + INDEX update | 1 | T1.1-T1.3 | Brand owner | done |
| T1.5 | Accessibility section | 1 | - | Brand owner | done |
| T2.0 | Artifact spec template + catalogue | 2 | T0.8 | Brand owner | done |
| T2.1 | linkedin.md | 2 | T1.1, T1.2 | Content lead | done |
| T2.2 | decks.md | 2 | T1.1, T1.2 | Sales lead | done |
| T2.3 | documents.md | 2 | T1.1, T1.2 | Sales lead | done |
| T2.4 | print.md complete | 2 | T0.2 | Marketing lead | done |
| T2.5 | web.md (event landing page) | 2 | T1.1 | Marketing lead | done |
| T2.6 | email.md | 2 | T0.4 | Brand owner | done |
| T3.0 | Fonts and swatches | 3 | - | Brand owner | doing (fonts done: static, variable, licences; swatches pending) |
| T3.1 | Slide master | 3 | E-01, E-04, D-02 | Designer | blocked |
| T3.2 | Canva kit + templates | 3 | E-01, E-04, T2.1, T2.4 | Designer | blocked |
| T3.3 | Document templates | 3 | E-01, T2.3, D-02 | Designer | blocked |
| T3.4 | HTML templates + render + token check | 3 | T2.x, D-M10 | AI + Brand owner | doing (tokens.css generator and check, fonts.css, deck and carousel templates done; one-pager, case study, LinkedIn image, landing page pending) |
| T3.5 | Recipes bound to specs | 3 | T3.4, T0.6 | AI | todo |
| T3.6 | Template register | 3 | T3.1-T3.4 | Designer | todo |
| T4.1 | Brand architecture (niha) | 4 | D-01 | Brand owner | blocked |
| T4.2 | Co-branding | 4 | E-01 | Brand owner | todo |
| T4.3 | Localisation | 4 | D-04 | Brand owner + Sales | blocked |
| T4.4 | Voice and tone, style guide | 4 | E-08 | Content lead | blocked |
| T4.5 | P1 artifact specs | 4 | T2.0, T4.1 | Family leads | todo |
| T5.1-T5.8 | P2 artifacts and depth | 5 | see section 11 | Family leads | todo |
| T6.1 | Brand rules card | 6 | T3.4 | Brand owner | todo |
| T6.2 | Team guides | 6 | Phase 2 | Brand owner | todo |
| T6.3 | Assign roles and reviewers | 6 | D-03 | Jay | blocked |
| T6.4 | Walkthrough session | 6 | T6.1, T6.3 | Brand owner | todo |
| T6.5 | Legacy sweep | 6 | T3.1-T3.3 | Marketing lead | todo |
| T6.6 | Harvest legacy content into proof | 6 | Jay verification | Jay | todo |
| T7.1-T7.4 | Governance cadence | 7 | Phase 6 | Brand owner | todo |

**Next up:** Jay scores the D-02 pilot (`brand/templates/pilot/README.md`) and decides the deck tool. Meanwhile unblocked: finish T3.4 (one-pager, case study, LinkedIn image, landing page HTML templates), T3.0 swatches, T4.2 co-branding, T4.5 P1 specs (not niha). T3.1-T3.3 masters still wait on E-01 / E-04.

---

## 16. How teams use the system

### Everyone

- Start at `brand/foundation/README.md`. Check `design-rules.md` before anything leaves the building.
- Fill the design brief (section 8) in the artifact's frontmatter.
- Never type a claim, number, client name or contact detail from memory. Pull it from `proof/`, `positioning/` or `brand/boilerplates.md`.
- Never edit a master template. Copy it.
- If the system does not cover what you need, ask (section 18). Do not improvise and ship.

### Sales

- **Make:** first meeting, discovery recap and proposal review decks; one-pagers; proposals and SOWs.
- **Use:** `brand/artifacts/decks.md`, `documents.md`, `print.md`; `brand/adaptation.md` for the account's persona, vertical, stage and geo.
- **Must:** set intensity by stage (decision material is 1-2); use the buyer's words in headers; choose case studies by relevance; no price on one-pagers; pass Gate B for anything sent to a buyer.
- **Never:** send legacy decks or the old brochure; logo walls or service catalogues; unsourced numbers.

### Marketing

- **Make:** event kit (cards, booklet, landing pages), campaigns, company social, invitations.
- **Use:** `print.md`, `web.md`, `linkedin.md`, `print-and-production.md`.
- **Must:** per-event QR URLs; preflight and Gate C for every print run; run the legacy sweep (T6.5).
- **Never:** print anything before `positioning/one-liner.md` is live; reprint legacy material.

### Content

- **Make:** LinkedIn (Jay and team), newsletter, POV essays, carousels, reports.
- **Use:** `linkedin.md`, `email.md`, `long-form.md`, `diagrams.md`.
- **Must:** archetype per post (text, stat, quote, statement, diagram, carousel); alt text; 32 px minimum on images; claims from `proof/`.
- **Never:** illustration (none exists in the 2026-12 VIG); stock clichés.

### Brand / design

- **Make:** masters (slides, docs, Canva, HTML), logos and patterns in the repo, print proofs.
- **Own:** foundation, adaptation, artifact specs, template register, change log, audits.
- **Must:** change tokens before templates; log every change; keep templates in sync with tokens.

### Leadership

- Approve exceptions and foundation changes (Gate C). Decide open questions (section 14). Back the rule: no checklist, no send.

### AI agents

- Follow the resume protocol (section 1) for system work.
- For artifact generation: read the brief, the artifact spec, `adaptation.md`, then build from the template; run the checklist and report failures in the output; never invent facts; never decide open questions.

### RACI (system work)

| Activity | Brand owner | Designer | Sales | Marketing | Content | AI agents |
|----------|------------|----------|-------|-----------|---------|-----------|
| Foundation and tokens | A/R | C | I | I | I | R (drafts) |
| Adaptation rules | A | C | R | C | C | R (drafts) |
| Artifact specs | A | C | R (decks, docs) | R (print, web) | R (linkedin, long-form) | R (drafts) |
| Templates | A | R | C | C | C | R (HTML) |
| Legacy sweep | A | C | R (decks) | R | R (social) | I |
| Audits | A/R | C | I | I | I | R (checks) |

A = accountable, R = responsible, C = consulted, I = informed.

---

## 17. How an artifact gets made (workflow and review gates)

```
1 Brief ──> 2 Spec ──> 3 Truth ──> 4 Template ──> 5 Compose ──> 6 Gate A ──> 7 Gate B/C ──> 8 Export ──> 9 File
```

1. **Brief:** create the artifact file from its composition template; fill frontmatter including design brief fields.
2. **Spec:** open `brand/artifacts/<family>.md` for the artifact ID; apply `brand/adaptation.md` for the brief.
3. **Truth:** gather claims, numbers, logos, quotes from `proof/` and `positioning/`; contact blocks from `brand/boilerplates.md`. If missing, stop and write the source first.
4. **Template:** copy the master from `brand/templates/` (register gives the link).
5. **Compose:** fill the template following the spec's module order and word budgets.
6. **Gate A, self-check (everyone, every artifact):** `design-rules.md` checklist + the artifact's checklist.
7. **Gate B, peer review (all buyer-facing):** someone other than the author checks claims trace to proof and the checklist passes. **Gate C, brand owner approval** for: anything printed, paid placements, public launches, co-branded pieces, new templates, and any exception.
8. **Export:** per `print-and-production.md` (two files for print).
9. **File:** final file named per conventions, stored with its composition file (e.g. `pitches/in-flight/<opportunity>/`), status set to `live`.

| Artifact type | Gate A | Gate B | Gate C |
|---------------|--------|--------|--------|
| Internal draft | yes | no | no |
| LinkedIn post (text or image) | yes | yes (first 4 weeks for each person, then spot checks) | no |
| Deck, proposal, one-pager sent to a buyer | yes | yes | no |
| Anything printed | yes | yes | yes |
| Co-branded, paid, press, launch | yes | yes | yes |
| New template or exception | yes | yes | yes |

---

## 18. Governance: change, exceptions, audits

### Requesting a change

1. Describe the need (artifact, brief, what the system does not allow or cover).
2. Brand owner decides: (a) already covered (point to rule), (b) add or change a `[Repo]` rule or spec, (c) one-off exception.
3. Changes are made in the owner file first (tokens → foundation → artifact spec → templates), logged in the foundation change log and section 20.

### Exceptions

- Allowed only with Gate C approval, recorded in the artifact's frontmatter as `exception: {what} approved by {name} {date}`.
- Two exceptions of the same kind in a quarter means the rule is wrong: change the rule at the quarterly review.
- Never an exception: logo misuse, unsourced claims, legacy identity, unredacted client data, price on print.

### Versioning

- Foundation and specs: `last_updated` in frontmatter + change log entries.
- Templates: version in the register (`slides-master-v1`); artifacts record the template version in frontmatter.
- A new VIG: replace the PDF (kebab-case name), re-read once, update `brand-design-system.md` and tokens, bump template versions, run the token check, announce.

### Audits

- Monthly (T7.1): 5 artifacts sampled across teams; score pass/fail per checklist item; log in the monthly review; fix failures at the source (rule, spec or template), not just the artifact.
- Quarterly (T7.2): gaps, exceptions, success measures (section 3).

---

## 19. Risks and mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|-----------|
| Teams ignore the system and keep making things their own way | Medium | High | Templates make the right way the fast way; Gate B for buyer-facing; walkthrough; audits with fixes at source |
| Logo and pattern masters never arrive | Medium | High | Request E-01/E-04 now; proceed with specs and HTML using placeholders; escalate if not delivered by Phase 3 |
| Duplication creeps back | High | Medium | Principle 1 and 2 in every review; token-check script; audit includes "values typed instead of linked" |
| Over-specification slows people down | Medium | Medium | Quick reference first; specs follow one structure; P2 items wait until needed |
| Mint Green and Forest Green print dull in CMYK | High | Low-medium | Hard proof before first run (E-03, N-01); limit Mint Green to accents in print; Pantone for cards and merchandise |
| Positioning is not live, so print stays blocked | High | High | Positioning workstream owns E-09; brand work does not wait for it |
| AI generates off-brand or invented content | Medium | High | HTML templates, bound recipes, mandatory checklist in recipe output, no-fabrication rule |
| Legacy material resurfaces from outside the repo | High | Medium | Legacy sweep (T6.5) with external inventory; monthly audit includes one external channel |
| niha and t.a.c identities diverge confusingly | Medium | Medium | Decide D-01; reconcile niha foundation (T4.1) |

---

## 20. Session log

Add one line per working session: date, who/which session, tasks touched, outcome, follow-ups.

| Date | Session | Tasks | Outcome |
|------|---------|-------|---------|
| 2026-11-15 | Claude (Opus) with Jay | Foundation build | VIG transcribed into `brand/foundation/` (7 docs + reference frames). Stale colour references fixed. Root files de-numbered. `CLAUDE.md` created. |
| 2026-11-15 | Claude (Opus) with Jay | Audit + plan | Coverage audit (5 of ~35 artifact types specified; adaptation, production and verbal layers missing; 7 single-source breaks). This plan written. Next: Phase 0. |
| 2026-11-15 | Claude (Opus) with Jay | T0.1-T0.8, T2.0 (Phase 0) | Ownership map in `brand/README.md`. Print physical specs moved to new `brand/artifacts/print.md`; booklet, one-pager and event playbook now link (values unchanged). Hardcoded positioning line removed from brand files. `brand/boilerplates.md` created (placeholders; legacy facts marked *legacy, verify*). `slide-db/README.md`, `recipes/README.md` and `conventions.md` (design brief fields) updated. Format registry and plan catalogue moved to `brand/artifacts/README.md`. Fixed: event playbook said booklet PDF is "same file as print", contradicting the two-export rule. Found, not fixed (content decisions for Jay): booklet lists 9 pages but saddle-stitch needs 8 or 12; persona values in `conventions.md` (vp-eng, cao, no ceo) differ from `map.md` persona files. Next: Phase 1. |
| 2026-11-15 | Claude (Opus) with Jay | T1.1-T1.5 (Phase 1) | `brand/adaptation.md` (intensity levels, 4-level element matrix, stage defaults, family ranges, persona profiles keyed to `conventions.md` values with `ceo` and `head-of-product` marked pending, vertical and geo rules, channel limits, 4 worked examples). `brand/foundation/diagrams.md` (fixed colour semantics with contrast values, 8 diagram types DG-1 to DG-8, detail levels per persona, redaction). `brand/foundation/imagery.md` (photography, headshots, consent, screenshots and framing, redaction checklist, illustration at intensity 4 only, stock, AI imagery interim ban pending D-05, library structure); illustration and photography moved out of `brand-design-system.md`. `design-rules.md`: MUST 11-13, NEVER 12-13, checklist groups, accessibility section 6. Plan sections 8-9 now point to `adaptation.md`. Resolved: old illustration rule allowed "social content", now intensity 4 only. Still open for Jay: persona key naming, D-05. |
| 2026-11-15 | Claude (Opus) with Jay | T2.1-T2.6 (Phase 2) | Specs written: `brand/artifacts/linkedin.md` (A-L01 text formatting, A-L02 five image archetypes, A-L03 carousel, A-L04 event posts, A-L05 banners and profiles), `decks.md` (deck-wide rules, module sets for A-D01 first meeting, A-D02 discovery recap, A-D03 proposal review incl. pricing slide, A-D09 atomic slides), `web.md` (A-W01 event landing page incl. UTM and QR variants, weight budget, GDPR consent), `documents.md` (A-P01 proposal page plan, A-P02 SOW, A-P03 recap, A-P04 2-page case study, interim sober rules), `print.md` completed (A-R01 to A-R03, print gate and reprint rule), `email.md` (A-E01 signature moved from layout-patterns, A-E03 plain-text outbound). Template variants S-01b / S-02b added for intensity 2. File naming consolidated into the export matrix. Catalogue: 16 artifacts now `good`. Fixed during work: business card QR draft contradicted the playbook (now per-event). Still open for Jay: booklet page count (8 or 12), persona keys, D-05; next decisions needed: D-06, D-02. |
| 2026-11-15 | Claude (Opus) with Jay | D-06, D-02 pilot, T3.0, T3.4 (partial) | Decisions: D-M10 (tokens canonical in `design-tokens.md`, generated CSS) and D-M11 (Microsoft 365: Word for documents, HTML for AI output, Canva optional); deck tool remains D-02 pending the pilot. Fonts (Geist, Geist Mono, Manrope; static weights generated from the OFL variable fonts) added to `brand/typography/files/`. Built `build_tokens.py` (its first check caught `walnut-10` missing from the CSS block; fixed), `fonts.css`, HTML deck generator, PowerPoint deck generator (sets brand theme colours and fonts), HTML carousel generator; pilot outputs in `brand/templates/pilot/` with a scorecard. HTML outputs checked visually; PowerPoint checked structurally only (Quick Look hung; needs Jay to open with fonts installed). Google Slides / Keynote / Google Docs references replaced with PowerPoint / Word / HTML across the system. |
| 2026-11-15 | Claude (Opus) with Jay | Bengaluru expo (16-18 Nov) print kit | Interim logos extracted unchanged from the VIG (`brand/logos/interim/`; E-01 partly mitigated). New generator `render_print.py` (archived 2026-12-02 in `brand/_archive/2026-11-previous-identity/templates/html-print/`) (A6 8-page booklet with bleed and spine margins, 3.5 x 2 in card, QR, DRAFT guard). Event run sheet, print kit, printer order and lead log in `channels/events/2026-11-17-bengaluru-tech-summit/`; `channels/events.md` created. Truth-layer drafts: `positioning/one-liner.md`, `proof/logos.md`, `slide-db/company-overview/who-we-are.md`, `slide-db/methodology/delivery-model.md`, `slide-db/methodology/pilot-to-production.md`, `slide-db/product/niha-overview.md` (needs Jay). Booklet composition resolved to 8 pages. Card spec now puts contact details on the front and adds the India size. Playbook gained short-notice and India sections. Rule exceptions listed for Jay's Gate C approval in the run sheet. |
| 2026-11-15 | Claude (Opus) with Jay | Expo kit v2 from reference docs | Added `reference/` (niha landing page, AI-native product engineering guide, text extracts, reuse rules; guide flagged as containing confidential client detail). New atom `slide-db/methodology/ai-native-product-engineering.md`; `slide-db/product/niha-overview.md` filled from the landing page (future tense). Booklet grown to 12 pages (framework layers, workflow, principles, two niha pages with waitlist QR). New artifact A-R07 event one-pager (front framework, back niha) with composition `slide-db/decks/event-one-pager.md`, spec in `print.md`, generator support in `render_print.py`. D-01 evidence recorded (landing page uses "niha by tech.at.core"). |
| 2026-11-15 | Claude (Opus) with Jay | BTS 2026 details | Event confirmed as Bengaluru Tech Summit 2026, 17-19 Nov, BIEC; folder renamed `channels/events/2026-11-17-bengaluru-tech-summit/` (all references updated) and the leadership brief stored there. Run sheet reworked around the brief: focus on international companies seeking an India partner, InterlinX (8-12 meetings), IGCC / German delegation, target table, positioning note (German-quality delivery with Indian scale, not a body shop). Print kit: card for Sanjana Mudiganti (spelling corrected from the input), BIEC on the cover, Trelleborg Marine Systems named per the brief, "teams in India and Germany" added. `proof/logos.md` and `brand/boilerplates.md` updated. Still missing: phone, booking QR links, QR label. |
| 2026-11-15 | Claude (Opus) with Jay | BTS 2026: second attendee, LinkedIn QR | QR targets set to LinkedIn profiles (decoded from screenshots; regenerated in brand colours; all QR codes verified by decoding the print PDFs). Final print files for Sanjana's card, booklet and one-pager. Generator: one card per person (`card_people`), nested value fill, optional niha lead line. Lekha Manchala (Head of Product & Innovation, leads niha) added: card (DRAFT until email and phone), niha lead line on booklet page 11 and one-pager back, roles split in the run sheet, boilerplates and niha atom updated. |
| 2026-11-15 | Claude (Opus) with Jay | Structured data model | Split the print kit's flat `values` into single-source data: `brand/data/people.json` (people by slug, first name first), `brand/data/company.json` (company facts, niha), `channels/events/<event>/event.json` (event facts, attendee slugs, primary contact, campaign). Print kit now holds only copy and layout with references (`{event.*}`, `{contact.*}`, `{person.*}`, `{company.*}`, `{niha.*}`); generator computes names, QR targets (booking link else LinkedIn), labels and UTM tags, and renders one card per attendee. Regenerated output verified identical (text and QR) to the previous files; adding an attendee tested. `brand/boilerplates.md` now documents the data files instead of duplicating values. |
| 2026-11-15 | Claude (Opus) with Jay | Card redesign (wow) + brand expression rules | Core Flow Hero, Ambient, Focus extracted as vector SVG from the VIG (`brand/patterns/interim/`), motif catalogue M1-M6 and usage rules (crop, uniform scale, 90-degree rotation, bundles whole, ends bleed, no text on ribbons, QR in M3/M4 loops, Pine Teal at intensity 3+). New brand-expression section (one brand moment per surface, meaning before decoration, one story across sides, tactile print). Business card redesigned: front M1 bend off the corner, back M3 fingerprint loops framing the QR ("the path leads to the person"); intensity raised to 3. Generator gained `motif()` / `motif_box()`. Both cards regenerated, QR codes verified. |
| 2026-11-15 | Claude (Opus) with Jay | Booklet redesign (wow) | 12-page booklet rebuilt as spreads with dark rhythm (1, 4, 7, 12) and one brand moment per page: M1 cover (card family), highlighted problem statement, DG-7, Mint numerals, layer stack, actor-coloured workflow, Mint checks, M1 plan page with Sage outcome chips, M3 loops behind the next-step card, M6 sparkles, M5 ring, M3 loops framing the QR on the back. Running folio with blind folios. Motif rotation now geometric (90-degree steps, mirroring). Foundation updated (layout-patterns 3.1, C-09, C-13, brand-design-system 6.3 and 9). All print files regenerated; all QR codes verified. |
| 2026-11-15 | Claude (Opus) with Jay | Event one-pager redesign (wow) | Front: M1 mirrored arching through the header corner, larger lead paragraph, five-layer stack, actor-coloured seven steps with legend, principles cards with check discs, teal footer. Back: Mint display header with niha lead line, layer cards, colour-coded one-gate flow, chips, data checks, close with the waitlist QR inside M3 loops (same gestures as card and booklet). Ghost `t` removed from the back. Spec in `print.md` A-R07 updated; rule 9.1.1 clarified (one graphic moment per surface). All print files regenerated and QR codes verified. |
| 2026-11-15 | Claude (Opus) with Jay | Booklet review round (Jay's notes) | Removed "Not slides" everywhere it is printed (one-liner short form now "AI shipped into production."; `context.md` still has the old line, flagged). "Evals" became "Measured quality", "DPA and DPIA" became "data protection" (atoms, kit, templates). Page 2: "Made for" panel and larger statement; page 3 rebuilt as a gate path with icons; page 5 as a monochrome hub diagram; page 6 single AI accent; niha icons monochrome; one-pager front and back brought to the same restraint (hub diagram, single accent, monochrome flow), clearance measured at 11 mm. New hard rules: colour restraint (secondary colours only in patterns and illustrations) and plain words. All files regenerated, 6/6 QR codes verified, banned phrases absent from print output. |
| 2026-11-15 | Claude (Opus) with Jay | Pixel precision pass + rules | Built `brand/templates/html/print/check_layout.py` (safe zone, A4 margin, near-miss alignment, recurring positions, text on ribbons, overlaps, small type, orphans). First run on booklet, one-pager and cards found 60+ issues after triage of false alarms: folios inside the cutting zone, highlight shifting text 0.8 mm, orphan words in headings and text, hub text 0.33 mm off, unbordered flow box 0.26 mm off, one-pager footer email colliding with the QR label and sitting 4 mm from trim, card line 4.7 mm from trim, back-cover baseline off the folio line. All fixed (text-wrap balance/pretty globally, manual phrase breaks, compensated padding); all four pieces at 0 issues, zoom-reviewed, QR codes verified. Lekha added to the booklet back cover (all attendees from `event.json`). Precision made a brand-core MUST (design-rules MUST 0, section 7; rule 9.1.12; `CLAUDE.md`; `context.md` non-negotiable 6). `context.md` positioning line updated (no "not slides"). Note: another session added a tri-fold brochure (A-R06) to the generator and kit; left untouched. |
| 2026-11-15 | Claude (Opus) with Jay | Booklet p2 field label | Replaced the printed instruction "Write their name here before you hand it over" with a neutral field label "Name · Company" under the writing line; rule added (no team instructions on buyer copies, `brand-design-system.md` 9.1.10). Precision check 0 issues. |
