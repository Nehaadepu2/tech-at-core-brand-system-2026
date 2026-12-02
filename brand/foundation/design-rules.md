---
title: Design rules, review checklist and legacy migration
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, rules, review, checklist, governance, legacy, accessibility, precision]
---

# Design Rules

The short list. If you remember nothing else from the foundation, remember this file. Reviewers (human or AI) check work against it. AI agents: the enforceable version for you is `AI_BRAND_INSTRUCTIONS.md` at the repo root, which points back here.

---

## 1. MUST

0. **Precision to the pixel is a must, not a polish step.** Every element sits exactly on the grid and the token values, everything that should align aligns exactly, recurring elements sit in exactly the same place on every page, nothing touches what it should not, every line breaks where a reader would pause. Standard and method: section 7. (Jay, 2026-11-15)
1. **Use the 2026-12 palette only:** Forest Green `#00943C` and Pine Green `#064B32` (primary); Mint Green `#4EE796`, Soft Mint `#E9FFEF`, Pure White `#FFFFFF`, Warm Off-White `#F4F1EE`, Charcoal `#252525`, Graphite Grey `#686868` (secondary). Roles from `design-tokens.md` section 2.
2. **Use Geist and Manrope only.** Geist for display, headings, labels and numbers (Bold 700 / ExtraBold 800 for headings per the VIG hierarchy). Manrope Regular for body and long text.
3. **Follow the VIG type hierarchy** (`design-tokens.md` 4.3) for web and UI; the measured slide scale (4.5) for 1920 x 1080; the print scale (4.6) for print.
4. **Forest Green text and white-on-Forest-Green text are large-text only** (3.96:1): 24 px+ regular or 18.66 px+ bold (18 pt / 14 pt bold in print).
5. **Mint Green is never text on a light background.** It is a fill or highlight, or text on Pine Green and Charcoal only.
6. **Logo from the files in `brand/logos/`,** correct colourway for the background (full colour on light, white on dark or Forest Green), at or above minimum size, clearspace respected.
7. **Core Flow Hero: one per layout, 100% opacity. Core Flow Ambient: 10-15% opacity**, never behind body text if it reduces contrast. Graphic elements: one or two per layout. (All `[VIG]`.)
8. **Patterns and graphic elements from the official artwork only** (`brand/patterns/`, `brand/graphic-elements/`): crop and scale, never redraw.
9. **Outline icons only,** 16 px grid, one consistent stroke weight, one icon set per artifact.
10. **Imagery follows the four VIG principles:** natural light, human scale, built meets nature, deep tones (never bright or saturated).
11. **Every number, logo and quote traces to `proof/`** (GTM repo). Design does not make claims; it presents sourced ones.
12. **Every buyer-facing artifact uses a template from `brand/templates/`** where one exists; otherwise the S-templates in `layout-patterns.md`.
13. **Two exports for print** (CMYK print + RGB screen), named per `print-and-production.md`.
14. **Design to the brief.** Every designed artifact has the design brief in its frontmatter and only uses elements allowed at its intensity (`brand/adaptation.md` section 4).
15. **Redact client and personal data** in every screenshot, diagram and photo (`imagery.md` 3.3, `diagrams.md` section 7).
16. **Make it accessible:** alt text, colour never the only signal, contrast pairs from `design-tokens.md` section 3, minimum sizes (section 6).
17. **Give every surface one brand moment** at intensity 2 and above, chosen for meaning (`brand-design-system.md` section 10).
18. **When a specification is missing, ask.** Check `NEEDS_CONFIRMATION.md`; if the gap is listed, use the stated interim rule and say so; if it is not listed, stop and ask the brand owner before inventing a value.

## 2. NEVER

