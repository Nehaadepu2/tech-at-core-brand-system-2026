---
title: Document artifact specs
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, artifacts, documents, proposal, sow, case-study]
---

# Document Artifact Specs

How proposals, SOWs, discovery recaps, case studies and (later) legal and security documents look and are produced. Follows the standard spec structure in `README.md`.

Linked, not repeated:

- **Document page layout** (margins, cover, inner pages, running footer, tables, Word styles): `brand/foundation/layout-patterns.md` section 4
- **Diagrams:** `brand/foundation/diagrams.md`
- **Intensity:** `brand/adaptation.md` (proposal family 2; legal, security, RFP 1)
- **Content and wording:** templates in `pitches/templates/` and `proof/case-studies/README.md`
- **Company facts, legal entity, contact blocks:** `brand/boilerplates.md`
- **Export:** `brand/foundation/print-and-production.md` section 1

---

## Rules for every document

1. **A4 for `eu`, `uk`, `in`; US Letter for `us`** (`adaptation.md` 8). Layouts are built for both; test the shorter Letter page.
2. **Cover page + white inner pages.** Inner pages print on office printers and get photocopied: they must read in greyscale.
3. **Headings as real heading styles** (Title, Heading 1, Heading 2 per `layout-patterns.md` 4) so the PDF is navigable and tagged.
4. **Running footer** with client, document, date and `n / N` (`layout-patterns.md` 4). Version and status in the footer of drafts: `Draft v0.3`.
5. **Every claim from `proof/`; every price from the commercial model in the opportunity folder;** legal entity and addresses from `brand/boilerplates.md`.
6. **Diagrams over paragraphs** for approach, architecture, plan and team (max one per page).
7. **File naming and export** per `brand/foundation/print-and-production.md` section 1.
8. **Editable versions** (Word) go only to people who need to redline; everyone else gets PDF.

---

## A-P01 Proposal

### 1. ID and job
A-P01. The document that gets signed off: shows we understood, what we will do, who does it, what it costs, and on what terms.

### 2. Audience and use
Economic buyer, technical buyer, finance; forwarded internally. Template: `pitches/templates/proposal-template.md` (planned); working copy in `pitches/in-flight/<opportunity>/`. Presented with A-D03.

### 3. Format
A4 / Letter portrait. Typical 8-14 pages.

### 4. Intensity
2.

### 5. Structure (page plan)

| Section | Layout | Notes |
|---------|--------|-------|
| Cover | Document cover (`layout-patterns.md` 4): Pine Green full page, white horizontal logotype, title in Soft Mint, `t.a.c x {Company}`, date, version | Core Flow Hero crop in Soft Mint at 30%, bleeding off the bottom-right (allowed on covers at 2) |
| 1 Executive summary | One page: problem (their words), outcome, approach in 3 bullets, investment and timeline in one line | The page most people read; must stand alone |
| 2 What we heard | Goals, constraints, success criteria as a table (C-10) | From the discovery recap |
| 3 Approach | One DG-2 or DG-1 diagram (Level 2) + short text | Level 3 architecture goes to an annex for CTOs |
| 4 Plan and milestones | DG-5 timeline + milestone table | Dates unambiguous |
| 5 Team | DG-8 or headshots (circle, 20 mm) with role and one line each | Headshots per `imagery.md` 2.4 |
| 6 Proof | 1-2 relevant case summaries, each with one stat tile (C-04) | From `proof/` |
| 7 Commercials | Pricing table (C-10): options as columns, assumptions and exclusions listed, payment schedule | No decoration; currency per geo |
| 8 Assumptions, risks, dependencies | Table | What we need from them |
| 9 Terms and acceptance | Reference to MSA / SOW; signature block | Legal entity from boilerplates |
| Annexes | Architecture (Level 3), detailed plan, CVs | Optional |

### 6. Density and word budget
Executive summary max 300 words. Body sections aim for one page each. Whole document under 14 pages before annexes.

