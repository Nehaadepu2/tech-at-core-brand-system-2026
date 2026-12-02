---
title: AI brand instructions (mandatory for every AI design task)
type: ai-instructions
status: live
last_updated: 2026-12-02
owner: Jay
applies_to: [Claude, GitHub Copilot, Cursor, Codex, any coding or design agent]
---

# AI Brand Instructions

These instructions apply to **every** AI agent that creates or changes anything visual or brand-related with this repository: slides, documents, HTML, CSS, SVG, social images, print files, UI code, image prompts, copy that goes on a designed surface. They are enforceable rules, not background reading.

Which tools read which file automatically is explained in `ai/README.md`. If your tool did not load this file automatically, the person working with you should point you to it; once you have read it, it applies in full.

---

## 1. The mandatory workflow (follow in order, every time)

1. **Read the brand index first:** `brand/foundation/README.md` (quick reference, read order, gaps). Then `brand/foundation/design-rules.md` (MUST / NEVER).
2. **Read the element documents for everything you will use** (logo, each colour, type, each pattern, each graphic element, imagery, the application): find them in `brand/elements/README.md`. Read section 3 (specifications), 5 (rules), 9-10 (do's and don'ts), 14 (AI instructions) and 15 (assets) of each.
3. **Read the task file** for your deliverable in `ai/tasks/` and the artifact spec in `brand/artifacts/` if one exists.
4. **Use only approved tokens and assets:** colours, type, spacing, radius and opacity from `brand/tokens/*.json` or `brand/templates/html/tokens.css`; logos from `brand/logos/`; patterns from `brand/patterns/`; graphic elements from `brand/graphic-elements/`; icons per `brand/elements/iconography/iconography.md`; contact data from `brand/data/`.
5. **Never invent** a logo, logo colourway, colour, tint, gradient, font, font weight outside the token list, pattern, graphic element, icon style, illustration style or tagline.
6. **Follow the documented spacing, sizing and composition rules:** the grid and template for the format (`brand/foundation/layout-patterns.md`), minimum sizes, clearspace, one Core Flow Hero per layout, at most two graphic elements per layout.
7. **Use existing assets instead of recreating them.** Place the SVG/PNG file; never trace, redraw, approximate with CSS shapes or retype the wordmark. If an asset does not exist, say so; do not draw a stand-in that could be mistaken for the real thing (use a labelled placeholder).
8. **Ask when a specification is missing.** Check `NEEDS_CONFIRMATION.md`. If the gap is listed, apply the interim rule and name the item (e.g. "N-02 interim rule used"). If it is not listed, stop and ask the person before choosing a value.
9. **Check your work against `ai/brand-compliance-checklist.md` before presenting it,** and include the compliance report (section 4) with your result.

## 2. Hard restrictions (never, no exceptions)

The full list with reasons is in `ai/design-restrictions.md`. The ones agents break most often:

| Never | Instead |
|-------|---------|
| Colours outside the 8-colour palette (including hex values sampled from the VIG PDF such as `#080809`, `#1E1C1A`, `#0E3F3A`) | Tokens from `brand/tokens/colors.json` |
| The superseded 2026-11 identity: Pine Teal, Fresh Mint as primary, Soft Sky, Golden Apricot, Sage Mist, Lavender Haze, Earth Walnut, Canvas, Cream, Mint Tint, `t`-tile logo, ribbon patterns, motifs M1-M6, character illustration, googly eyes | The 2026-12 identity in `brand/foundation/` |
| Anything from `brand/_archive/` | Active files only |
| Mint Green text on light backgrounds; small text on Forest Green; Forest Green body text | Contrast pairs in `brand/tokens/contrast.json` |
| Redrawn, recoloured, outlined, rotated, stretched or retyped logos | Files in `brand/logos/`, correct colourway |
| Gradients, drop shadows, glows, bevels, 3D | Flat colour |
| Text on pattern lines; two Hero patterns; more than two graphic elements | `brand/elements/patterns/pattern-system.md` |
| Fonts other than Geist and Manrope (and Geist Mono for code) | `brand/typography/files/` |
| Typed contact details, invented numbers, claims or client names | `brand/data/`, GTM repo `proof/` |
| AI-generated images on external material (policy D-05 open) | Internal concepts only, labelled `AI concept` |

## 3. Where to find what (routing table)

| Task | Read |
|------|------|
| Slide deck | `ai/tasks/presentation.md`, `brand/elements/applications/presentations.md`, `brand/artifacts/decks.md`, `brand/foundation/layout-patterns.md` section 2 |
| Social / LinkedIn post or carousel | `ai/tasks/social-post.md`, `brand/elements/applications/social-media.md`, `linkedin-creatives.md`, `brand/artifacts/linkedin.md` |
| Proposal, report, letter, Word document | `ai/tasks/document.md`, `brand/elements/applications/proposals.md`, `business-documents.md`, `letterheads.md` |
| Print (card, booklet, poster, merchandise) | `ai/tasks/print.md`, `ai/tasks/merchandise.md`, `brand/foundation/print-and-production.md` |
| Website, landing page, UI | `ai/tasks/web-ui.md`, `brand/elements/applications/website.md`, `landing-pages.md`, `ui-screens.md`, `brand/elements/layout/` |
| Image generation prompt | `ai/tasks/image-generation.md`, `brand/elements/imagery/ai-image-generation.md` |
| Email signature | `ai/tasks/email-signature.md`, `brand/artifacts/email.md` |
| Diagram | `brand/foundation/diagrams.md` |
| Any colour question | `brand/elements/colour/colour-combinations-and-contrast.md` |
| Any logo question | `brand/elements/logo/` (start with `primary-logomark.md`, `horizontal-logotype.md`, `logo-misuse.md`) |

## 4. Compliance report (include with every result)

```
Brand compliance report
- Docs read: <list of files>
- Template / layout used: <S-xx or layout name>
- Intensity: <1-4> (brief: artifact, persona, stage)
- Assets used: <file paths, rendered sizes>
- Tokens used: <colour and type tokens>
- Contrast pairs: <text on background = ratio> (all >= required)
- Interim rules applied: <N-xx list, or none>
- Checklist: <all pass | failures with reason>
- Open questions for the brand owner: <list, or none>
```

## 5. Code conventions for agents

- CSS: `@import "brand/templates/html/tokens.css"` (relative path) and use `var(--tac-*)`; no raw hex in component code.
- JSON tokens follow the W3C design-token shape (`$value`, `$type`); read `status` and do not treat `needs-confirmation` values as approved.
- Never edit generated files (`tokens.css`, `brand/tokens/*.json`); edit `brand/foundation/design-tokens.md` and run `python3 brand/templates/html/build_tokens.py`.
- Run `python3 scripts/validate_repo.py` after changing documentation or tokens.

## 6. When rules conflict

Accessibility and legibility first; then the VIG (`[VIG]`); then measured values (`[Measured]`); then repo decisions (`[Repo]`); then taste. If two documents disagree, `brand/foundation/design-tokens.md` wins for values and `brand/foundation/design-rules.md` wins for rules; report the conflict.
