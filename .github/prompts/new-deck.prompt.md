---
mode: agent
description: Build a slide deck content file and render it with the brand templates
---
Create a deck for: ${input:brief:Audience, purpose, artifact ID (e.g. A-D01), intensity}

1. Follow `AI_BRAND_INSTRUCTIONS.md` and `ai/tasks/presentation.md`.
2. Write a content JSON in the shape of `brand/templates/pilot/first-meeting-deck.json` using only implemented templates (S-01, S-04, S-05, S-07, S-08, S-09, S-12). Mark every number or claim without a `proof/` source as `{placeholder}`.
3. Render with `python3 brand/templates/html/deck/render_deck.py <file> <out-dir>`.
4. Return the compliance report.
