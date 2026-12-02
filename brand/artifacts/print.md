---
title: Print artifact specs
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, artifacts, print, booklet, one-pager, business-card]
---

# Print Artifact Specs

Single source for the **physical spec** of every print piece (format, pages, binding, paper, finish) and its word budget, intensity, structure and checks. Follows the standard structure in `README.md`.

Linked, not repeated:

- **Layout and grid:** `brand/foundation/layout-patterns.md` section 3
- **Export settings, file sizes, file names:** `brand/foundation/print-and-production.md` section 1
- **Print colour, type minimums, images, preflight:** `brand/foundation/print-and-production.md` sections 2-6
- **Content, page order, quantities and how it is used:** the composition file named under each artifact

## Rules for every print piece

1. **Print is gated on the truth layer:** nothing goes to a printer until `positioning/one-liner.md` is `status: live` and every claim on the piece traces to `proof/` (`slide-db/decks/mini-booklet.md`, `playbooks/event-attendance.md`).
2. **Gate C** (brand owner approval) and the **preflight checklist** in `print-and-production.md` section 6 for every print run.
3. **Hard proof** for the first run of any new piece or new paper; record the approved proof in the job notes.
4. **QR codes** are per event and per piece (`brand/artifacts/web.md` A-W01, section 9), vector, tested on two phones.
5. **Reprint rule:** before reprinting, re-check that positioning, proof, contact details (`brand/boilerplates.md`) and the event URL are still current. Old stock with outdated content is recycled, not handed out.

---

## A-R01 Mini booklet

### 1. ID and job
A-R01. Leave-behind that survives the flight home and gives the follow-up email context.

### 2. Audience and use
Composition file: `slide-db/decks/mini-booklet.md` (audience, use, quantity, page order, delivery). Handed over after a real conversation, never fanned out on a table.

### 3. Format

| Property | Value |
|----------|-------|
| Size | A6, 105 x 148 mm, or square 120 x 120 mm |
| Pages | 8-12, saddle-stitched. **Page count must be a multiple of 4 (8 or 12).** |
| Inner stock | 170 gsm uncoated |
| Cover stock | 300 gsm |
| Colour | Brand palette; page backgrounds per `layout-patterns.md` 3.1 |
| Files | Print + screen export, per `print-and-production.md` section 1 |

Page count resolved 2026-11-15: the Bengaluru edition is 8 pages (`slide-db/decks/mini-booklet.md`).

### 4. Intensity
3 on the covers; 2-3 on inner pages. Proof pages at 2 (evidence, not decoration).

### 5. Structure
Spreads, dark rhythm, one brand moment per page and folio rules: `layout-patterns.md` 3.1 (reference edition table). Inside front cover keeps the handwriting line clear. Page order: composition file.

### 6. Density and word budget
About **60-90 words per page**, one idea per page. Body 9 / 12.5 pt (`design-tokens.md` 4.4); never below 8.5 pt.

### 7. Content sources
Composition file lists the source atom per page (`positioning/`, `content/pov/`, `proof/mini-case-studies/`, `slide-db/`). Contact block and QR target: `brand/boilerplates.md`, A-W01.

### 8. Adaptation notes
- One edition for all personas (it is generic by design); per-account tailoring is the one-pager's job (A-R02).
- Geo: A6 everywhere (no Letter equivalent needed). Language: English; a German edition only if D-04 decides so.

### 9. Production
Template: **to be rebuilt on the 2026-12 identity** (task T8.2 in `brand/design-system-plan.md`). The 2026-11 generator is archived at `brand/_archive/2026-11-previous-identity/templates/html-print/render_print.py`; its data handling (DRAFT guard, `brand/data/` references, QR via segno) is the model for the rebuild. Previous spec: (HTML, 8 pages, 3 mm bleed, spine-aware margins; print + screen files). Short-notice digital print may substitute matte for uncoated inner stock with Gate C approval.

