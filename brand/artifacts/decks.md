---
title: Deck artifact specs
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, artifacts, decks, slides, sales]
---

# Deck Artifact Specs

How every sales deck and atomic slide looks and is produced. Follows the standard spec structure in `README.md`.

Linked, not repeated:

- **Slide frame, grid, templates S-01 to S-12 (and variants S-01b, S-02b), deck rhythm:** `brand/foundation/layout-patterns.md` section 2
- **Components:** `brand/foundation/component-specifications.md`
- **Diagrams:** `brand/foundation/diagrams.md`
- **Intensity and persona treatment:** `brand/adaptation.md`
- **Which atoms, in what order, and what they say:** the composition file in `slide-db/decks/` (owned by sales; this file never holds slide copy)
- **Export:** `brand/foundation/print-and-production.md` section 1

**How module sets work:** each deck spec lists the *modules* a deck must or may contain, which template each module uses, and its typical position. The composition file picks the actual atoms and sets the final order. If a composition file needs a module not listed here, add it here first.

---

## Rules for every deck

1. **Built only from master layouts** (`brand/templates/`, T3.1). No free-form slides.
2. **One idea per slide; title states the point** (C-03).
3. **Word budget:** about 40 words of body per slide (excluding title and labels). More goes to speaker notes or the appendix.
4. **Minimum text 20 px** on 1920 x 1080 (`design-tokens.md` 4.3).
5. **Every number, logo and quote from `proof/`;** case studies chosen for relevance to the account, not prestige.
6. **Appendix after the closing slide (S-12)**, introduced by an S-03 divider titled "Appendix". Appendix slides follow the same rules but may run Level 3 diagrams and up to 60 words.
7. **Speaker notes** on every content slide: the one sentence to say, the proof source, and what to skip if short on time.
8. **Two outputs per deck:** the live deck (presented) and a PDF for email (named and sized per `print-and-production.md` section 1). The PDF has builds flattened and no "click to reveal" slides.
9. **Footer:** `t.a.c x {Company}. {year}` for account decks; `t.a.c {deck name}. {year}` for generic ones (C-13). Add `· Confidential` for proposal review decks.

---

## A-D01 First meeting deck

### 1. ID and job
A-D01. Earn the second meeting: show we understand their stall, prove we have shipped this before, make the next step obvious.

### 2. Audience and use
CTO, VP Engineering, Chief AI Officer at a target account (`positioning/icp.md`, planned). Composition: `slide-db/decks/first-meeting.md` (10-14 slides, Raskin narrative). Presented live or screen-shared; PDF sent after.

### 3. Format
16:9, 1920 x 1080. 10-14 main slides plus appendix.

### 4. Intensity
Default 3, allowed 2-3. Clamp to 2 for manufacturing, fintech and health (`adaptation.md` 7), which switches the cover to S-01b and the agenda to S-02b.

### 5. Structure: module set

| Module | Template | Required | Typical position |
|--------|----------|----------|-----------------|
| Cover with account name | S-01 / S-01b | yes | 1 |
| Agenda | S-02 / S-02b | optional (only over 12 slides) | 2 |
| The shift (what is changing in their world) | S-05 Statement or S-11 Pattern hero | yes | early |
| The stall (why pilots do not reach production) | S-04 with DG-7 pilot-to-production diagram | yes | early |
| What good looks like (the promised land) | S-05 or S-10 | yes | middle |
| How we get you there (three pillars) | S-07 | yes | middle |
| Their context (personalised) | S-04 with DG-3 system context | recommended | middle |
| Proof, x2 (most relevant clients) | S-08 | yes, 2 | after pillars |
| How we engage | S-09 Process | yes | late |
| Next step | S-05 Statement with one concrete ask | yes | before closing |
| Closing with contact | S-12 | yes | last |
| Appendix: architecture, team, eval approach | S-04 with DG-1, S-07, S-09 | optional | after closing |

### 6. Density and word budget
About 40 words body per slide; one diagram per slide; max 2 stat tiles on a case study slide.

### 7. Content sources
Composition file; `positioning/` (narrative, one-liner); `proof/case-studies/` and `slide-db/case-study-slides/`; `slide-db/methodology/`; `slide-db/pricing/engagement-models.md` (engagement only, never prices).

### 8. Adaptation notes
| Persona | Change |
|---------|--------|
| `cto` | Add the architecture appendix; the "their context" diagram at Level 2-3; real screens in proof slides |
| `vp-eng` | Make "how we engage" a 6-week plan (DG-5); add a team model slide (DG-8) |
| `cao` | Add an eval and governance slide (DG-2 with Charcoal governance nodes); avoid hype words |
| `ceo` (pending key) | Main slides at Level 1; outcomes on every proof slide; all depth in the appendix |
Mixed audiences: design for the most senior person, depth in appendix (`adaptation.md` 6.1).

### 9. Production
Slide master (T3.1). Recipe: `recipes/first-meeting-deck.md` (bound in T3.5). PDF per rule 8.

### 10. Checklist
- [ ] Account name spelled and cased correctly on the cover
- [ ] The stall is described in their words where we have them
- [ ] Proof chosen for their sector or stall; every number sourced
- [ ] No prices; no logo wall; no service catalogue
- [ ] One concrete next step
- [ ] Intensity clamp applied for the vertical

### 11. Anti-patterns
Opening with "About us" and the team; 20 slides of capabilities; logos of every client; a slide per technology; ending on "Questions?" instead of a next step.

### 12. Examples
None yet.

---

## A-D02 Discovery recap deck