### 7. Content sources
Discovery recap (A-P03), `positioning/`, `proof/`, `slide-db/pricing/`, `playbooks/pricing.md` (planned), `brand/boilerplates.md`.

### 8. Adaptation notes
| Persona / context | Change |
|-------------------|--------|
| `cto` in the buying group | Add the Level 3 architecture annex |
| `cao` | Add an evals, governance and risk section (DG-2 with Charcoal governance nodes) |
| Finance-led | Commercials before Approach; add total cost of ownership row |
| `manufacturing` / DACH | German version on request (D-04); A4; DE number formats |

### 9. Production
Word template (T3.3; Microsoft 365, decision D-M11), exported to PDF. Recipe: `recipes/proposal-draft.md` (T3.5).

### 10. Checklist
- [ ] Executive summary stands alone on one page
- [ ] Prices match the commercial model and A-D03 exactly
- [ ] Legal entity, addresses, signature names correct for the geo
- [ ] All claims sourced; case studies relevant
- [ ] Draft markers removed from the final; file named per rule 7

### 11. Anti-patterns
Ten pages about us before their problem; a capabilities catalogue; generic team bios; prices without assumptions; decorative patterns on inner pages.

### 12. Examples
None yet.

---

## A-P02 SOW

### 1. ID and job
A-P02. The contractual scope: deliverables, acceptance criteria, timeline, roles, fees. Precision over persuasion.

### 2. Audience and use
Buyer, procurement, legal. Template: `pitches/templates/sow-template.md` (planned). Usually follows a signed or agreed proposal and sits under an MSA.

### 3. Format
A4 / Letter portrait. Numbered clauses.

### 4. Intensity
2 on the cover only; inner pages follow intensity 1 rules (no patterns, no photos, no icons, no stat tiles).

### 5. Structure
Cover (simplified: logo, title, parties, date, version) → 1 Background → 2 Scope and deliverables (table: deliverable, description, acceptance criteria) → 3 Out of scope → 4 Timeline and milestones (table) → 5 Roles and responsibilities (table, both parties) → 6 Fees and payment → 7 Assumptions and dependencies → 8 Change control (refers to the change order template) → 9 Signatures.

### 6. Density and word budget
As long as needed for precision; no marketing copy.

### 7. Content sources
Agreed proposal; MSA; `brand/boilerplates.md` for parties.

### 8. Adaptation notes
Language and legal entity per geo; German-language SOWs only via the localisation workflow (T4.3).

### 9. Production
Word template (T3.3); editable version for redlining with tracked changes.

### 10. Checklist
- [ ] Every deliverable has acceptance criteria
- [ ] Clause numbering intact after edits
- [ ] Parties and entities from boilerplates

### 11. Anti-patterns
Copying proposal sales language into contractual clauses.

### 12. Examples
None yet.

---

## A-P03 Discovery recap document

### 1. ID and job
A-P03. The written version of the discovery playback (the deck version is A-D02); short enough to read in five minutes.

### 2. Audience and use
Discovery participants and their colleagues. Template: `pitches/templates/discovery-recap-template.md` (planned).

### 3. Format
A4 / Letter portrait, 2-3 pages. Or a well-formatted email body for small opportunities (`email.md`).

### 4. Intensity
2, light: small header band instead of a full cover.

### 5. Structure
Header band (Pine Green, 30 mm: `t.a.c x {Company}`, "Discovery recap", date) → What we heard (goals, constraints, success criteria) → Current state (optional DG-3 / DG-4) → What we would explore → Open questions → Next steps with dates.

### 6. Density and word budget
Max 900 words.

### 7. Content sources
Discovery notes in the opportunity folder.

### 8. Adaptation notes
Use the buyer's phrases in quote marks.

### 9. Production
Docs template (T3.3).

### 10. Checklist
- [ ] Every point traceable to notes
- [ ] Next steps have owners and dates

### 11. Anti-patterns
Pitching inside the recap.