### 10. Checklist
- [ ] Page count is 8 or 12
- [ ] Every page traces to its source atom; one-liner is live
- [ ] Inside-cover handwriting area clear
- [ ] Inner margin 8 mm on the spine side
- [ ] QR is the booklet-specific variant of the event URL
- [ ] Preflight and hard proof done

### 11. Anti-patterns
A shrunken company deck; more than 90 words on a page; service catalogue pages; generic homepage QR.

### 12. Examples
None yet.

---

## A-R02 One-pager

### 1. ID and job
A-R02. Per-account leave-behind that says what we would do for them; gets photographed and forwarded internally.

### 2. Audience and use
Composition file: `pitches/templates/one-pager-template.md` (when to use, template blocks, personalisation checklist). Copy into `pitches/in-flight/<account-slug>/` and edit the copy.

### 3. Format

| Property | Value |
|----------|-------|
| Size | A4 (`eu`, `uk`, `in`) or US Letter (`us`). Match the buyer's geo |
| Sides | 2 |
| Stock | 160 gsm |
| Colour | Brand palette; must still read in greyscale (`layout-patterns.md` 3.2) |
| Files | Print + screen export, per `print-and-production.md` section 1 |

### 4. Intensity
Default 2, allowed 2-3. Stays at 2 when it must survive a greyscale photocopier (almost always).

### 5. Structure
Side 1 (their problem) and side 2 (what we would do): `layout-patterns.md` 3.2. Blocks and their word limits: composition file.

### 6. Density and word budget
Per block, as set in the composition file (header, 3 x 15-word bullets, about 60 + 80 words, 3-row plan, 2 lines, 1 line). Body at `print.body` 10 pt; if it does not fit, cut words, never shrink type.

### 7. Content sources
Composition file template; `proof/case-studies/`; `content/pov/`; `slide-db/methodology/`; `slide-db/pricing/engagement-models.md` (no prices); contact block from `brand/boilerplates.md`.

### 8. Adaptation notes
Per `brand/adaptation.md`: persona decides whether the 6-week plan (VP Eng) or the architecture sketch (CTO, Level 1-2 on paper) carries side 2; vertical decides the case study. Geo decides paper size and number formats.

### 9. Production
Template in Canva, Docs or HTML (T3.2 / T3.3 / T3.4); HTML is preferred for recipe-generated one-pagers (`recipes/one-pager-for-account.md`, T3.5). Can be printed at the hotel on an office printer: design for that (no full-bleed reliance on side 1 edges beyond the header band; test on a desktop printer).

### 10. Checklist
- [ ] Composition file's personalisation checklist passed
- [ ] Greyscale test print reads
- [ ] Prints acceptably on a non-bleed office printer (header band may show a white edge; nothing important near the edge)
- [ ] Paper size matches the buyer's geo

### 11. Anti-patterns
Yesterday's one-pager with the logo swapped; a capabilities list; a price.

### 12. Examples
None yet.

---

## A-R03 Business card

### 1. ID and job
A-R03. The only piece we hand out freely; its QR makes event conversations attributable.

### 2. Audience and use
Composition file: `playbooks/event-attendance.md` Phase 2 (what goes on it, quantity, QR rules).

### 3. Format

| Property | Value |
|----------|-------|
| Size | 85 x 55 mm (`eu`, `uk`) or 3.5 x 2 in, 88.9 x 50.8 mm (`us`, `in`: the local standard size in India). Match the geo you are in |
| Stock | 400-600 gsm, matte or soft-touch laminate |
| Finish | Matte or velvet (soft-touch) lamination. Premium runs: spot UV or foil on the logomark or the Core Flow pattern lines, never on text (N-22) |
| Colour | Front Pine Green, back Pure White (VIG business card; `layout-patterns.md` 3.1) |
| Files | Print file per `print-and-production.md` section 1 |

### 4. Intensity
3 (it is the most-handled brand object). Intensity 2 variant: drop the pattern on the front, keep the layout.

