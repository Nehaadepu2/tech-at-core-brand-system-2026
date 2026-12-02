---
title: "Imagery and photography system"
type: brand-element
element_id: IMG-00
category: imagery
status: "approved style; source/licence pending"
vig_source: 'VIG p.16 "Imagery"'
last_updated: 2026-12-02
owner: Jay
tags: [imagery, photography, system]
open_questions: [N-21]
---

# Imagery and photography system

> **Element ID:** `IMG-00` · **Status:** approved style; source/licence pending · **VIG source:** VIG p.16 "Imagery" · **Open questions:** N-21 (see `NEEDS_CONFIRMATION.md`)

Provenance tags: `[VIG]` stated in the VIG, `[Measured]` measured from the VIG pages, `[Repo]` repo decision. Sections that do not apply to this element are omitted; section numbers are fixed across all element documents.

## 1. Overview

The VIG: "Consistent imagery creates a recognizable visual language, strengthens brand storytelling, and brings the idea of Tech that Feels Human to life across every brand touchpoint." "Quiet architecture, deep nature and natural light. Our photography feels calm, considered and human." 

## 3. Design specifications

| Topic | Rule | Source |
|-------|------|--------|
| **Photography style** | Quiet, atmospheric, cinematic stills; calm, considered, human | `[VIG]` |
| **Subject selection** | Architecture set in nature; nature with built form; one person in the space | `[VIG]` principles 2-3 |
| **Human representation** | A single figure gives space a sense of size; people are small, unposed, often seen from behind or in profile; no crowds; for proof and team imagery see documentary rules | `[VIG]` + `[Repo]` |
| **Architectural imagery** | Clean, simple structures: glass, concrete, timber, steel; strong verticals; modern, quiet, uncluttered | `[VIG]` "clean structures" |
| **Nature imagery** | Deep forest, ferns, mossy ground, still water, mist; living green, not manicured | `[VIG]` "living green" |
| **Lighting** | Natural daylight only; soft, directional, filtered through trees and glass; light shafts welcome | `[VIG]` principle 1 |
| **Composition** | Wide or medium-wide; layered depth; subject off-centre; generous negative space | `[Measured]` |
| **Camera perspective** | Eye level or slightly low; level horizon; straight verticals (no tilt, no fisheye, no drone top-down) | `[Measured]` / `[Repo]` |
| **Colour treatment** | Dark, rich greens; shadows toward Charcoal; never bright or saturated; no blue cast | `[VIG]` principle 4 |
| **Contrast** | Medium; deep shadows with detail; soft highlights | `[Measured]` |
| **Cropping** | Crop to keep the figure small and the architecture readable; never crop through a person's head | `[Repo]` |
| **Ratios** | 16:9 and portrait sources seen in the VIG; allowed 16:9, 3:2, 4:5, 1:1, 9:16 | `[Measured]` / `[Repo]` |
| **Background selection** | Place imagery on or next to dark surfaces (Charcoal, Pine Green); on white pages use a rounded frame | `[Measured]` |
| **Image placement** | Bleed off edges or `radius.frame`; small numbered caption pill allowed | `[Measured]` |

**The four principles**, one document each: `natural-light.md`, `human-scale.md`, `built-meets-nature.md`, `deep-tones.md`.

## 5. Usage rules

**Selection criteria (all must pass):**

1. Lit by natural light (principle 1).
2. Shows human scale or calm built space (principle 2) or built form in nature (principle 3).
3. Deep, rich greens; nothing bright or saturated (principle 4).
4. Calm: one subject, uncluttered, no text or logos in the image.
5. Rights known: licence or consent recorded (`brand/foundation/imagery.md` 2.5, 5). The VIG's own example images have unknown source and licence (N-21): reference only.

**Two image modes `[Repo]`:**

| Mode | Use | Rules |
|------|-----|-------|
| Brand atmosphere | Covers, web heroes, campaign visuals, dividers | All four VIG principles |
| Documentary / proof | Team, events, workshops, client sites, product | Real and consented; VIG treatment where possible (natural light, calm, natural tones) |

## 10. Don'ts

**Prohibited imagery styles:** bright, high-key, saturated or neon imagery; blue-tinted "tech" imagery; stock clichés (handshakes, glowing brains, robots, circuit boards, holograms, people pointing at screens); posed models smiling at camera; crowds; heavy filters, duotones, colour overlays in brand colours; images with text or logos; HDR halos; fisheye or extreme angles; AI images on external material (until D-05).

## 13. Application-specific rules

| Application | Rule |
|-------------|------|
| Website hero | Brand atmosphere, 16:9 desktop / 4:5 mobile crop, dark overlay not allowed: choose an image with a calm dark area for the headline |
| Presentations | S-13 imagery layout or full-bleed cover on Charcoal |
| Social | 4:5 crop; text in a solid band, not on the photo |
| Documents | Rounded frame, max one image per page |
| Print | 300 dpi at size; deep tones print dark: proof on paper |

## 14. AI design instructions

1. Read `brand/foundation/README.md` and this document before designing.
2. Use only tokens from `brand/tokens/` (or `brand/templates/html/tokens.css`) and assets listed in section 15.
3. Never invent a new image style, filter or overlay; never approximate an approved asset by redrawing it.
4. If something this document needs is marked `N-xx` or missing, use the stated interim rule and say so in your summary, or ask.
5. Before presenting, run `ai/brand-compliance-checklist.md` and report any failures.
6. Pick images that pass all four VIG principles; reject and say why if a supplied image fails.
7. No AI-generated images on external material until D-05 (N-21).

## 15. Asset references

- VIG examples (reference only, N-21): `brand/imagery/vig-reference/vig-imagery-01-natural-light.jpg`, `vig-imagery-02-human-scale.jpg`, `vig-imagery-03-built-meets-nature.jpg`
- Reference: `brand/foundation/reference/vig-24-imagery.jpg`

## 16. Related documentation

- `brand/foundation/imagery.md` (consent, screenshots, redaction, library)
- `brand/elements/imagery/` (all imagery documents)
- `brand/foundation/brand-design-system.md` section 7
