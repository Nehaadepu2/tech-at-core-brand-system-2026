# Templates

Production templates: what every artifact is built from (Layer 5 in `brand/design-system-plan.md`). Specs say what good looks like (`brand/artifacts/`); templates make good the default.

**Rules:** copy, never edit a master in place for a specific artifact. Templates only use token values (`brand/foundation/design-tokens.md`); colours reach code through the generated `html/tokens.css` (decision D-M10). Logos and patterns are inlined from the official files in `brand/logos/` and `brand/patterns/`, never redrawn.

## Register

| ID | Artifact(s) | Tool | Path | Version | Status | Owner |
|----|-------------|------|------|---------|--------|-------|
| tokens-css | all HTML templates | Generated CSS | `html/tokens.css` (from `design-tokens.md` via `html/build_tokens.py`, which also writes `brand/tokens/*.json`) | auto | live | Brand owner |
| fonts-css | all HTML templates | CSS | `html/fonts.css` (Geist 200-800, Manrope 300-700, Geist Mono) | v2 (2026-12) | live | Brand owner |
| deck-html | A-D01, A-D02, A-D03, A-D09 | HTML + Chrome | `html/deck/render_deck.py` + `deck.css` (S-01, S-04, S-05, S-07, S-08, S-09, S-12 on the 2026-12 identity; S-01 two-tone title via `*word*`) | v2 pilot | pilot (D-02); re-rendered 2026-12-02 | Brand owner |
| deck-pptx | A-D01, A-D02, A-D03, A-D09 | PowerPoint (python-pptx) | `pptx/build_deck_pptx.py` (same templates, 2026-12 theme colours and fonts, logo PNGs placed; Core Flow pattern not placed in PowerPoint) | v2 pilot | pilot (D-02); re-built 2026-12-02 | Brand owner |
| carousel-html | A-L03 | HTML + Chrome | `html/linkedin/render_carousel.py` (cover with Core Arches, statement, point, proof, closing) | v2 pilot | pilot (D-02); re-rendered 2026-12-02 | Content lead |
| print-check | all print PDFs | Python | `html/print/check_layout.py` (safe zones, margins, near-miss alignment, repeats, overlaps, small type, orphans; RIBBON check disabled for monoline patterns) | v1.1 | live | Brand owner |
| print-html | A-R01 booklet, A-R03 card, A-R07 event one-pager, A-R06 brochure, letterhead | HTML + Chrome | to be rebuilt (T8.2); 2026-11 generator archived at `brand/_archive/2026-11-previous-identity/templates/html-print/render_print.py` | - | **deprecated, rebuild pending** | Brand owner |
| doc-word | A-P01 to A-P03, A-P06 to A-P08, letterhead | Word (.dotx) | `docx/` | - | planned (T3.3, T8.3) | Designer |
| social-html | A-L02, hiring and event posts | HTML + Chrome | `html/social/` | - | planned (T8.5; base: VIG posts) | Content lead |
| landing-html | A-W01 | HTML | `html/landing/` | - | planned (T3.4) | Marketing lead |
| email-signature | A-E01 | HTML | `email-signature-<firstname-lastname>.html` | - | planned (needs E-07) | Brand owner |

## How to run

All commands from the repo root.

| Task | Command | Needs |
|------|---------|-------|
| Regenerate tokens after editing `design-tokens.md` | `python3 brand/templates/html/build_tokens.py` | Python 3 |
| Check tokens are in sync (run before committing) | `python3 brand/templates/html/build_tokens.py --check` | Python 3 |
| Validate the whole repo (JSON, links, tokens, obsolete terms) | `python3 scripts/validate_repo.py` | Python 3 |
| Deck to HTML + PDF | `python3 brand/templates/html/deck/render_deck.py <content.json> <out-dir>` | Python 3, Google Chrome |
| Deck to PowerPoint | `python3 brand/templates/pptx/build_deck_pptx.py <content.json> <out-dir>` | Python 3, `pip install python-pptx` |
| Carousel to HTML + PDF | `python3 brand/templates/html/linkedin/render_carousel.py <content.json> <out-dir>` | Python 3, Google Chrome |
| Precision check (every print PDF) | `python3 brand/templates/html/print/check_layout.py <file>-print.pdf` | Python 3, `pip install pymupdf` |

Content files are JSON: `pilot/first-meeting-deck.json` and `pilot/linkedin-carousel.json` show the shape (pilot content, placeholders in `{braces}`, not for buyers). To view PowerPoint output as designed, install the static fonts from `brand/typography/files/static/`.

Generated pilot outputs are not kept in the repo; re-render them with the commands above. The 2026-11 outputs are in the archive.

## Naming

`<type>-<use>.<ext>` for master files (e.g. `doc-proposal.dotx`, `email-signature-jay.html`). Generated output is named per `brand/foundation/print-and-production.md` section 1.

## Known limits

- Logo, pattern and graphic-element masters are missing (E-01, E-04); templates use the interim vectors extracted from the VIG, which is acceptable for screen and proofs but must be swapped when masters arrive.
- PowerPoint cannot take the SVG patterns from python-pptx; place them by hand from `brand/patterns/` if a deck needs one.