### 5. Structure
Front and back layout: `layout-patterns.md` 3.1, following the VIG card (`brand/elements/applications/business-cards.md`). Front: white horizontal logotype with tagline, Core Arches at 30%. Back: name, role, labelled contact lines, address block, full-colour logomark, Forest Green / Mint Green edge strip. A QR, if wanted, sits on the back in a Bracket Frame (`[Repo]`, not in the VIG).

### 6. Density and word budget
Front: name, role, email, phone. Back: one line (max 8 words), QR, URL.

### 7. Content sources
Name, role, contact details: `brand/boilerplates.md`. Card line: `positioning/one-liner.md`. QR target: A-W01 or the person's booking link.

### 8. Adaptation notes
Geo sets size (EU or US). One design for all audiences.

### 9. Production
Template: **to be rebuilt on the 2026-12 identity** (task T8.2 in `brand/design-system-plan.md`). The 2026-11 generator is archived at `brand/_archive/2026-11-previous-identity/templates/html-print/render_print.py`; its data handling (DRAFT guard, `brand/data/` references, QR via segno) is the model for the rebuild. Previous spec: (HTML, 3 mm bleed, front and back). Event cards are printed per event, so the QR carries that event's URL with `utm_source=card` (`playbooks/event-attendance.md`: never a generic homepage QR). For everyday non-event use, a separate card run may point to the person's booking link.

### 10. Checklist
- [ ] Logomark at least 10 mm wide; clearspace respected
- [ ] Text not below 6.5 pt; white text not below 7 pt on Pine Green
- [ ] Phone in international format; email correct (`boilerplates.md`)
- [ ] QR tested on two phones; finish only on the mark

### 11. Anti-patterns
Social icon walls; multiple phone numbers; a list of services; QR to the homepage.

### 12. Examples
None yet.

---

## A-R07 Event one-pager (framework + niha)

### 1. ID and job
A-R07. Generic two-sided leave-behind for events: explains how we build (front) and what niha is (back) to people who showed interest. Middle tier between card and booklet.

### 2. Audience and use
Composition file: `slide-db/decks/event-one-pager.md`. Not a replacement for the per-account one-pager (A-R02).

### 3. Format

| Property | Value |
|----------|-------|
| Size | A4 (`eu`, `uk`, `in`) or US Letter (`us`) |
| Sides | 2 |
| Stock | 170 gsm matte art paper (160-200 gsm acceptable) |
| Files | Print + screen export, per `print-and-production.md` section 1 |

### 4. Intensity
3 (awareness at events), with calm, readable bodies. One graphic brand moment per side.

### 5. Structure
Same gestures as the card and booklet, so the three pieces read as one family.

- **Front (how we build):** Pine Green header band (90 mm + bleed) with the white horizontal logotype, eyebrow and framework tagline (Geist Bold 23 pt, white, 112 mm wide); **Core Arches in Soft Mint at 30%, hanging from the header's top-right corner** and leaving through the top and right bleed. Body on white in two columns: lead paragraph (Geist 500 10 pt, Charcoal) and the five-layer **hub diagram** (monochrome per `diagrams.md`); the seven steps with the **AI-step accent** (C-09, Mint Green markers). Principles as six Soft Mint cards with Bullet graphic elements. Pine Green footer: contact, footprint line, booking QR in a white tile.
- **Back (niha):** Pine Green header band (84 mm + bleed): eyebrow, Soft Mint display caps (31 pt), niha line. Body on white: four layer cards with Charcoal outline icons on Soft Mint discs; the one-gate flow as five numbered boxes (Number Holder elements), the final "sealed in the log" box in solid Pine Green; guardrail chips (Soft Mint pills); data-control checks. Close: "Join the niha waitlist" (Geist Bold 20 pt) and the **waitlist QR (24 mm) in a Bracket Frame**. niha's own brand treatment is pending decision D-01.
- `[Repo]` 2026-12-02: rebuilt in words on the new identity; the 2026-11 print file and generator are archived. Re-render and re-check before the next print run.

