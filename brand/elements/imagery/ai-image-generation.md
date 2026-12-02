---
title: "AI-generated imagery"
type: brand-element
element_id: IMG-05
category: imagery
status: "policy pending (D-05); rules ready"
vig_source: 'VIG p.16 (style)'
last_updated: 2026-12-02
owner: Jay
tags: [imagery, ai, generation, prompts]
open_questions: [N-21]
---

# AI-generated imagery

> **Element ID:** `IMG-05` · **Status:** policy pending (D-05); rules ready · **VIG source:** VIG p.16 (style) · **Open questions:** N-21 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

Practical rules for generating images with AI tools in the VIG style. **Policy:** until decision D-05 is made (N-21), AI images may be used **only internally** (concepts, mood boards, layout placeholders), labelled `AI concept`. When D-05 allows external use, these rules apply in full.

## 3. Design specifications

**Prompt recipe (fill every slot):**

```
[Subject: built meets nature] a quiet modern {glass | concrete | timber} {pavilion | corridor | atrium}
set inside a {dense evergreen forest | fern-covered ravine | still forest pool},
[Human scale] one small solitary figure {walking | standing} {seen from behind | in profile}, far from camera,
[Natural light] soft natural daylight filtering through trees and glass, gentle light shafts, light mist,
[Deep tones] deep rich dark greens, charcoal shadows, low-key, muted, never saturated,
[Composition] wide shot, eye-level, straight verticals, off-centre subject, generous negative space,
photographic, 35mm lens, realistic materials, calm and considered
```

**Negative prompt / never:** text, letters, logos, watermarks, signage, faces in focus, crowds, neon, bright colours, saturated, blue tint, orange and teal, sci-fi, futuristic city, robots, glowing brain, circuit board, hologram, screens, lens flare, HDR, fisheye, tilted horizon.

**Output specs:** 16:9 (web hero, slides), 4:5 (social), 9:16 (stories); at least 2560 px on the long side; sRGB.

## 5. Usage rules

1. **Internal only until D-05.** Label files `ai-concept-{slug}.png`.
2. **Never generate:** identifiable people, real people, our team, clients or client sites, product screens, logos, text, documents, data, or anything presented as real.
3. **Never present AI images as photography of real places or events.**
4. Every generated image passes the four VIG principles and the prohibited list in `imagery-system.md`.
5. Record tool, model, prompt and date in a sidecar `{file}.prompt.txt`.
6. Check the tool's licence terms permit commercial use before any external use.
7. Human review by the brand owner before external use (Gate C).

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new image style, filter or overlay; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Pick images that pass all four VIG principles; reject and say why if a supplied image fails.
7. No AI-generated images on external material until D-05 (N-21).
8. Use the prompt recipe verbatim, change only the slot options, and append the negative list.

## 15. Asset references

- Style references: `brand/imagery/vig-reference/` (do not feed the VIG images into tools that train on inputs unless the licence is known, N-21)

## 16. Related documentation

- `brand/foundation/imagery.md` (consent, screenshots, redaction, library)
- `brand/elements/imagery/` (all imagery documents)
- `brand/foundation/brand-design-system.md` section 7
