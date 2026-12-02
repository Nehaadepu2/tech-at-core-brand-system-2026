---
title: Adaptation rules (design by persona, stage, vertical, geo, channel)
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, adaptation, intensity, persona, vertical, stage, geo, design-brief]
---

# Adaptation Rules

How an artifact's design changes for **who** it is for (persona), **where they are in the sale** (stage), **their sector** (vertical), **their region and language** (geo, lang) and **where it will be seen** (channel). The point: two people designing for the same brief should land in the same place. Tailoring is a rule, not a taste.

**This file decides design treatment only.** What we *say* to each persona or sector lives in `positioning/personas/`, `positioning/verticals/` and `positioning/messaging-matrix.md` (planned). Exact values come from `brand/foundation/design-tokens.md`; what each deliverable looks like by default comes from `brand/artifacts/`.

Model agreed 2026-11-15 (decision D-M5 in `brand/design-system-plan.md`).

---

## 1. How to use it

1. **Fill the design brief** in the artifact's frontmatter (`conventions.md`): `artifact`, `persona`, `vertical`, `stage`, `geo`, `lang`, `format`, `template`, and the resulting `intensity`.
2. **Work out intensity** with the resolution order in section 2.
3. **Check what is allowed** at that intensity in the element matrix (section 4).
4. **Apply the persona profile** (section 6) for content modules and density.
5. **Apply vertical and geo** adjustments (sections 7-8).
6. **Respect channel limits** (section 9). They always win.
7. Record the result: set `intensity:` in frontmatter. If you went outside a rule, record an `exception:` (section 18 of the plan) with Gate C approval.

---

## 2. Resolution order

Each step can only move within the range the step before it allows.

| Step | Input | What it sets |
|------|-------|--------------|
| 1 | **Artifact** (`artifact:`) | Base design and the **allowed intensity range** (section 5, or the family spec once written) |
| 2 | **Stage** (`stage:`) | Default intensity within that range (section 3.2) |
| 3 | **Persona** (`persona:`) | Content modules, density, detail level of diagrams (section 6) |
| 4 | **Vertical** (`vertical:`) | Intensity nudge (usually down) and imagery (section 7) |
| 5 | **Geo / lang** (`geo:`, `lang:`) | Paper size, number/date/currency formats, language, legal entity (section 8) |
| 6 | **Channel** | Hard technical limits: size, file weight, minimum text, crops (section 9) |

**Clamp rule:** after steps 2-4, clamp intensity to the artifact's allowed range. Example: stage says 3, vertical says -1, so 2; the artifact allows 2-3, so 2 stands. If stage says 1 but the artifact allows 2-3, use 2.

---

## 3. Intensity

### 3.1 The four levels

| Level | Name | Feels like | Typical use |
|-------|------|-----------|-------------|
| **1** | Sober | A well-set legal or technical document. Calm, plain, trustworthy. | MSA, NDA, DPA, DPIA, security and SOC 2 questionnaires, RFP responses, procurement packs, invoices |
| **2** | Professional | A confident consulting document. Branded, clear, evidence-led. | Proposals, SOWs, discovery recaps, case studies, proposal review deck, one-pager |
| **3** | Expressive | The brand at full voice. Memorable, bold, still precise. | First meeting deck, keynote, mini booklet, LinkedIn, event landing page, event materials |
| **4** | Playful | The human, warm side of the brand. | Culture, hiring, community, team celebration posts |

### 3.2 Default by stage

| Stage | Default | Why |
|-------|---------|-----|
| `awareness` | 3 | Needs to stop the scroll and be remembered |
| `consideration` | 2-3 (start at 3 for first meetings, 2 once proof dominates) | Clarity and proof start to outweigh impact |
| `decision` | 1-2 (2 for proposals, 1 for anything legal, security or procurement) | Gets forwarded internally; procurement and legal read it |

No stage (internal, culture, hiring): use the artifact's default.

---

## 4. Element matrix: what is allowed at each level