### 6. Density and word budget
About 250 words per side. Body 10 pt, card text 9-9.5 pt, nothing below 8.5 pt except labels.

### 7. Content sources
`slide-db/methodology/ai-native-product-engineering.md`, `slide-db/product/niha-overview.md`, `brand/boilerplates.md`.

### 8. Adaptation notes
Generic by design. For a named account, use A-R02 instead.

### 9. Production
Template: to be rebuilt (T8.2); the 2026-11 `onepager` part of the archived generator is the model. Two QR codes: booking (front), niha waitlist (back), each with its own tracking.

### 10. Checklist
- [ ] No client detail from the framework guide; no outcome claims
- [ ] niha in future tense; no compliance names, no vendor logos
- [ ] Both QR codes scan and carry tracking
- [ ] Prints acceptably double-sided on 170 gsm

### 11. Anti-patterns
A service catalogue; technology logo walls; presenting niha as available today.

### 12. Examples
Bengaluru expo edition (`channels/events/2026-11-17-bengaluru-tech-summit/`).

---

## A-R06 Tri-fold brochure

### 1. ID and job
A-R06. A folded leave-behind that tells the whole story in one object: who we are, the problem, how we build (AI-native), niha, how we start, who to call. Successor to the legacy Canva tri-fold. Re-enabled 2026-11-15 by Jay for BTS 2026 (it was excluded in favour of A-R01).

### 2. Audience and use
Composition file: `slide-db/decks/brochure.md`. Same tier as A-R07: handed over after real interest, never fanned out.

### 3. Format

| Property | Value |
|----------|-------|
| Size | A4 landscape flat (297 x 210 mm), roll fold (letter fold) to 100 x 210 mm. US: Letter landscape (not built yet) |
| Panels | Outside [flap 97 / back 100 / cover 100]; inside [left 100 / centre 100 / right 97]. The flap is 3 mm narrower so it tucks in |
| Stock | 170 gsm matte art paper, creased before folding (scored above 150 gsm) |
| Files | Print + screen export, per `print-and-production.md` section 1 |

### 4. Intensity
3 on the cover and the niha panel; calm, readable bodies elsewhere.

### 5. Structure
Grid and panel map: `layout-patterns.md` 3.6. One brand moment per panel, no pattern crosses a fold: cover Core Flow Hero (Soft Mint 30% on Pine Green, leaving through the right and bottom trim), back Core Arches rising from the bottom trim with the QR in a Bracket Frame, inside-left Mint Green numerals on Pine Green, flap typographic highlight (one Forest Green word), centre layer hub and actor steps, right panel (niha) Badge Seal "coming soon".

### 6. Density and word budget
About 100-140 words per panel. Body 9 pt (8.5 pt minimum for step and card text).

### 7. Content sources
Composition file lists the atom per panel.

### 8. Adaptation notes
Generic by design. For a named account use A-R02.

### 9. Production
Template: to be rebuilt (T8.2); the 2026-11 `brochure` part of the archived generator is the model. Two QR codes: contact (back), niha waitlist (inside right, `utm_source=brochure`).

### 10. Checklist
- [ ] Fold test on a home print: cover lands on the right panel, flap tucks in without buckling
- [ ] No text or pattern within 3 mm of a fold line
- [ ] Both QR codes scan and carry tracking where applicable
- [ ] No client detail from the framework guide; niha in future tense

### 11. Anti-patterns
The legacy layout: six service lines, a city photo, "why choose us" icons; any price.

### 12. Examples
Bengaluru expo edition (`channels/events/2026-11-17-bengaluru-tech-summit/`).

---

## Other print artifacts

- **A-R04 Hosted dinner kit:** P1 (T4.5).
- **A-R05 Booth signage:** excluded while booths are on the KILL list.
