---
title: Design rules, review checklist and legacy migration
type: brand
status: live
last_updated: 2026-11-15
owner: Jay
tags: [brand, rules, review, checklist, governance, legacy]
---

# Design Rules

The short list. If you remember nothing else from the foundation, remember this file. Reviewers (human or AI) check work against it.

---

## 1. MUST

0. **Precision to the pixel is a must, not a polish step.** Design with eagle eyes: every element sits exactly on the grid and the token values, everything that should align aligns exactly, recurring elements sit in exactly the same place on every page, nothing touches what it should not, every line breaks where a reader would pause. Nothing ships with a known flaw, however small. Standard and method: section 7. (Jay, 2026-11-15)
1. **Use the 2026 palette only.** Pine Teal `#0E3F3A` and Fresh Mint `#4EE796` lead. Secondaries (Soft Sky, Golden Apricot, Sage Mist, Lavender Haze, Earth Walnut) support. Neutrals from `design-tokens.md`.
2. **Use Geist and Manrope only.** Geist for headings, labels and numbers. Manrope for body and long text.
3. **Pine Teal is the dominant brand colour; light Canvas is the default page.** Dark Pine Teal slides and pages are for covers, dividers, closings and emphasis.
4. **Fresh Mint appears as text only on Pine Teal.** On light backgrounds Mint is a shape, highlight or pattern stripe, never text.
5. **Text on any secondary colour is Pine Teal or Ink.**
6. **Logo from master files**, correct version for the background, at least 10 mm / 45 px, clearspace respected.
7. **Line icons only**, one library per artifact, one stroke weight.
8. **Every number, logo and quote traces to `proof/`.** Design does not make claims; it presents sourced ones.
9. **Every buyer-facing artifact uses a template from `brand/templates/`** once those exist (rule from `brand/README.md`). Until they do, use the templates in `layout-patterns.md`.
10. **Two exports for print** (CMYK print + RGB screen), named per `print-and-production.md`.
11. **Design to the brief.** Every designed artifact has the design brief in its frontmatter (`conventions.md`), and only uses elements allowed at its intensity (`brand/adaptation.md` section 4).
12. **Redact client and personal data** in every screenshot, diagram and photo before it leaves the building (`imagery.md` 3.3, `diagrams.md` section 7).
13. **Make it accessible:** alt text, colour never the only signal, minimum sizes (section 6).
14. **Give every surface one brand moment** at intensity 2 and above, chosen for meaning, using official pattern artwork only (`brand-design-system.md` sections 6.2-6.3 and 9).
15. **Colour restraint:** secondary colours only in patterns and illustrations; content uses Pine Teal, neutrals, tints and at most one accent, Fresh Mint (`brand-design-system.md` 9.1.9).

## 2. NEVER