`yes` allowed, `limited` allowed with the stated limit, `no` not allowed. Component IDs from `brand/foundation/component-specifications.md`.

### 4.1 Colour and surfaces

| Element | 1 Sober | 2 Professional | 3 Expressive | 4 Playful |
|---------|---------|----------------|--------------|-----------|
| White pages | yes (default) | yes (inner document pages) | yes | yes |
| Soft Mint / Warm Off-White backgrounds | no | yes | yes | yes |
| Charcoal headings and body, Pine Green headings | yes | yes | yes | yes |
| Soft Mint zebra rows, Graphite Grey 40% rules | yes | yes | yes | yes |
| Dark Pine Green or Charcoal pages / slides | no | limited: cover, closing, and at most 1 in 3 slides | yes, at most 2 in a row | yes |
| Full-bleed Forest Green page (closing, social, brand field) | no | limited: closing slide only | yes | yes |
| Forest Green as display accent (two-tone headline, numbers) | no | limited: covers and one key figure per page | yes | yes |
| Mint Green accents (tags, numbers on dark, strips) | no | limited: one per page | yes | yes |
| Must read in black and white | **required** | required for one-pagers and documents | no | no |

### 4.2 Typography

| Element | 1 | 2 | 3 | 4 |
|---------|---|---|---|---|
| Geist headings, Manrope body | yes (Arial fallback acceptable in editable Word files sent to legal) | yes | yes | yes |
| Display type (`type.display`, `slide.mega`) | no | limited: covers only | yes | yes |
| Section numbers (`slide.section-number`) | no | no | yes (dividers S-03) | yes |
| Uppercase two-tone display headlines | no | no | yes | yes |

### 4.3 Components

| Component | 1 | 2 | 3 | 4 |
|-----------|---|---|---|---|
| C-01 Logo lockup | yes, small, header or cover only | yes | yes | yes |
| C-02 Eyebrow label | yes | yes | yes | yes |
| C-03 Title block | yes | yes | yes | yes |
| C-04 Stat tile | no (use a table row) | yes | yes | yes |
| C-05 Card | limited: bordered, white | yes | yes | yes |
| C-06 Pill / tag | no | limited: max 1 per page/slide | yes, max 2 | yes |
| C-07 Connector annotation | yes (Charcoal only) | yes | yes | yes |
| C-08 Icon | no (functional only, e.g. checkmarks in tables) | yes | yes | yes |
| C-09 Process steps | yes (no Mint Green markers) | yes | yes | yes |
| C-10 Table | yes | yes | yes | yes |
| C-11 Quote | no | yes | yes | yes |
| C-12 QR block | no | yes | yes | yes |
| C-13 Footer | yes | yes | yes | yes |
| C-14 Core Flow Ambient (10-15%) | no | limited: covers and section pages | yes | yes |
| C-14 Core Flow Hero | no | limited: document and deck cover only | yes, max 1 hero slide per deck plus cover | yes |
| C-14 Core Split / Core Arches / Core Corner | no | limited: max 1 per document | yes | yes (Arches default for culture) |
| C-15 Graphic elements (max 2 per layout) | no | limited: 1 per page (Bullet, Number Holder) | yes | yes |
| Patterns on Pine Green / Forest Green at 30% | no | limited: covers | yes | yes |
| C-16 Photo frame | no (except headshots in team sections) | yes | yes | yes |
| C-17 Client / partner logo row | no (references as a text list) | yes, monochrome | yes, monochrome | yes |

### 4.4 Imagery and graphics

| Element | 1 | 2 | 3 | 4 |
|---------|---|---|---|---|
| Diagrams (`brand/foundation/diagrams.md`) | yes, monochrome (Pine Green + white) | yes | yes | yes |
| Charts | yes, Pine Green + Graphite Grey only | yes | yes | yes |
| Product screenshots (`brand/foundation/imagery.md`) | limited: only when the document requires evidence | yes | yes | yes |
| Brand-atmosphere photography (VIG style) | no | limited: covers | yes | yes |
| Documentary photography | no | yes | yes | yes |
| Illustration | none exists in the 2026-12 VIG | | | |

