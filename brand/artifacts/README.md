---
title: Artifact specs (catalogue and spec structure)
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, artifacts, catalogue, specs, formats]
---

# Artifact Specs

Layer 3 of the design system: what each specific deliverable looks like and how it is produced. One file per artifact family. This README owns the **artifact catalogue** (every artifact type, its ID, where its spec lives, its priority and status) and the **standard spec structure** every family file follows.

Plan and status of the build-out: `brand/design-system-plan.md`.

## Ownership rules

| What | Owner |
|------|-------|
| What goes in an artifact, in what order, for whom, and how it is used (content, composition, quantities) | The composition file (`slide-db/`, `pitches/`, `content/`, `playbooks/`) |
| How it looks and is made (format, physical spec, intensity, layout, word budget, production) | The family spec in this folder |
| Grids and page/slide templates | `brand/foundation/layout-patterns.md` |
| Export settings, file sizes, file names | `brand/foundation/print-and-production.md` section 1 |
| Exact values (colour, type, spacing) | `brand/foundation/design-tokens.md` |
| Adaptation by persona, vertical, stage, geo | `brand/adaptation.md` |

Composition files link to their spec by artifact ID (for example `brand/artifacts/print.md#a-r01-mini-booklet`). They never restate physical or visual values.

---

## Standard spec structure

Every artifact section in a family file uses these headings, in this order. Leave a heading in place with `TBD (task Tx.x)` if it is not written yet.

1. **ID and job:** artifact ID, name, the job it does in one sentence
2. **Audience and use:** who it is for; when to use it and when not to
3. **Format:** sizes, pages, orientation, geo variants, physical spec for print
4. **Intensity:** default level and allowed range (family defaults in `brand/adaptation.md` section 5; the spec may narrow them)
5. **Structure:** ordered modules, with component IDs (C-xx) and slide/page template IDs (S-xx)
6. **Density and word budget**
7. **Content sources:** composition file, truth files it pulls from
8. **Adaptation notes:** what changes by persona, vertical, geo
9. **Production:** tool of record, template, export (link to `print-and-production.md`), file naming
10. **Checklist:** artifact-specific checks on top of `brand/foundation/design-rules.md`
11. **Anti-patterns**
12. **Examples:** links to good live examples once they exist

---

## Family files

| File | Families | Status |
|------|----------|--------|
| `print.md` | Print (A-R) | A-R01 to A-R03 done; A-R04 in T4.5 |
| `linkedin.md` | LinkedIn and social (A-L) | A-L01 to A-L05 done; A-L06, A-L07 in T4.5; A-L08 in T5.5 |
| `decks.md` | Decks (A-D) | A-D01 to A-D03, A-D09 done; A-D04, A-D08 in T4.5; A-D05 to A-D07 in T5.1 |
| `documents.md` | Documents (A-P), press kit | A-P01 to A-P04 done; interim rules for A-P06 to A-P08; rest in T4.5, T5.7 |
| `web.md` | Web (A-W), Product Hunt kit | A-W01 done; A-W02, A-W03 in T5.6 |
| `email.md` | Email (A-E) | A-E01, A-E03 done; A-E02, A-E04 in T4.5 |
| `long-form.md` | Long-form (A-F) | Planned, T5.2 |
| `video-audio.md` | Video and audio (A-V) | Planned, T5.3 |

---

## Artifact catalogue

**Spec** = where the spec lives. Until a family file exists, the **Format** and **Word budget** columns here are the interim source; once the family file exists, those columns say "see spec" and the family file owns the values. **P** = priority (P0 needed now, P1 next, P2 later). **Spec status**: `good`, `partial`, `none`, `excluded`.

### Decks (A-D) - spec: `decks.md`

Slide grid and templates S-01 to S-12: `brand/foundation/layout-patterns.md` section 2.

