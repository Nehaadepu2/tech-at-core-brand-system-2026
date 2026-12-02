# AGENTS.md

Instructions for AI coding and design agents working in this repository (the tech.at.core brand system, 2026-12 identity).

## What this repo is

The brand design system for tech.at.core: the 2026-12 Visual Identity Guidelines transcribed into rules (`brand/foundation/`), one detailed rule document per brand element (`brand/elements/`), machine-readable tokens (`brand/tokens/`), approved and interim assets (`brand/logos/`, `brand/patterns/`, `brand/graphic-elements/`, `brand/icons/`, `brand/colours/`, `brand/typography/`), artifact specs (`brand/artifacts/`) and generators (`brand/templates/`).

## Before any design or brand task

**Read and follow `AI_BRAND_INSTRUCTIONS.md`.** It is mandatory. In short:

1. Read `brand/foundation/README.md`, then `brand/foundation/design-rules.md`.
2. Read the element documents for every element you use (`brand/elements/README.md` is the index) and the task file in `ai/tasks/`.
3. Use only tokens from `brand/tokens/` / `brand/templates/html/tokens.css` and assets from the `brand/` asset folders.
4. Never invent logos, colours, fonts, patterns, graphic elements or icon styles; never redraw an approved asset.
5. Follow the documented spacing, sizing and composition rules.
6. If a specification is missing, check `NEEDS_CONFIRMATION.md`; use the interim rule and name it, or ask.
7. Check the result against `ai/brand-compliance-checklist.md` and include the compliance report.

## Never

- Use anything in `brand/_archive/` (superseded identities).
- Edit generated files (`brand/templates/html/tokens.css`, `brand/tokens/*.json`); edit `brand/foundation/design-tokens.md` and run the generator.
- Type contact details or claims; use `brand/data/` and the GTM repo's `proof/`.

## Commands

| Task | Command |
|------|---------|
| Regenerate tokens | `python3 brand/templates/html/build_tokens.py` |
| Check tokens in sync | `python3 brand/templates/html/build_tokens.py --check` |
| Validate repo (JSON, links, tokens, obsolete terms, em dashes) | `python3 scripts/validate_repo.py` |
| Render a deck (HTML + PDF) | `python3 brand/templates/html/deck/render_deck.py <content.json> <out-dir>` |
| Build a deck (PowerPoint) | `python3 brand/templates/pptx/build_deck_pptx.py <content.json> <out-dir>` |
| Render a carousel | `python3 brand/templates/html/linkedin/render_carousel.py <content.json> <out-dir>` |

## Writing conventions in this repo

- Markdown with YAML frontmatter (`title`, `type`, `status`, `last_updated`, `owner`, `tags`).
- Provenance tags on values: `[VIG]`, `[Measured]`, `[Repo]`. Open questions: `N-xx`.
- One fact, one file: link to the owner file instead of repeating values.
- Plain hyphens, commas or colons; never the em dash character.
- Element documents keep the fixed 16-section numbering (`brand/elements/_TEMPLATE.md`).
- Kebab-case file names.

## Git

Plain commit messages describing the change. Do not add AI attribution lines to commits or PR descriptions.
