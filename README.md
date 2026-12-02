# tech.at.core Brand System 2026

The brand design system for **tech.at.core** (*Tech that feels human.*), rebuilt on the **2026-12 Visual Identity Guidelines** (`brand/tac-vig-2026-12.pdf`). It continues the structure of the previous `brand/` repository: same foundation files, artifact specs, adaptation model, data files and generators, with every visual rule replaced by the new identity and a new layer of detailed per-element documentation.

It is written for three readers: **designers** (rules and assets), **developers** (tokens, CSS, generators) and **AI agents** in VS Code (Claude Code, GitHub Copilot and others), which are instructed to read the right files before they design anything.

> **Status (2026-12-02):** identity transcribed and documented; tokens generated; logos, patterns, graphic elements and icon examples extracted as vectors from the VIG (interim, not designer masters); 34 specification questions open in `NEEDS_CONFIRMATION.md`.

---

## Start here

| You are... | Read first | Then |
|------------|-----------|------|
| A designer | `brand/foundation/README.md` (quick reference) | `brand/foundation/design-rules.md`, the element documents in `brand/elements/` |
| A developer | `brand/tokens/README.md`, `brand/templates/html/tokens.css` | `brand/elements/applications/website.md`, `ui-screens.md`, `brand/elements/layout/` |
| An AI agent | `AI_BRAND_INSTRUCTIONS.md` (mandatory) | `AGENTS.md`, `ai/` |
| Making a specific deliverable | `brand/artifacts/README.md` (catalogue) | the application document in `brand/elements/applications/` |
| Checking what is still open | `NEEDS_CONFIRMATION.md` | `BRAND_RULES_COVERAGE.md`, `ASSET_INVENTORY.md` |

## The identity in one screen

| | |
|-|-|
| **Logo** | Lowercase `t` (Pine Green) joined to a split `c` (Forest Green). Logomark, horizontal logotype, and horizontal logotype with `TECH THAT FEELS HUMAN`. Full colour on light, white on dark. |
| **Colour** | Primary: Forest Green `#00943C`, Pine Green `#064B32`. Secondary: Mint Green `#4EE796`, Soft Mint `#E9FFEF`, Pure White `#FFFFFF`, Warm Off-White `#F4F1EE`, Charcoal `#252525`, Graphite Grey `#686868`. |
| **Type** | Geist (primary, headings ExtraBold/Bold) and Manrope (secondary, body Regular). Display 120, H1 72, H2 54, H3 32, H4 24, H5 20, body 20/16/14. |
| **Pattern** | Core Flow: a monoline fingerprint. Hero (100%, one per layout), Ambient (10-15%), Core Split, Core Arches, Core Corner; 12 graphic elements (one or two per layout). |
| **Icons** | Clean outlines on a 16 px grid, consistent stroke. |
| **Imagery** | Quiet architecture, deep nature, natural light: natural light, human scale, built meets nature, deep tones. |
| **Applications** | Business cards, social media, letterhead, merchandise (goodies, T-shirts, diary) shown in the VIG; decks, documents, web, UI, email, ID cards, events defined here. |

## Repository structure