| ID | Artifact | Composition file | Format | Word budget | P | Spec status |
|----|----------|-----------------|--------|-------------|---|-------------|
| A-D01 | First meeting deck | `slide-db/decks/first-meeting.md` | see spec | see spec | P0 | good |
| A-D02 | Discovery recap deck | `slide-db/decks/discovery-recap.md` | see spec | see spec | P0 | good |
| A-D03 | Proposal review deck | `slide-db/decks/proposal-review.md` | see spec | see spec | P0 | good |
| A-D04 | Partner pitch deck | `slide-db/decks/partner-pitch.md` | 16:9, 1920 x 1080 | About 40 words body per slide | P1 | partial |
| A-D05 | Conference keynote / talk | `slide-db/decks/conference-keynote.md` | 16:9, 1920 x 1080 | TBD (T5.1) | P2 | none |
| A-D06 | Investor / advisor update | `slide-db/decks/investor-update.md` | 16:9, 1920 x 1080 | TBD (T5.1) | P2 | none |
| A-D07 | QBR deck | `playbooks/qbr.md` | 16:9, 1920 x 1080 | TBD (T5.1) | P2 | none |
| A-D08 | niha product deck and demo slides | `slide-db/product/` | 16:9, 1920 x 1080 | TBD (T4.5, needs D-01) | P1 | none |
| A-D09 | Atomic slides | `slide-db/<topic>/` | see spec | see spec | P0 | good |

### Documents (A-P) - spec: `documents.md`

Document layout: `brand/foundation/layout-patterns.md` section 4.

| ID | Artifact | Composition file | Format | Word budget | P | Spec status |
|----|----------|-----------------|--------|-------------|---|-------------|
| A-P01 | Proposal | `pitches/templates/proposal-template.md` | see spec | see spec | P0 | good |
| A-P02 | SOW | `pitches/templates/sow-template.md` | see spec | see spec | P0 | good |
| A-P03 | Discovery recap document | `pitches/templates/discovery-recap-template.md` | see spec | see spec | P0 | good |
| A-P04 | Case study, 2-page | `proof/case-studies/` | see spec | see spec | P0 | good |
| A-P05 | Mini case study | `proof/mini-case-studies/` | Text block, 1 paragraph | TBD (T4.5) | P1 | none |
| A-P06 | Legal docs (MSA, NDA, DPA, DPIA, change order) | `pitches/templates/` | A4 or US Letter, Word-compatible | n/a | P1 | none |
| A-P07 | Security / SOC 2 questionnaire answers | `pitches/templates/` | A4 or US Letter, Word / spreadsheet | n/a | P1 | none |
| A-P08 | RFP response | `pitches/templates/rfp-response-template.md` | Per RFP instructions, else A4 / Letter | Per RFP | P1 | none |

### Print (A-R) - spec: `print.md`

| ID | Artifact | Composition file | Format | Word budget | P | Spec status |
|----|----------|-----------------|--------|-------------|---|-------------|
| A-R01 | Mini booklet | `slide-db/decks/mini-booklet.md` | see spec | see spec | P0 | good |
| A-R02 | One-pager | `pitches/templates/one-pager-template.md` | see spec | see spec | P0 | good |
| A-R03 | Business card | `playbooks/event-attendance.md` | see spec | see spec | P0 | good |
| A-R04 | Hosted dinner kit (invite, place card, menu) | `playbooks/event-hosting.md` | TBD (T4.5) | TBD | P1 | none |
| A-R05 | Booth signage, roll-up | n/a | n/a | n/a | - | excluded: booth is on the KILL list in `ideas-and-actions.md`; spec only if that changes |
| A-R07 | Event one-pager (framework + niha), generic | `slide-db/decks/event-one-pager.md` | see spec | see spec | P0 | good |
| A-R06 | Tri-fold brochure (AI-native + niha) | `slide-db/decks/brochure.md` | see spec | see spec | P1 | good (re-enabled 2026-11-15 for BTS 2026; never a service catalogue) |

### LinkedIn and social (A-L) - spec: `linkedin.md`

Social layouts: `brand/foundation/layout-patterns.md` section 5.