1. Never use a superseded identity: the pre-2026 blue identity (royal blue, Nunito, Poppins, Montserrat, outlined blue `t`) or the 2026-11 identity (Pine Teal, Fresh Mint as primary, Soft Sky, Golden Apricot, Sage Mist, Lavender Haze, Earth Walnut, Canvas, Cream, Mint Tint, the `t`-in-a-tile logo, ribbon patterns, motifs M1-M6, Core Flow Focus, character illustration, googly-eye blobs). Section 4.
2. Never recolour, outline, add glow or shadow to, rotate, skew, stretch, re-align or re-space the logo. Never retype the wordmark in a font. Never swap the mark between lockups.
3. Never put the full-colour logo on Forest Green, Pine Green, Mint Green, Charcoal or busy photography; use the white logo.
4. Never use colours outside the palette, including the off-palette values the VIG file renders (`#080809`, `#1E1C1A`, `#F6FFF8`, `#0E3F3A`; `design-tokens.md` 1.2). Never invent tints.
5. Never put Mint Green, Soft Mint, Pure White or Warm Off-White text on any light background; never body text in Forest Green or in white on Forest Green.
6. Never use red, blue, orange or any colour as a warning or emphasis colour. Warnings are written, not coloured.
7. Never use drop shadows, gradients, bevels, glows or 3D effects (the VIG cover gradient is a presentation device, not a brand device, N-06).
8. Never put text on pattern lines, use more than one Core Flow Hero per layout, more than two graphic elements per layout, or redraw, distort or recolour a pattern outside its approved colourways.
9. Never use bright, saturated, high-key or blue-tinted imagery; never stock clichés (handshakes, glowing brains, robots, circuit boards, holograms).
10. Never use AI-generated images on external material until decision D-05 is made (N-21); see `brand/elements/imagery/ai-image-generation.md` for what is allowed meanwhile.
11. Never centre body text. Left-align it (centred only for a single short line on a cover, closing or social post).
12. Never put a price on any print piece or one-pager.
13. Never put a technology logo wall or service catalogue on buyer-facing collateral.
14. Never present a mock-up or concept as a shipped product or running client system. Label it `Concept`.
15. Never use insider jargon or unexplained acronyms in buyer copy, and never use the phrase "not slides".
16. Never invent new logos, colours, fonts, patterns, graphic elements, icons styles or illustration styles.

## 3. Review checklist

Run before anything goes to a buyer, a printer or social media. AI agents generating work self-check against this and report failures. The same list in tick-box form for AI sessions: `ai/brand-compliance-checklist.md`.

**Precision (section 7)**
- [ ] Print PDFs: precision check run (`check_layout.py`), issues fixed
- [ ] Zoom review at 300%+ done on every page; all line breaks read naturally

**Brief**
- [ ] Design brief in frontmatter; intensity follows `brand/adaptation.md` resolution order
- [ ] Only elements allowed at that intensity (`adaptation.md` section 4)

**Brand**
- [ ] Palette colours only; text/background pairs pass `design-tokens.md` section 3
- [ ] Geist + Manrope only; weights and sizes from the hierarchy for the medium
- [ ] Logo: right version, right colourway, at or above minimum size, clearspace clear
- [ ] Nothing from a superseded identity
- [ ] One brand moment per surface (intensity 2+); one Hero max; one or two graphic elements max; Ambient at 10-15%
- [ ] Imagery: natural light, human scale, built meets nature, deep tones
- [ ] Plain words: no jargon or unexplained acronyms

**Layout**
- [ ] Built on a template from `layout-patterns.md` (name the template ID)
- [ ] Margins and safe zones respected
- [ ] One idea per slide / page; word budget for the artifact respected
- [ ] Type at or above the minimum for the medium (slide 20 px, print body 8.5 pt, social 28 px)

**Content**
- [ ] Every stat, logo and quote traces to `proof/`
- [ ] Titles state the point, not the topic
- [ ] No price, no tech logo wall
- [ ] Contact details from `brand/data/`, never typed from memory

**Imagery and diagrams**
- [ ] Real or approved imagery; consent and permissions recorded (`imagery.md`)
- [ ] Screenshots real or labelled `Concept`; redaction checklist passed
- [ ] Diagrams use the colour semantics and detail levels in `diagrams.md`

**Accessibility**
- [ ] Section 6 checks passed

**Production**
- [ ] Preflight checklist in `print-and-production.md` passed (print only)
- [ ] File named per `print-and-production.md`

---

## 4. Legacy and superseded identities

Two PDFs in the GTM repo's `_archive/legacy-collateral/` (not in this repo) use the **pre-2026 identity** (royal blue). A second, more recent identity, the **2026-11 VIG** (Pine Teal, Fresh Mint, pastel ribbons), is also superseded; it is archived in `brand/_archive/2026-11-previous-identity/`. Neither may be used as a visual reference. Content rules for them: `_archive/legacy-collateral/README.md`. This section covers the design side.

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

### The 2026-11 identity (superseded 2026-12-02)

| What | Where it is now | Status |
|------|-----------------|--------|
| 2026-11 VIG PDF | `brand/_archive/2026-11-previous-identity/tac-vig-2026-11-previous.pdf` | **Deprecated.** Reference for history only. |
| `t`-in-a-tile logos (interim SVGs) | `brand/_archive/2026-11-previous-identity/logos/interim/` | **Deprecated.** Never use. |
| Multi-colour ribbon Core Flow patterns, motifs M1-M6 | `brand/_archive/2026-11-previous-identity/patterns/interim/` | **Deprecated.** Never use. |
| Previous foundation files (frozen copies) | `brand/_archive/2026-11-previous-identity/foundation/` | **Deprecated.** Superseded by `brand/foundation/`. |
| Print kit generator (booklet, card, event one-pager built on M1/M3 motifs) | `brand/_archive/2026-11-previous-identity/templates/html-print/render_print.py` | **Deprecated.** Rebuild on the 2026-12 VIG (task in `brand/design-system-plan.md`). |
| Printed pieces from the 2026-11 identity (Bengaluru expo kit) | Not in this repo | **Do not reprint.** Use up existing stock only if the brand owner agrees. |