```
tech-at-core-brand-system-2026/
├── README.md                     this file
├── AGENTS.md                     instructions for AI coding agents (all tools)
├── CLAUDE.md                     Claude Code entry point (imports AGENTS.md + AI_BRAND_INSTRUCTIONS.md)
├── AI_BRAND_INSTRUCTIONS.md      mandatory AI design workflow, restrictions, compliance report
├── NEEDS_CONFIRMATION.md         open specification questions N-01 to N-34, interim rules
├── BRAND_RULES_COVERAGE.md       every brand element: document, assets, completion status
├── ASSET_INVENTORY.md            every asset file: status (approved / interim / reference / deprecated)
├── CHANGELOG.md                  what changed from the 2026-11 identity
├── .github/
│   ├── copilot-instructions.md   GitHub Copilot repository instructions
│   ├── instructions/             path-specific Copilot rules (*.instructions.md)
│   └── prompts/                  reusable Copilot prompts (/brand-review, /new-deck, /social-post)
├── .vscode/                      settings and recommended extensions
├── ai/                           AI workflow, prompt guidelines, restrictions, checklists, task files
├── scripts/
│   ├── validate_repo.py          JSON, links, tokens, obsolete terms, em dashes, element structure
│   ├── vig_extract.py            re-extract vector artwork from a VIG PDF
│   └── vig_extract_jobs.json     extraction jobs used for the 2026-12 VIG
└── brand/
    ├── README.md                 ownership map ("who owns what")
    ├── tac-vig-2026-12.pdf       source VIG
    ├── foundation/               system rules: design system, rules, tokens (canonical), layouts,
    │   └── reference/            components, print, diagrams, imagery; 34 VIG reference frames
    ├── elements/                 85 detailed element documents (16-section format)
    │   ├── foundation/ logo/ colour/ typography/ patterns/ graphic-elements/
    │   └── iconography/ imagery/ illustration/ layout/ applications/
    ├── tokens/                   generated JSON tokens (colours, type, spacing, layout, ...)
    ├── artifacts/                artifact catalogue and specs (decks, documents, print, LinkedIn, web, email)
    ├── adaptation.md             intensity levels 1-4 by persona, stage, sector, geo, channel
    ├── boilerplates.md, data/    company and people facts (single source for generators)
    ├── design-system-plan.md     plan, decisions, external asks, status, session log
    ├── logos/ colours/ typography/ patterns/ graphic-elements/ icons/
    ├── imagery/ illustrations/ applications/
    ├── templates/                tokens build, fonts, deck (HTML + PowerPoint), carousel, print check
    └── _archive/                 superseded 2026-11 identity (deprecated; never use)
```

## How the pieces fit

- **One fact, one file.** Values live in `brand/foundation/design-tokens.md`; `build_tokens.py` generates `tokens.css` and `brand/tokens/*.json` from it. Rules live in `design-rules.md`. Element documents add element-specific rules and reference tokens by name.
- **Provenance on every value:** `[VIG]` (stated in the VIG), `[Measured]` (measured from the VIG pages), `[Repo]` (decided here). Nothing `[Measured]` or `[Repo]` is presented as approved.
- **Status on every asset:** approved, interim (extracted from the VIG, masters pending), reference only, deprecated (archive).

## Commands

```bash
python3 brand/templates/html/build_tokens.py           # regenerate tokens.css + brand/tokens/*.json
python3 brand/templates/html/build_tokens.py --check   # verify tokens are in sync
python3 scripts/validate_repo.py                       # full repository validation
python3 brand/templates/html/deck/render_deck.py brand/templates/pilot/first-meeting-deck.json out/
python3 brand/templates/pptx/build_deck_pptx.py brand/templates/pilot/first-meeting-deck.json out/
python3 brand/templates/html/linkedin/render_carousel.py brand/templates/pilot/linkedin-carousel.json out/
```

Requirements: Python 3.10+; Google Chrome for PDF rendering; `python-pptx` for PowerPoint; `pymupdf` for `check_layout.py` and `vig_extract.py`. Install the fonts in `brand/typography/files/static/` to see Office output as designed.

## Relationship to the GTM repository

This repository started as the `brand/` folder of the tech.at.core GTM repository. Paths such as `positioning/`, `proof/`, `slide-db/`, `content/`, `playbooks/`, `channels/`, `conventions.md`, `context.md` and `map.md` refer to that repository and are intentionally not included. Brand files never copy their content (positioning lines, claims, client names); they reference it.

## Changing the brand

`brand/foundation/design-rules.md` section 5. In short: VIG values change only with a new VIG; measured and repo values change in `design-tokens.md` first; answers to `NEEDS_CONFIRMATION.md` are recorded there, retagged and regenerated; every change is logged in `CHANGELOG.md` and validated with `scripts/validate_repo.py`.

Owner: Jay (brand owner until delegated, decision D-03).