---

## 5. Allowed intensity by artifact family

Interim, at family level. Each family spec in `brand/artifacts/` may narrow this for individual artifacts; when it does, the family spec wins.

| Family | IDs | Allowed range | Default |
|--------|-----|---------------|---------|
| Sales decks | A-D01 to A-D04, A-D09 | 2-3 | A-D01: 3. A-D02, A-D03: 2. A-D04: 3 |
| Keynote, investor, QBR | A-D05 to A-D07 | 2-3 | A-D05: 3. A-D06, A-D07: 2 |
| niha deck and demo | A-D08, A-V03 | pending D-01 | pending |
| Proposal, SOW, discovery recap, case study | A-P01 to A-P05 | 2 | 2 |
| Legal, security, RFP | A-P06 to A-P08 | 1 | 1 |
| Mini booklet | A-R01 | 2-3 | 3 |
| One-pager | A-R02 | 2-3 | 2 |
| Business card | A-R03 | 2-3 | 3 (it is the most-handled brand object; VIG design: Pine Green front with Core Arches, white back) |
| Event one-pager | A-R07 | 2-3 | 3 |
| Dinner kit | A-R04 | 2-3 | 3 |
| LinkedIn (company and Jay) | A-L01 to A-L05 | 2-3 | 3 |
| LinkedIn team posts | A-L06 | 2-3 | 3 |
| Hiring and culture | A-L07 | 3-4 | 4 (VIG hiring post) |
| Email signature | A-E01 | 1 | 1 |
| Newsletter, invitations | A-E02, A-E04 | 2-3 | 3 |
| Outbound email | A-E03 | plain text (no design) | n/a |
| Web | A-W01 to A-W03 | 2-3 | 3 |
| Long-form | A-F01 to A-F04 | 2-3 | 2 |
| Video and audio | A-V01, A-V02, A-V04 to A-V06 | 2-3 | 3 |

---

## 6. Persona profiles (design side)

Keys are the persona values valid in `conventions.md` today. Message, pains and objections per persona belong in `positioning/personas/` (not yet written); this table only says how the design serves them.

| Persona key | Who | Leads with | Density | Diagram detail (`diagrams.md`) | Must include | Avoid |
|-------------|-----|-----------|---------|-------------------------------|--------------|-------|
| `cto` | CTO, Head of Engineering | Architecture, real systems, how it runs in production | Medium-high | Level 3 (architecture) in body or appendix | Architecture diagram, real screens or code, production metrics from `proof/` | Marketing gloss, vague icons, stock images |
| `vp-eng` | VP Engineering, Engineering Director | Delivery model, team shape, timelines, quality bar | Medium | Level 2 (solution) | Process / timeline (C-09), team model, the 6-week plan | Abstract strategy slides |
| `cao` | Chief AI Officer, Head of AI | Evals, governance, risk, model choices | Medium | Level 2, with controls and human-in-the-loop shown | Eval results, controls/risk table (C-10), governance flow | Hype words, unqualified AI claims, glowing-brain imagery |
| `founder` | Founder / CEO of a scale-up | Speed, partnership, who does the work | Low-medium | Level 1-2 | Team photos, timeline, one proof that matches their stage | Enterprise process weight, long documents |
| `procurement` | Procurement, vendor management, legal reviewers | Compliance, terms, references | High, document-style | Level 1 if any | Intensity 1, certifications from `proof/certifications.md`, clear tables, contact block | Anything that looks like marketing |

**Pending persona keys** (used in `map.md` but not valid frontmatter values yet; naming to be settled by Jay, see the Phase 0 session log in the plan):