### 1. ID and job
A-D02. Play back what we heard so precisely that the buyer forwards it internally, and set up the proposal.

### 2. Audience and use
The people from the discovery call plus whoever they forward it to. Composition: `slide-db/decks/discovery-recap.md`. Often sent as PDF rather than presented.

### 3. Format
16:9, 1920 x 1080. 6-10 slides.

### 4. Intensity
2.

### 5. Structure: module set

| Module | Template | Required |
|--------|----------|----------|
| Cover (S-01b) | S-01b | yes |
| What we heard: goals, constraints, success criteria | S-04 or C-10 table | yes |
| Current state | S-04 with DG-3 or DG-4 "today" panel | yes |
| What we would explore | S-04 with DG-2 or DG-4 "with us" panel | yes |
| Open questions and assumptions | C-10 table | yes |
| Proposed next steps and dates | S-09 | yes |
| Closing | S-12 | yes |

### 6. Density and word budget
Up to 50 words per slide is acceptable here because it is often read, not presented; still one idea per slide.

### 7. Content sources
Discovery notes in `pitches/in-flight/<opportunity>/`; template `pitches/templates/discovery-recap-template.md`.

### 8. Adaptation notes
Use the buyer's exact phrases in "what we heard" (quote marks). Procurement never receives this deck.

### 9. Production
Slide master; PDF is the primary output.

### 10. Checklist
- [ ] Every "what we heard" point traceable to discovery notes
- [ ] Assumptions explicit
- [ ] Dates in unambiguous format (`15 January 2027`)

### 11. Anti-patterns
Turning the recap into a pitch; generic pain points not heard in the call.

### 12. Examples
None yet.

---

## A-D03 Proposal review deck

### 1. ID and job
A-D03. Walk the buying group through scope, plan, team and price, and get to a decision.

### 2. Audience and use
Buying group including finance; procurement may join. Composition: `slide-db/decks/proposal-review.md` (6-8 slides, includes pricing). Always paired with the written proposal (A-P01), which is the binding document.

### 3. Format
16:9, 1920 x 1080. 6-8 main slides.

### 4. Intensity
2. No Core Flow Hero beyond the cover, no full-bleed Forest Green content slides, no display caps.

### 5. Structure: module set

| Module | Template | Required |
|--------|----------|----------|
| Cover (S-01b), "Confidential" in footer | S-01b | yes |
| The problem we are solving (their words) | S-05 | yes |
| Scope and approach | S-04 with DG-2 or DG-1 (Level 2) | yes |
| Plan and milestones | S-09 or DG-5 | yes |
| Team and roles | DG-8 or S-07 with headshots | yes |
| Commercials | Pricing slide (below) | yes |
| Risks, assumptions, what we need from you | C-10 table | yes |
| Decision and next steps | S-05 + S-09 | yes |

**Pricing slide:** white background, C-10 table with 1-3 options as columns (scope, team, duration, price, what is included). Prices in Geist 600, right-aligned, currency per geo (`adaptation.md` 8). Assumptions as footnotes (Manrope, 16 px allowed for footnotes only). No stat tiles, no decoration, no discount theatrics (struck-through prices). Price numbers come from the proposal (A-P01), never retyped.

### 6. Density and word budget
About 40 words body per slide; pricing slide limited by the table, max 6 rows.

### 7. Content sources
Proposal in `pitches/in-flight/<opportunity>/`; `slide-db/pricing/`; pricing rules in `playbooks/pricing.md` (planned).

### 8. Adaptation notes
Finance in the room: add a one-line total cost and payment schedule row. Procurement in the room: keep, but send them the A-P documents separately.

### 9. Production
Slide master. PDF watermarked or footed "Confidential".

### 10. Checklist
- [ ] Prices identical to the written proposal
- [ ] Currency and number format per buyer geo
- [ ] Assumptions and exclusions visible
- [ ] Confidential footer

### 11. Anti-patterns
Pricing buried in the appendix; prices on a dark slide with decoration; options that differ only in price.

### 12. Examples
None yet.

---

## A-D09 Atomic slides

### 1. ID and job
A-D09. The reusable building blocks in `slide-db/` that decks are composed from.

### 2. Audience and use
Composers of decks (people and recipes). Rule from `slide-db/README.md`: never edit a slide inside a deck; edit the atom and recompose.

### 3. Format
One slide, 16:9, 1920 x 1080.

### 4. Intensity
Built at intensity 2 by default so it works in every deck; an intensity 3 alternative (for example S-11 instead of S-05) may exist as a separate atom.

### 5. Structure
Each atom's markdown file has the standard frontmatter plus `artifact: A-D09`, `template: S-xx`, and optional `persona:` if it is a persona variant. Body: title (the point), body copy, visual description or path, speaker notes, sources.

### 6. Density and word budget
About 40 words body.

### 7. Content sources
Each atom pulls from one truth file; the atom names it in Sources.

### 8. Adaptation notes
Persona variants are separate atoms with `persona:` set, not edits inside decks.

### 9. Production
Built on the slide master; exported image or slide link recorded in the atom file.

### 10. Checklist
- [ ] One template ID; one idea; one source
- [ ] Works in any deck (no deck-specific references)

### 11. Anti-patterns
Atoms that only make sense in one deck; multiple ideas in one atom.

### 12. Examples
None yet.

---

## Other decks

- **A-D04 Partner pitch** and **A-D08 niha deck:** P1, specified in T4.5 (A-D08 after decision D-01).
- **A-D05 Keynote, A-D06 Investor update, A-D07 QBR:** P2, specified in T5.1.