| ID | Artifact | Composition file | Format | Word budget | P | Spec status |
|----|----------|-----------------|--------|-------------|---|-------------|
| A-L01 | Text-only post | `content/linkedin/` | see spec | see spec | P0 | good |
| A-L02 | Single image post (stat, quote, statement, diagram) | `content/linkedin/` | see spec | see spec | P0 | good |
| A-L03 | Document carousel | `content/linkedin/` | see spec | see spec | P0 | good |
| A-L04 | Event pre-announce / recap post | `playbooks/event-attendance.md` | see spec | see spec | P0 | good |
| A-L05 | Profile banner and photo | `brand/artifacts/linkedin.md` (A-L05) | see spec | see spec | P0 | good |
| A-L06 | Team member posts | `content/linkedin/` | As A-L01 / A-L02 | TBD (T4.5) | P1 | none |
| A-L07 | Hiring and culture posts (intensity 3-4, VIG hiring post) | `content/linkedin/` | As A-L02 / A-L03 | TBD (T4.5) | P1 | none |
| A-L08 | X, YouTube, GitHub profiles and previews | `content/social/`, `channels/` | Per platform | TBD (T5.5) | P2 | none |

### Email (A-E) - spec: `email.md`

| ID | Artifact | Composition file | Format | Word budget | P | Spec status |
|----|----------|-----------------|--------|-------------|---|-------------|
| A-E01 | Email signature | `brand/templates/` | see spec | see spec | P0 | good |
| A-E02 | Newsletter | `content/newsletter/` | Header 1200 x 400; body TBD | TBD (T4.5) | P1 | partial |
| A-E03 | Outbound and follow-up email | `playbooks/cold-outbound.md`, `recipes/follow-up-writer.md` | see spec | see spec | P0 | good |
| A-E04 | Event and dinner invitation email | `playbooks/event-hosting.md` | TBD (T4.5) | TBD | P1 | none |

### Web (A-W) - spec: `web.md`

| ID | Artifact | Composition file | Format | Word budget | P | Spec status |
|----|----------|-----------------|--------|-------------|---|-------------|
| A-W01 | Per-event landing page (QR target) | `playbooks/event-attendance.md` | see spec | see spec | P0 | good |
| A-W02 | Gated download landing page | `content/downloads/` | Web page | TBD (T5.6) | P2 | none |
| A-W03 | Website pages | `channels/website.md` | Web | TBD (T5.6) | P2 | none |

### Long-form (A-F) - spec: `long-form.md` (planned)

| ID | Artifact | Composition file | Format | Word budget | P | Spec status |
|----|----------|-----------------|--------|-------------|---|-------------|
| A-F01 | POV essay / blog post | `content/pov/`, `content/blog/` | Web / PDF | 1500+ words (`content/README.md`) | P2 | none |
| A-F02 | Guest essay | `content/essays/` | Publisher format | Per publisher | P2 | none |
| A-F03 | Report / gated download PDF | `content/downloads/` | A4 / Letter PDF | TBD (T5.2) | P2 | none |
| A-F04 | Assessment / calculator tool | `content/downloads/` | Web | TBD (T5.2) | P2 | none |

### Video and audio (A-V) - spec: `video-audio.md` (planned)

| ID | Artifact | Composition file | Format | Word budget | P | Spec status |
|----|----------|-----------------|--------|-------------|---|-------------|
| A-V01 | YouTube thumbnail | `content/videos/` | 1280 x 720 | TBD (T5.3) | P2 | none |
| A-V02 | Shorts / vertical video | `content/videos/shorts/` | 1080 x 1920 | TBD (T5.3) | P2 | none |
| A-V03 | niha demo video (90 s) | `slide-db/product/niha-demo-script.md` | 16:9 video | TBD (T4.5, needs D-01) | P1 | none |
| A-V04 | Podcast guest one-sheet | `content/talks/podcasts/` | A4 / Letter PDF | TBD (T5.3) | P2 | none |
| A-V05 | Audiogram / clip cards | `content/talks/podcasts/` | 1080 x 1350 or 1080 x 1920 | TBD (T5.3) | P2 | none |
| A-V06 | Talk / webinar title and lower-third cards | `content/talks/` | 1920 x 1080 | TBD (T5.3) | P2 | none |

### Other (A-O)

| ID | Artifact | Spec | P | Spec status |
|----|----------|------|---|-------------|
| A-O01 | Press kit | `documents.md` (T5.7) | P2 | none |
| A-O02 | Product Hunt launch kit (niha) | `web.md` (needs D-01) | P2 | none |
| A-O03 | Co-branded pieces (t.a.c x Client, partners) | `brand/foundation/co-branding.md` (T4.2) | P1 | none |