| Proposed key | Who | Leads with | Density | Diagram detail | Must include | Avoid |
|-------------|-----|-----------|---------|----------------|--------------|-------|
| `ceo` (pending) | Enterprise CEO, business unit head | Outcomes, cost, time to value | Low | Level 1 (overview) | One outcome number per slide (C-04), case study outcomes, technical detail in appendix | Technical depth on main slides |
| `head-of-product` (pending) | Head of Product | User outcomes, roadmap fit, speed to ship | Medium | Level 2 | Product screens, before/after flow | Infrastructure detail |

### 6.1 Mixed audiences

- **Design for the most senior decision maker in the room; put depth in the appendix.** A CTO + CEO meeting: CEO-level main slides, CTO-level architecture as appendix slides you can jump to.
- **Procurement is never mixed in.** If procurement is in the audience, send them a separate intensity 1 pack.
- **Unknown persona:** default to `vp-eng` density and Level 2 diagrams.

---

## 7. Vertical adjustments

Vertical keys from `conventions.md`. Sector messaging lives in `positioning/verticals/` (planned).

| Vertical | Intensity nudge | Imagery | Notes |
|----------|----------------|---------|-------|
| `manufacturing` (Bosch, Zeiss; mostly DACH) | -1, and max 2 for decision material | Real machines, factories, engineering precision. No futuristic renders. | Precision over flair. Expect German readers: offer DE versions for decision material, A4, metric, DE formats (section 8). |
| `media` (BMG, TLB) | 0 | Workflows, creative tools, catalogue and rights data | Can carry intensity 3 further into consideration. Still no illustration on sales material. |
| `b2b-saas` | 0 | Product screens | Speed and product focus. Match the buyer's geo for paper size. |
| `fintech` | -1 | Minimal, abstract; no money clichés | Compliance first. Decision material at 1-2. |
| `health` | -1 | Minimal, abstract; no patient imagery without consent | Compliance first. Decision material at 1-2. Extra care with redaction (`imagery.md`). |

No vertical set: no nudge.

---

## 8. Geo and language

| `geo` | Paper | Language | Currency | Date | Numbers | Time |
|-------|-------|----------|----------|------|---------|------|
| `eu` (DACH and continental) | A4 | `en`, or `de` for DACH | `1.000,50 €` (de) / `€1,000.50` (en) | `15.01.2027` (de) / `15 January 2027` (en) | `1.000,5` (de) / `1,000.5` (en) | 24-hour |
| `uk` | A4 | `en` (British spelling) | `£1,000.50` | `15/01/2027` or `15 January 2027` | `1,000.5` | 24-hour |
| `us` | US Letter | `en` (US spelling) | `$1,000.50` | `01/15/2027` or `January 15, 2027` | `1,000.5` | 12-hour |
| `in` | A4 | `en` | `₹1,00,000` (lakh grouping) | `15/01/2027` | `1,00,000` | 12-hour |

Rules:

- **Avoid ambiguous numeric dates** on anything cross-border: write `15 January 2027`.
- **German runs about 30% longer than English.** Every template and layout must survive 30% text expansion without shrinking type below the minimums.
- Legal entity, imprint and contact details follow the buyer's geo (`brand/boilerplates.md`).
- Language scope (which artifacts get German versions) is open decision D-04; full localisation rules come in `brand/foundation/localisation.md` (T4.3). Until then: English everywhere, and German only when the account owner explicitly asks for it.

---

## 9. Channel limits

Hard limits always win over everything above. Each limit is owned by its artifact spec or production file; the most common ones:

| Channel | Limit | Owner |
|---------|-------|-------|
| Projector / shared screen | Slide text min 20 px on 1920 x 1080 | `design-tokens.md` 4.3 |
| Print | Body min 8.5 pt, nothing below 6.5 pt | `design-tokens.md` 4.4 |
| LinkedIn image | Min text 32 px on 1080 wide | `design-tokens.md` 4.5 |
| Email signature | System fonts, max 600 px, logo at 45 px | `brand/artifacts/email.md` (A-E01) |
| Outbound email | Plain text | `brand/artifacts/README.md` (A-E03) |
| File weight | Per export matrix | `print-and-production.md` section 1 |

