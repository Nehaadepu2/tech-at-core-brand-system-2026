# Brand

Visual + verbal identity. Source of truth for how we look and sound. **Current identity: 2026-12 VIG** (`tac-vig-2026-12.pdf`).

## What lives here

- `foundation/` - **the design system. Start at `foundation/README.md` for any design work.** Logo, colour, type, icons, patterns, tokens, layouts, components, print. Transcribed from the VIG so nobody needs to open the PDF.
- `elements/` - **one detailed rule document per brand element** (85 documents, fixed 16-section structure). Index: `elements/README.md`.
- `tokens/` - machine-readable design tokens (JSON), generated from `foundation/design-tokens.md`.
- `artifacts/` - specs per deliverable (decks, documents, print, LinkedIn, email, web) and the artifact catalogue with IDs.
- `adaptation.md` - how design changes by persona, stage, sector, region and channel (intensity levels 1-4).
- `data/` - **machine-readable single source** for people (`people.json`) and company and product facts (`company.json`), used by every generator.
- `boilerplates.md` - how the data files work, who is in them, and the rules. Never type contact details from memory.
- `design-system-plan.md` - the plan for building out the system: phases, decisions, external asks, status board, session log.
- `tac-vig-2026-12.pdf` - the 2026-12 t.a.c Visual Identity Guidelines (source). Only re-read when a new version replaces it.
- Assets: `logos/`, `colours/`, `typography/`, `patterns/`, `graphic-elements/`, `icons/`, `imagery/`, `illustrations/`, `applications/`, `templates/`. Each folder has a README with status (approved, interim, reference only).
- `_archive/` - superseded identities. **Nothing in `_archive/` is an active rule or asset.**

## Who owns what

One fact, one file. Everything else links to it. Full detail: `design-system-plan.md` sections 6.3 and 7.

**Rule of thumb:** composition files in the GTM repo (`slide-db/`, `pitches/`, `content/`, `playbooks/`) own *what goes in and why*. `brand/` owns *how it looks and is made*. Neither repeats the other.

| Topic | Owner file |
|-------|-----------|
| Brand identity summary (logo, colour, type, patterns, imagery) | `foundation/brand-design-system.md` |
| Detailed rules for one element | `elements/<category>/<element>.md` |
| Exact design values | `foundation/design-tokens.md` (generates `tokens/*.json` and `templates/html/tokens.css`) |
| Rules and review checklist | `foundation/design-rules.md` |
| Grids and slide/page templates | `foundation/layout-patterns.md` |
| Export settings, file sizes, file names | `foundation/print-and-production.md` |
| Artifact catalogue, formats, word budgets, physical specs | `artifacts/` |
| Adaptation by persona, vertical, stage, geo | `adaptation.md` |
| Templates and generators | `templates/` |
| Company facts, contact details | `data/company.json`, `data/people.json` (guide: `boilerplates.md`) |
| Voice and tone | `elements/foundation/voice-and-tone.md` |
| Open specification questions | `../NEEDS_CONFIRMATION.md` |
| Positioning, one-liner, personas, messaging | GTM repo `positioning/` |
| Claims, metrics, client logos, quotes, permissions | GTM repo `proof/` |

## Rule

If it goes in front of a buyer, it uses these templates and passes the checklist in `foundation/design-rules.md`. No exceptions.