Terms that must not appear as active rules anywhere outside `_archive/`: Pine Teal, Fresh Mint, Soft Sky, Golden Apricot, Sage Mist, Lavender Haze, Earth Walnut, Canvas, Cream, Mint Tint, Ghost Teal, Core Flow Focus, motifs M1-M6, googly eyes, character illustration. `scripts/validate_repo.py` checks this.

### Migration steps

1. Harvest content into `proof/` and `positioning/` (table above).
2. Rebuild atomic slides in `slide-db/` on the S-templates from `layout-patterns.md`.
3. Done 2026-11-15: both legacy PDFs archived in `_archive/legacy-collateral/` with kebab-case names.

---

## 5. Changing the foundation

- **`[VIG]` values** change only when a new VIG is issued. Replace the PDF in `brand/` (kebab-case name, e.g. `tac-vig-2027-06.pdf`), move the old one to `brand/_archive/`, re-read the new one once, update `brand-design-system.md`, `design-tokens.md` and the affected `brand/elements/` files, run `python3 brand/templates/html/build_tokens.py`, bump `last_updated`, and log the change in `CHANGELOG.md`.
- **`[Measured]` and `[Repo]` values** can be changed by the repo owner. Change the token in `design-tokens.md` first; the other files reference tokens, so most changes stop there.
- **Answers to `NEEDS_CONFIRMATION.md` items:** record the answer and date there, change the value and its tag (usually `[Measured]` or `[Repo]` to `[VIG]` or `[Designer]`), regenerate tokens, update `BRAND_RULES_COVERAGE.md`.
- If you find yourself overriding a rule inside an artifact, stop and change the rule here instead.

---

## 6. Accessibility

Enterprise buyers increasingly check accessibility, and the same rules make our work readable on phones, projectors and photocopies.

| Rule | Applies to | How |
|------|-----------|-----|
| **Alt text on every image** | LinkedIn images and carousels, web pages, PDFs, email | One or two sentences saying what the image shows and why it matters. For a stat card, the alt text contains the number and its label. For a diagram, the one-line point plus the main flow. |
| **Contrast** | Everything | Only pairs from `design-tokens.md` section 3. Body text at least 4.5:1, large text at least 3:1. |
| **Colour is never the only signal** | Diagrams, charts, status | Pair colour with a label, icon or pattern (`diagrams.md` section 3). Charts are labelled directly. |
| **Minimum sizes** | Everything | Per medium in `design-tokens.md` section 4 (slide 20 px, print body 8.5 pt, social 28 px labels and 32 px body). |
| **Reading order** | PDFs, web | Headings in real heading styles (not just big text), logical order, tables with header rows. Export tagged PDFs where the tool allows (Word, PowerPoint, Chrome print from HTML). |
| **Link text** | Web, PDFs, email | Says where it goes ("Book 30 minutes with Jay"), never "click here". Plain URLs only where printed. |
| **Captions** | Video | Burned-in or uploaded captions on every video, including LinkedIn and shorts. |
| **Motion** | Web, video, slides | No flashing; no auto-advancing slides in shared PDFs; animations optional, never carrying meaning. |
| **Plain language** | Everything | Short sentences, no unexplained acronyms on first use. Voice rules: `brand/elements/foundation/voice-and-tone.md`. |

---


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
| **Clearance** | Text never touches pattern lines, other text or the edge of its container; at least 3 mm print clearance between unrelated blocks, 8 mm between sections. |
| **Line breaks** | Headings break at phrase boundaries (set the break by hand when balancing reads badly); paragraphs never end on a short orphan word (use `text-wrap: balance` for headings, `pretty` for text). |
| **Type** | Nothing below 6.5 pt in print; one size per role per piece. |
| **Optical correction** | Highlights, tags and chips never shift text off its alignment line (extend backgrounds with shadows, not padding). |

### 7.2 The method (every piece, every time)

1. Build from tokens and templates only.
2. Run the precision check on every print PDF and fix until it reports 0 issues:
   `python3 brand/templates/html/print/check_layout.py <file>-print.pdf` (checks safe zones, page margins, near-miss alignment, recurring positions, text on pattern lines (needs updating for the monoline patterns; see `brand/templates/README.md`), overlaps, undersized type, orphans).
3. Review every page at 300%+ zoom and as spreads; read every line break aloud.
4. Re-verify functional details: QR codes decode from the print PDF; names, numbers and contacts match `brand/data/`.
5. Log what was checked in the artifact's run sheet or session log.

