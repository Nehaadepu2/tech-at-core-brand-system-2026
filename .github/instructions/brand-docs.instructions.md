---
applyTo: "brand/**/*.md,*.md,ai/**/*.md"
---
# Brand documentation rules

- Keep YAML frontmatter (`title`, `type`, `status`, `last_updated`, `owner`, `tags`); update `last_updated`.
- Tag every value `[VIG]`, `[Measured]` or `[Repo]`; never present a `[Repo]` or interim value as approved.
- New gaps go into `NEEDS_CONFIRMATION.md` with the next `N-xx` ID and an interim rule.
- Element documents keep the fixed 16-section numbering from `brand/elements/_TEMPLATE.md`; omit irrelevant sections, never renumber.
- Link to the owner file instead of repeating values (one fact, one file). Values live in `brand/foundation/design-tokens.md`.
- Never reintroduce superseded terms (Pine Teal, Fresh Mint as primary, Soft Sky, Golden Apricot, Sage Mist, Lavender Haze, Earth Walnut, Canvas, Cream, Mint Tint, motifs M1-M6) except when describing deprecation.
- No em dash characters. Run `python3 scripts/validate_repo.py` after editing.