1. Never use the legacy identity: royal blue, Nunito, Poppins, Montserrat, the outlined blue `t` logo, dotted-grid corner decorations (section 4).
2. Never recolour, outline, shadow, rotate, stretch or re-arrange the logo. Never retype the wordmark.
3. Never put the Pine Teal logo tile on a Pine Teal or green field.
4. Never put white or Mint text on light or pastel backgrounds.
5. Never use red as a brand or emphasis colour. The palette has no red; warnings in collateral are written, not coloured.
6. Never use stock photos of handshakes, glowing brains, robots or circuit boards.
7. Never use the character illustration or googly-eye blobs outside intensity 4 (culture, hiring, community; `imagery.md` section 4).
8. Never use drop shadows, gradients, bevels or 3D effects.
9. Never centre body text. Left-align it (centred is only for a single short line on a cover or closing).
10. Never put a price on any print piece or one-pager (`playbooks/event-attendance.md`).
11. Never put a technology logo wall or service catalogue on buyer-facing collateral. It reads like a body shop (non-negotiable #5, `context.md`).
12. Never present a mock-up or concept as a shipped product or a running client system. Label it `Concept` (`imagery.md` 3.1, `diagrams.md` section 1).
13. Never use AI-generated images on external material until decision D-05 is made (`imagery.md` section 6).
14. Never put text on Core Flow ribbons, show an open ribbon end inside the page, stretch or recolour a pattern, or redraw it by hand (`brand-design-system.md` 6.3).
15. Never use insider jargon or unexplained acronyms in buyer copy ("evals", "DPA/DPIA"), and never use the phrase "not slides".

## 3. Review checklist

Run before anything goes to a buyer, a printer or LinkedIn. AI agents generating collateral should self-check against this and report failures.

**Precision (section 7)**
- [ ] `check_layout.py` reports 0 issues on every print PDF
- [ ] Zoom review at 300%+ done on every page; all line breaks read naturally

**Brief**
- [ ] Design brief in frontmatter; intensity follows `brand/adaptation.md` resolution order
- [ ] Only elements allowed at that intensity (`adaptation.md` section 4)

**Brand**
- [ ] Palette colours only; contrast pairs from `design-tokens.md` section 3
- [ ] Geist + Manrope only, weights per `brand-design-system.md` section 4
- [ ] Logo version, size and clearspace correct
- [ ] Nothing from the legacy identity
- [ ] One brand moment per surface (intensity 2+), motif chosen for meaning, pattern rules 6.3 respected
- [ ] Colour restraint: no secondary colours outside patterns and illustrations; at most one accent (Fresh Mint)
- [ ] Plain words: no jargon or unexplained acronyms

**Layout**
- [ ] Built on a template from `layout-patterns.md` (name the template ID)
- [ ] Margins and safe zones respected
- [ ] One idea per slide / page; word budget for the artifact respected (`brand/artifacts/README.md` catalogue or the family spec)
- [ ] Type at or above the minimum for the medium (slide 20 px, print body 8.5 pt, social 32 px)

**Content**
- [ ] Every stat, logo and quote traces to `proof/`
- [ ] Titles state the point, not the topic
- [ ] Buyer's language, not our category language
- [ ] No price, no tech logo wall

**Imagery and diagrams**
- [ ] Real photos, no stock clichés; consent and permissions recorded (`imagery.md`)
- [ ] Screenshots real or labelled `Concept`; redaction checklist passed (`imagery.md` 3.3)
- [ ] Diagrams use fixed colour semantics and the right detail level (`diagrams.md`)

**Accessibility**
- [ ] Section 6 checks passed

**Production**
- [ ] Preflight checklist in `print-and-production.md` passed (print only)
- [ ] File named per `print-and-production.md` and `conventions.md`

---

## 4. Legacy assets and migration

Two PDFs in `_archive/legacy-collateral/` use the **pre-2026 identity** and must not be used as visual references. Content rules for them: `_archive/legacy-collateral/README.md`. This section covers the design side.

| File | What it is | Identity | Status |
|------|-----------|----------|--------|
| `_archive/legacy-collateral/tac-master-copy-slides-figma.pdf` | 22-slide company deck (1920 x 1080): brand model, team stats, six service lines, tech toolkit, certifications, three case studies | Legacy: blue `t` outline logo, royal blue headings, pastel icon blobs, dotted corners, white backgrounds | **Content source only.** Do not copy layout or colours. |
| `_archive/legacy-collateral/2025-04-01-tac-brochure-canva.pdf` | 2-page A4 landscape tri-fold brochure, Canva, April 2025 | Legacy: royal blue panels, Nunito / Poppins / Montserrat | **Superseded.** Do not reprint. |

### What is worth harvesting from the master deck (content, not design)

Move these into the truth layer before they appear in any new artifact:

| Content | Slides | Move to | Note |
|---------|--------|---------|------|
| Team and footprint stats (70+ projects, 82 team members, 28+ clients, 120+ tickets/month, Germany / Delaware / India) | 4 | `proof/` (a metrics file) | Verify and date every number first. Non-negotiable #1. |
| Specialist counts by discipline | 14 | `proof/` | Same: verify and date. |
| Certification counts (AWS, Splunk, Java, Python, GCP, UI/UX) | 17 | `proof/` | Verify. Useful for procurement packs. |
| Three case studies (support system, logistics fuel automation, music royalty automation) | 19-21 | `proof/case-studies/` | Check whether these are the BMG / TLB work and whether naming the client is permitted. |
| Ideation / Building / Expansion phases | 12 | `slide-db/methodology/` | Rewrite toward the "first 6 weeks" shape in the one-pager template. |
| Six service lines, tech toolkit, cloud logos | 5-11, 15-16 | Do not migrate as-is | Service catalogue and logo walls are on the NEVER list. Condense into the three pillars. |

### Migration steps

1. Harvest content into `proof/` and `positioning/` (table above).
2. Rebuild atomic slides in `slide-db/` on the S-templates from `layout-patterns.md`.
3. Done 2026-11-15: both legacy PDFs archived in `_archive/legacy-collateral/` with kebab-case names.

---

## 5. Changing the foundation

- **`[VIG]` values** change only when a new VIG is issued. Replace the PDF in `brand/`, re-read it once, update `brand-design-system.md` and `design-tokens.md`, bump `last_updated`, and log the change in `README.md` section 6.
- **`[Measured]` and `[Repo]` values** can be changed by the repo owner. Change the token in `design-tokens.md` first; the other files reference tokens, so most changes stop there.
- If you find yourself overriding a rule inside an artifact, stop and change the rule here instead (same principle as "one source of truth" in `conventions.md`).

---

## 6. Accessibility

Enterprise buyers increasingly check accessibility, and the same rules make our work readable on phones, projectors and photocopies.

| Rule | Applies to | How |
|------|-----------|-----|
| **Alt text on every image** | LinkedIn images and carousels, web pages, PDFs, email | One or two sentences saying what the image shows and why it matters. For a stat card, the alt text contains the number and its label. For a diagram, the one-line point plus the main flow. |
| **Contrast** | Everything | Only pairs from `design-tokens.md` section 3. Body text at least 4.5:1, large text at least 3:1. |
| **Colour is never the only signal** | Diagrams, charts, status | Pair colour with a label, icon or pattern (`diagrams.md` section 3). Charts are labelled directly. |
| **Minimum sizes** | Everything | Per medium in `design-tokens.md` section 4 (slide 20 px, print body 8.5 pt, social 32 px). |
| **Reading order** | PDFs, web | Headings in real heading styles (not just big text), logical order, tables with header rows. Export tagged PDFs where the tool allows (Word, PowerPoint, Chrome print from HTML). |
| **Link text** | Web, PDFs, email | Says where it goes ("Book 30 minutes with Jay"), never "click here". Plain URLs only where printed. |
| **Captions** | Video | Burned-in or uploaded captions on every video, including LinkedIn and shorts. |
| **Motion** | Web, video, slides | No flashing; no auto-advancing slides in shared PDFs; animations optional, never carrying meaning. |
| **Plain language** | Everything | Short sentences, no unexplained acronyms on first use. Voice rules: `brand/voice-and-tone.md` (planned). |

---

## 7. Precision standard

Precision is how craftsmanship (a core value) shows up on the page. A reader may not name a 0.3 mm misalignment, but they feel it as carelessness, and a buyer reads carelessness in our collateral as carelessness in our code.

### 7.1 The standard

| Area | Rule |
|------|------|
| **Grid and tokens** | Every position, size and space comes from `design-tokens.md` and the format's grid in `layout-patterns.md`. No eyeballed values. |
| **Alignment** | Edges that should align are identical (0.00 mm). Edges that should not align differ clearly (more than 1.2 mm). Nothing in between. |
| **Padding and borders** | When a bordered and a borderless element sit side by side, compensate (equal border, or padding minus the border) so their text aligns exactly. |
| **Recurring elements** | Eyebrows, titles, folios, footers and logos sit at exactly the same coordinates on every comparable page. |
| **Safe zones** | Nothing that matters within 5 mm of the trim (cutting-safe); A4 body text within the 12 mm page margin; folios included. |
| **Clearance** | Text never touches pattern ribbons, other text or the edge of its container; at least 3 mm print clearance between unrelated blocks, 8 mm between sections. |
| **Line breaks** | Headings break at phrase boundaries (set the break by hand when balancing reads badly); paragraphs never end on a short orphan word (use `text-wrap: balance` for headings, `pretty` for text). |
| **Type** | Nothing below 6.5 pt in print; one size per role per piece. |
| **Optical correction** | Highlights, tags and chips never shift text off its alignment line (extend backgrounds with shadows, not padding). |

### 7.2 The method (every piece, every time)

1. Build from tokens and templates only.
2. Run the precision check on every print PDF and fix until it reports 0 issues:
   `python3 brand/templates/html/print/check_layout.py <file>-print.pdf` (checks safe zones, page margins, near-miss alignment, recurring positions, text on ribbons, overlaps, undersized type, orphans).
3. Review every page at 300%+ zoom and as spreads; read every line break aloud.
4. Re-verify functional details: QR codes decode from the print PDF; names, numbers and contacts match `brand/data/`.
5. Log what was checked in the artifact's run sheet or session log.

