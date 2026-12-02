---
title: Diagrams (visual language for technical and business diagrams)
type: brand
status: live
last_updated: 2026-11-15
owner: Jay
tags: [brand, diagrams, architecture, flows, visual-language]
---

# Diagrams

How t.a.c draws architecture, flows, plans and comparisons. Our positioning is about shipping AI into production; a clear, honest architecture diagram is the most persuasive thing we can put in front of a CTO. This file makes every diagram look like it came from the same engineering team.

Provenance: everything here is `[Repo]` (the VIG has no diagram guidance), built only from VIG colours, type, shapes and the Core Flow line language. Values come from `design-tokens.md`; persona detail levels connect to `brand/adaptation.md`.

---

## 1. Principles

1. **Honest:** draw what exists or what we will build. A concept is labelled `Concept`. Never draw a client system as running if it is not (`context.md` non-negotiable #1).
2. **One question per diagram:** "how does data flow?", "who does what?", "what changes?". If a diagram answers two, split it.
3. **Meaning in colour is fixed:** the same colour always means the same kind of thing (section 3). Readers learn it once across all our material.
4. **Fewer boxes, real names:** the right abstraction level for the reader (section 6), labelled with plain words.
5. **Orthogonal and calm:** straight lines with rounded elbows, aligned to a grid, generous whitespace. It echoes the Core Flow pattern: parallel lines, rounded bends.

---

## 2. Anatomy

| Element | Spec (slide, 1920 x 1080) | Spec (print, A4) |
|---------|---------------------------|------------------|
| Node (box) | Rounded rectangle, `radius.frame` (16 px), min 160 x 72 px, padding 16 px | Radius 3 mm, min 28 x 12 mm, padding 2.5 mm |
| Node label | Geist 600, 20-24 px, sentence case, max 3 words + optional 1-line Manrope 16-18 px sub-label | Geist 600 9 pt, sub-label Manrope 7.5 pt |
| Group / layer band | Full-width rounded band, `pine-teal-05` or `pine-teal-10` fill, no border, layer name as eyebrow (C-02) top-left inside | Same, eyebrow 7 pt |
| Connector | 2 px line, Pine Teal, orthogonal routing, 12 px corner radius at bends | 0.75 pt, 2 mm radius |
| Arrowhead | Small filled triangle, 10 px, on the receiving end only | 2 mm |
| Async / optional / future flow | Dashed 2 px line (6 px dash, 4 px gap) | Dashed 0.75 pt |
| Connector label | Manrope 400, 16-18 px, Slate, placed on a Canvas/white knock-out above the line | Manrope 7 pt |
| Numbered step marker | C-09 circle, 32 px, Pine Teal fill, white Geist 700 numeral | 5 mm |
| Annotation | C-07 connector annotation, max 4 per diagram | Same |
| Background | Canvas (slides) or white (documents). Never a pattern behind a diagram. | White |

Minimum text: 16 px on slides is allowed **only** for connector labels and sub-labels; node labels follow the slide minimum of 20 px. If text cannot reach the minimum, the diagram has too many elements.

---

## 3. Colour semantics (fixed)

| Meaning | Fill | Text | Border | Contrast (text on fill) |
|---------|------|------|--------|-------------------------|
| **In scope: the system we build or run** | Pine Teal | White | none | 11.7 |
| **AI / model component** (LLM, agent, retrieval, classifier) | Fresh Mint | Pine Teal | none | 7.4 |
| **Human step / human in the loop** (review, approval, expert input) | Golden Apricot | Pine Teal | none | 6.6 |
| **Data store** (database, warehouse, vector store, files) | Soft Sky | Pine Teal | none | 6.3 |
| **Governance, evals, controls, security** | Lavender Haze | Pine Teal | none | 5.9 |
| **Outcome / result / "after" state** | Sage Mist | Pine Teal | none | 7.5 |
| **Existing / external / out of scope** (client legacy systems, third parties) | White | Slate | 1.5 px `pine-teal-20` | 6.6 |
| **Users / actors** | none (icon C-08 + label) | Ink | none | n/a |

Rules:

- **Default is monochrome:** Pine Teal for what we build, white cards with a `pine-teal-20` border for everything else, Pine Teal tints for groups, and at most one Fresh Mint accent (for example the AI component). Use the semantic colours below only in dedicated technical diagrams (decks, documents) where telling categories apart is the point, and then at most 2 of them (`brand-design-system.md` 9.1.9).
- **Earth Walnut** is not a node colour; it is reserved for annotations and eyebrows.
- **Intensity 1** (`adaptation.md`): replace fills with Pine Teal tints only: in scope = Pine Teal, AI = `pine-teal-60` with white text (large only) or `pine-teal-20` with Pine Teal text, everything else white with `pine-teal-20` border. Add a text legend, since colour alone no longer carries meaning.
- On a **Pine Teal background**: in-scope nodes become `pine-teal-dark` with a 1.5 px Fresh Mint border; other fills unchanged; connectors white.
- These semantics are for **diagrams**. Charts use the categorical series order in `design-tokens.md` section 8.
- Colour is never the only signal: AI components also carry a small sparkle or chip icon (C-08), human steps a person icon. See accessibility rules in `design-rules.md`.

---

## 4. Diagram types

### DG-1 Layered architecture

Shows the stack: channels / users on top, application, AI layer, data, infrastructure at the bottom.

```
 USERS          (actor icons + labels)
 ┌ APPLICATION ───────────────────────────────────────┐
 │ [ Web app ]──>[ Workflow service ]                 │  in scope: Pine Teal
 └────────────────────────────────────────────────────┘
 ┌ AI LAYER ──────────────────────────────────────────┐
 │ [ Orchestrator ]──>( LLM )──>[ Evals & guardrails ] │  Mint / Lavender
 └────────────────────────────────────────────────────┘
 ┌ DATA ──────────────────────────────────────────────┐
 │ ( Vector store )  ( Warehouse )  [ Client ERP ]     │  Soft Sky / white
 └────────────────────────────────────────────────────┘
```
Use for: CTO and CAIO conversations, proposals, architecture appendix.

### DG-2 Flow (process or data)

Left to right (slides) or top to bottom (A6, phone), numbered steps, one start and one end.

```
 (1)[ Request ] ──> (2)( Retrieve context ) ──> (3)( Draft answer ) ──> (4){ Expert review } ──> (5)[ Publish ]
                                                         │                       │
                                                         └──── rejected ─────────┘ (dashed)
```
Use for: how the system works, human-in-the-loop, case study "what we built".

### DG-3 System context

Our system in the centre, surrounded by the client's existing systems and users.

```
            [ Client ERP ]        [ CRM ]
                   \               /
   ( users ) ──> [ OUR SYSTEM ] <──> ( AI service )
                   /               \
          ( Data lake )      [ Identity provider ]
```
Use for: first meetings and discovery recaps, to show we fit into their landscape.

### DG-4 Before / after

Two panels, same layout, left "today" (white nodes, Slate text, pain annotations in Earth Walnut), right "with us" (semantic colours, outcome node in Sage Mist). Same scale and positions so the change is visible at a glance.

Use for: one-pagers, case studies, LinkedIn, CEO audiences.

### DG-5 Plan / timeline

Horizontal weeks or phases as bands, deliverables as nodes, milestones as C-09 markers. The 6-week plan in `pitches/templates/one-pager-template.md` is this type.

```
 Weeks 1-2 ─────────── Weeks 3-4 ─────────── Weeks 5-6
 [ Problem definition ]  [ Thin slice running ]  [ Measured quality + production path ]
        (1)                     (2)                      (3)
```
Use for: proposals, one-pagers, VP Eng audiences.

### DG-6 Comparison

A table (C-10) with a Pine Teal header, or a 2 x 2 matrix with labelled axes. No tick-and-cross walls longer than 6 rows.

Use for: build vs buy vs partner, option evaluation. Never a competitor smear; compare approaches, not named firms.

### DG-7 Pilot to production path

Our signature story: a staged path from demo to pilot to production with the gates that usually stall (data access, measured quality, security review, ownership). Stages as rounded bands joined by a single Core Flow-style line; gates as Lavender Haze nodes.

Use for: first meetings, POV posts, keynotes.

### DG-8 Team / operating model

Who does what: client roles and t.a.c roles in two bands, responsibilities as nodes, handovers as connectors. Human nodes in Golden Apricot.

Use for: proposals, kickoff, VP Eng audiences.

---

## 5. Layout rules

- Align nodes to the 12-column slide grid (`layout-patterns.md` 2.1) or an 8 px grid; equal gaps (min 48 px between nodes on slides).
- Flow direction: left to right on slides and A4 landscape; top to bottom on A6, phone screens and LinkedIn portrait.
- No crossing lines. If lines must cross, re-order nodes; if still impossible, split the diagram.
- Title the diagram with a statement (C-03): "Review stays human; drafting is automated", not "Architecture".
- One diagram per slide. On documents, max one per page, with a one-line caption in Manrope 8 pt Slate.
- Max elements: see section 6. Count nodes, not lines.

---

## 6. Detail levels by persona

Set by the persona profile in `brand/adaptation.md` section 6.

| Level | For | Nodes | Labels | Technology names |
|-------|-----|-------|--------|------------------|
| **1 Overview** | `ceo` (pending), `founder`, `procurement` | 3-5 | Business words ("Customer data", "Answer drafting") | No |
| **2 Solution** | `vp-eng`, `cao`, `head-of-product` (pending), all LinkedIn | 6-9 | Functional ("Retrieval", "Eval suite") | Optional sub-labels |
| **3 Architecture** | `cto` | 10-15 (documents, appendix slides); max 12 on a main slide | Component names | Yes, as **text** sub-labels |

- Technology appears as **text, never as logos**. A row of vendor logos in a diagram is a logo wall (NEVER list in `design-rules.md`).
- Phone and LinkedIn: max Level 2, whatever the persona.

---

## 7. Redaction and confidentiality

Mandatory for every diagram built from client work:

1. Client system names, product names and internal code names only if `proof/logos.md` (or the case study file) records permission. Otherwise use generic names: "Order system", "Data warehouse", "Rights database".
2. Never show hostnames, IPs, URLs, account IDs, credentials, table names with personal data, or real volumes that are not approved in `proof/metrics.md`.
3. Real architecture of an unnamed client is allowed at Level 1-2. Level 3 of a client system needs explicit permission.
4. When in doubt, ask the delivery lead and the brand owner (Gate C) before it leaves the building.

---

## 8. Tools and files

| Stage | Tool | Notes |
|-------|------|-------|
| Draft / thinking | Mermaid in markdown, or a whiteboard photo | Fine inside repo files and internal docs; never sent to a buyer as-is |
| Final in a deck | PowerPoint shapes using the brand theme colours, or HTML/SVG (deck tool per D-02 pilot) | Build from diagram components in the slide master once T3.1 exists |
| Final in print / documents | Figma or Canva, exported as SVG / PDF | Vector only |
| AI-generated | SVG via the HTML templates (`brand/templates/html/`, T3.4) | Must follow sections 2-3 exactly |

Store reusable diagrams next to their source: case study diagrams in `proof/case-studies/`, method diagrams in `slide-db/methodology/`. Name them `diagram-<type>-<slug>.svg` (for example `diagram-dg2-review-flow.svg`).

---

## 9. Checklist

- [ ] Answers one question; title is a statement
- [ ] Right detail level for the persona (section 6); within the node limit
- [ ] Colour semantics from section 3; max 4 semantic colours; legend if intensity 1
- [ ] Text at or above minimums; no crossing lines
- [ ] Honest: concepts labelled `Concept`; nothing shown as running that is not
- [ ] Redaction rules in section 7 passed; technology as text, not logos
- [ ] Vector file stored next to its source with the naming pattern
