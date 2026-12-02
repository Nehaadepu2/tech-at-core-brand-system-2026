# GitHub Copilot instructions: tech.at.core brand system

This repository is the tech.at.core brand design system (2026-12 identity). GitHub Copilot in VS Code can add this file to chat requests automatically when repository instruction files are enabled (this repo's `.vscode/settings.json` turns the relevant setting on; setting names and defaults vary by Copilot version, so check yours). Path-specific rules are in `.github/instructions/`; reusable prompts in `.github/prompts/`. Details per tool: `ai/README.md`.

## Mandatory for any design, brand, HTML, CSS, SVG, slide, document or image task

Follow `AI_BRAND_INSTRUCTIONS.md` (repo root). Summary:

1. Read `brand/foundation/README.md` and `brand/foundation/design-rules.md` first.
2. Read the element documents you need (`brand/elements/README.md`) and the task file in `ai/tasks/`.
3. Use only tokens (`brand/tokens/*.json`, `brand/templates/html/tokens.css` as `var(--tac-*)`) and assets from `brand/logos/`, `brand/patterns/`, `brand/graphic-elements/`, `brand/icons/`.
4. Never invent logos, colours, fonts, patterns, graphic elements, icon or illustration styles. Never redraw or retype the logo.
5. Follow grids, minimum sizes, clearspace, one Core Flow Hero per layout, max two graphic elements per layout.
6. Missing specification: check `NEEDS_CONFIRMATION.md`, use the interim rule and name it (`N-xx`), or ask.
7. Self-check with `ai/brand-compliance-checklist.md` and include the compliance report.

## Palette (only these)

Forest Green `#00943C`, Pine Green `#064B32` (primary); Mint Green `#4EE796`, Soft Mint `#E9FFEF`, Pure White `#FFFFFF`, Warm Off-White `#F4F1EE`, Charcoal `#252525`, Graphite Grey `#686868` (secondary). Text: Charcoal or Pine Green on light; white or Soft Mint on Pine Green / Charcoal; Forest Green text and white-on-Forest-Green only 24 px+ (or 18.66 px+ bold); Mint Green never as text on light.

## Type

Geist (headings, ExtraBold 800 / Bold 700) and Manrope (body, Regular 400). Hierarchy: Display 120/120, H1 72/72, H2 54/54, H3 32/32, H4 24/24, H5 20/20, Body L 20/27, Body 16/24, Body S 14/21.

## Never

Anything in `brand/_archive/`; the 2026-11 identity (Pine Teal, Fresh Mint primary, pastel secondaries, `t`-tile logo, ribbon patterns, motifs M1-M6); gradients and shadows; editing generated token files; typed contact data; em dash characters in any output; AI attribution in commits.