---

## 10. Worked examples

### 10.1 Bosch CTO, first meeting, DACH

| Brief field | Value |
|-------------|-------|
| artifact | A-D01 First meeting deck (allowed 2-3, default 3) |
| stage | consideration (default 2-3, first meeting starts at 3) |
| persona | `cto` |
| vertical | `manufacturing` (-1) |
| geo / lang | `eu` / `en` (DE handout on request) |
| **intensity** | 3 - 1 = **2** |

Design result:
- Cover: Pine Green with Core Flow Hero crop in Soft Mint 30% (allowed at 2 on cover). Title in `slide.h1`, sentence case (uppercase two-tone display headlines are level 3).
- Inner slides: white, at most 1 dark slide in 3. Light agenda (S-02 on white).
- CTO profile: one Level 3 architecture diagram of a comparable production system (redacted), Zeiss or Bosch-like manufacturing proof first, real screens.
- Stat tiles only with `proof/` sources. Appendix: deeper architecture, eval approach.
- Any handout: A4, `15 January 2027` dates.

### 10.2 Zeiss procurement, security pack, decision

| Brief field | Value |
|-------------|-------|
| artifact | A-P07 Security questionnaire answers (allowed 1) |
| stage | decision |
| persona | `procurement` |
| vertical | `manufacturing` |
| geo / lang | `eu` / `en` |
| **intensity** | **1** |

Design result:
- White pages, small full-colour logomark in the header, Charcoal headings and body, tables with Soft Mint zebra.
- No patterns, photos, icons, stat tiles or dark pages. Prints cleanly in black and white.
- Certifications and policies only from `proof/certifications.md`. Legal entity from `brand/boilerplates.md` (Germany).
- Delivered as PDF plus an editable Word version if requested (Arial fallback acceptable in the Word file).

### 10.3 LinkedIn carousel from a POV essay, awareness

| Brief field | Value |
|-------------|-------|
| artifact | A-L03 Document carousel (allowed 2-3, default 3) |
| stage | awareness (default 3) |
| persona | `cto` |
| vertical | none |
| geo / lang | n/a / `en` |
| **intensity** | **3** |

Design result:
- Cover page: Pine Green, two-tone display headline (Soft Mint + Mint Green). Closing page: single call to action, horizontal logotype.
- Content pages white or Soft Mint, one dark page per 3. One Level 2 diagram (CTO, but a phone screen cannot carry Level 3).
- Max 30 words per page, min text 32 px, alt text on the post.
- No illustration (none exists in the 2026-12 VIG).

### 10.4 BMG media one-pager at an expo, consideration

| Brief field | Value |
|-------------|-------|
| artifact | A-R02 One-pager (allowed 2-3, default 2) |
| stage | consideration |
| persona | `vp-eng` |
| vertical | `media` (0) |
| geo / lang | `eu` / `en` |
| **intensity** | **2** (consideration with proof-heavy content; media allows 3, but the one-pager must survive a greyscale copier) |

Design result:
- Layout per `layout-patterns.md` 3.4: Pine Green header band, white body, Soft Mint case study card with one stat tile.
- VP Eng profile: the 6-week plan table is the visual centre of side 2.
- Media proof first (BMG-relevant case study), chosen for relevance.
- Must pass the greyscale test.

---

## 11. Quick decision table

| If the artifact is... | Start at intensity | Never use |
|-----------------------|-------------------|-----------|
| Going to legal, procurement or security | 1 | Patterns, photos, dark pages, Mint Green |
| A proposal, SOW, case study, recap | 2 | Display caps inside, full-bleed Forest Green inside pages |
| A first meeting, keynote, booklet, post, landing page | 3 | More than one Hero per layout, more than two graphic elements |
| Culture, hiring, community | 4 | Anything implying a client claim |
| For DACH manufacturing, fintech or health | one level lower than above | Futuristic renders, clichés |
| For a phone screen | as above, but diagrams max Level 2 and text min 32 px | Dense tables |