### 12. Examples
None yet.

---

## A-P04 Case study, 2-page

### 1. ID and job
A-P04. Proof a buyer can forward: problem, what we built, result, in two pages.

### 2. Audience and use
Prospects at consideration and decision stage; procurement asks for these by name (`playbooks/event-attendance.md`). Content: `proof/case-studies/<client-slug>.md` (structure in `proof/case-studies/README.md`). Only published with the approval status in that file.

### 3. Format
A4 / Letter portrait, exactly 2 pages (one sheet, double-sided when printed).

### 4. Intensity
2.

### 5. Structure

**Page 1**
```
 ┌───────────────────────────────────────────┐
 │ PINE GREEN BAND (60 mm)                    │
 │ CASE STUDY · {SECTOR}          [logo]      │  eyebrow Soft Mint
 │ {Outcome headline, not the client name}    │  print.display scaled, white
 ├──────────────────────────────┬────────────┤
 │ The challenge (~100 words)   │ AT A GLANCE│  sidebar on Soft Mint:
 │                              │ Client     │  client (if permitted), industry,
 │ What we built (~150 words)   │ Industry   │  size, duration, team, stack
 │ + one diagram DG-2 / DG-4    │ Duration   │  (text, not logos)
 │                              │ Team       │
 │                              │ Stack      │
 └──────────────────────────────┴────────────┘
```

**Page 2**
```
 ┌───────────────────────────────────────────┐
 │ RESULTS: 2-3 stat tiles (C-04) in a row     │
 │ How it works / approach (~120 words)        │
 │ Quote (C-11), only with permission          │
 │ What made it work: 3 short points           │
 ├───────────────────────────────────────────┤
 │ Footer band: "Facing something similar?"    │  Pine Green band, contact block
 │ contact block + QR to booking               │  from boilerplates
 └───────────────────────────────────────────┘
```

Mapping from the case study file: one-line summary → headline; client + context → sidebar; problem → challenge; what we did → what we built + approach; result → stat tiles; quote → C-11; approval status → not printed, but must say approved.

### 6. Density and word budget
About 450-550 words total. Max 3 stat tiles, 1 diagram, 1 quote.

### 7. Content sources
`proof/case-studies/`, `proof/metrics.md`, `proof/testimonials.md`, `proof/logos.md` (whether the client can be named; otherwise "a global music company" style descriptors).

### 8. Adaptation notes
Pick the case study by relevance (`pitches/templates/one-pager-template.md` guidance). CTO audiences: diagram at Level 2 with stack names in the sidebar. Unnamed clients: no logo, no screenshots that identify them.

### 9. Production
Docs or Canva template (T3.2 / T3.3) or HTML (T3.4). Screen PDF for email; print file only for events. Export and naming per `print-and-production.md` section 1.

### 10. Checklist
- [ ] Approval status in the source file is approved
- [ ] Client named only if permitted; logo only if permitted
- [ ] Every stat in `proof/metrics.md`; quote permission recorded
- [ ] Exactly two pages; diagram redacted (`diagrams.md` 7)

### 11. Anti-patterns
Headline is the client name; results without numbers or with unapproved numbers; a list of technologies as the story; stock photos.

### 12. Examples
None yet.

---

## Sober documents (A-P06 to A-P08, P1)

Full specs in T4.5. Until then, legal (MSA, NDA, DPA, DPIA, change order), security questionnaire answers and RFP responses follow:

- Intensity 1 (`adaptation.md` 4): white pages, small full-colour logomark in the header, Charcoal headings and body, tables with Soft Mint zebra, no patterns, photos, icons or stat tiles.
- Editable Word version on request; Arial fallback acceptable in the Word file.
- RFP responses follow the RFP's required format first; our styling only where the RFP leaves freedom.
- Certifications and policies only from `proof/certifications.md`.

## Other documents

- **A-P05 Mini case study:** P1 (T4.5).
- **A-O01 Press kit:** P2 (T5.7).
