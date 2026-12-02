---
title: Imagery (photography, screenshots, AI imagery)
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, imagery, photography, screenshots, redaction, ai-imagery]
source: "brand/tac-vig-2026-12.pdf, Imagery (VIG page 16)"
---

# Imagery

Every picture we use: brand photography, documentary photos of our people and work, product and system screenshots, stock and AI-generated images. Imagery is where off-brand and risky material most often slips in, so this file is strict.

Provenance: the photography style (section 2) is `[VIG]`; documentary, screenshot, consent and AI rules are `[Repo]`. Which imagery is allowed at which intensity: `brand/adaptation.md` section 4.4. Detailed per-principle rules: `brand/elements/imagery/`.

---

## 1. Choosing the right visual

| You want to show... | Use | Not |
|---------------------|-----|-----|
| The brand's atmosphere (covers, website heroes, campaign visuals) | Brand photography in the VIG style (section 2) | Bright stock, tech clichés, gradients |
| How a system works | Diagram (`diagrams.md`) | A photo of a server room, an abstract render |
| That it really runs | A real screenshot (section 3) | A mock-up presented as live |
| Who we are | Real photos of Jay and the team, styled to section 2.4 | Stock people |
| A number or result | Stat tile (C-04) or chart | An image with a number on it |
| A concept or category | Icon (C-08) with a label | Clip-art, stock metaphors |
| Texture or background | Core Flow pattern (C-14) | Stock textures, gradients |

---

## 2. Photography `[VIG]`

The VIG: "Quiet architecture, deep nature and natural light. Our photography feels calm, considered and human." Reference frames: `reference/vig-24-imagery.jpg`; images: `brand/imagery/vig-reference/`.

### 2.1 The four principles

| # | Principle | VIG description | In practice `[Repo]` |
|---|-----------|-----------------|----------------------|
| 01 | **Natural light** | Soft daylight through trees and glass. | Daylight only; soft, directional, often filtered (canopy, glass, mist). No flash, studio strobes, neon or coloured gels. |
| 02 | **Human scale** | A single figure gives space a sense of size. | One person, small in the frame, seen from a distance or behind; never posed, never a crowd, never a face-forward model shot in brand imagery. |
| 03 | **Built meets nature** | Clean structures set inside living green. | Glass, concrete, timber and steel architecture with simple geometry, surrounded or entered by forest, water and planting. |
| 04 | **Deep tones** | Dark, rich greens. Never bright or saturated. | Low-key exposure, deep green and charcoal shadows, gentle highlights; overall image reads close to Pine Green and Charcoal. |

### 2.2 Composition `[Measured]` from the VIG examples

- Wide or medium-wide frames, eye-level or slightly low camera, level horizon, strong verticals (columns, trunks, glass mullions).
- Generous negative space; the subject (figure or structure) sits off-centre.
- Depth through layers: foreground foliage or water, mid-ground architecture, background forest.
- Ratios used in the VIG: landscape about 16:9 (large and small), and a portrait source cropped to landscape. `[Repo]` allowed crops: 16:9, 3:2, 4:5, 1:1, 9:16 (story).

### 2.3 Colour treatment

- Grade toward the palette: greens shift toward Pine Green and Forest Green, shadows toward Charcoal; no blue or teal cast, no orange-and-teal looks.
- Contrast: medium; deep shadows with detail; never crushed blacks or blown highlights.
- Saturation: restrained. "Never bright or saturated."
- No duotones, colour overlays or filters in the brand colours on top of photos.

### 2.4 Documentary photos of people and work `[Repo]`

Real people beat stock for proof (team, workshops, events, client sites with permission). Apply the VIG treatment where possible: natural light, calm composition, deep, natural tones. People doing real work (pairing, sketching, reviewing), never posing. Headshots: shoulders up, plain warm-neutral or green-natural background, natural light, square crop, min 1200 x 1200 px, shown in a circle or `radius.frame` square, never with drop shadows or coloured rings. Stored in `brand/imagery/team-photos/` as `firstname-lastname.jpg`.

### 2.5 Placement

- Photos bleed off one or more edges, or sit in a `radius.frame` rounded rectangle (C-16).
- Text does not go over photos, except small numbered captions on a dark pill (VIG imagery page) and the white logo or a short headline on a dark, calm area of a full-bleed cover image with at least 4.5:1 local contrast.
- Prefer dark surfaces (Charcoal, Pine Green) around brand photography, as the VIG does.
- One hero image per slide or page. No collages of more than 3.

### 2.6 Never

Bright, high-key or saturated images; blue-tinted tech imagery; handshakes, glowing brains, robots, circuit boards, holograms, people pointing at screens; crowds; obvious stock models; heavy filters; images with embedded text.

### 2.5 Consent and permission

- **People:** written consent from anyone identifiable before use on external material. Team members: once, on joining; recorded by the brand owner.
- **Client sites, client staff, client screens:** only with permission recorded in `proof/logos.md` or the client's case study file in `proof/case-studies/`.
- **Events:** photos of other attendees only if they are not the subject, or with consent.

---

## 3. Screenshots and product shots

Covers niha screens and screens of systems we built for clients.

### 3.1 Rules

1. **Real or labelled.** A screenshot is from a running system. A design mock-up or concept is labelled `Concept` in the eyebrow or caption. Never present a mock-up as a shipped product (`context.md` non-negotiable #1).
2. **Redact before capture, not after.** Use demo or synthetic data. If real data must be shown, it needs written client permission and every personal or confidential field removed (section 3.3).
3. **Crop to the point.** Show the part that proves the claim, not the whole app. Readable at the final size: UI text in the screenshot should be at least the medium's minimum (slides 20 px equivalent; zoom in rather than shrink).
4. **Annotate sparingly.** Max 4 callouts with connector annotations (C-07), Charcoal or Pine Green, labels in Geist 600.

### 3.2 Framing

| Context | Frame |
|---------|-------|
| Desktop web app | Minimal browser frame: 32 px top bar in Soft Mint with three 10 px dots in Graphite Grey at 40%, no URL text (or a generic one), `radius.frame` corners |
| Mobile app | Simple device outline in Charcoal, 2 px, rounded; no photo-real phone mock-ups |
| Terminal / CLI | Charcoal background, Geist Mono, Mint Green prompt, white text; `radius.frame` corners |
| Code | Geist Mono on white or Soft Mint, Pine Green keywords; max 12 lines on a slide |

No 3D tilted perspectives, no floating laptops, no reflections.

### 3.3 Redaction checklist

Remove or replace before an image leaves the building:

- [ ] Personal data: names, emails, phone numbers, faces in avatars, IDs
- [ ] Client names, logos and product names (unless permitted in `proof/`)
- [ ] URLs, hostnames, IPs, account or tenant IDs, API keys, tokens
- [ ] Financial figures, volumes, prices not approved in `proof/metrics.md`
- [ ] Browser tabs, bookmarks, notifications, other open apps
- [ ] File paths and usernames in terminals

Redaction style: replace with realistic synthetic values where possible. If you must mask, use a solid Graphite Grey block, never blur (blur can be reversed and looks careless).

---

## 4. Illustration

The 2026-12 VIG has **no illustration style**. The 2026-11 character illustration and googly-eye blobs are deprecated. Do not draw or commission illustrations until the designer provides a style (`brand/illustrations/README.md`). The fingerprint pattern family and graphic elements are the only drawn graphics.

---

## 5. Stock imagery

- Default: **no stock.**
- If unavoidable (for example a landscape for an event city), only from `brand/imagery/stock-approved/`, chosen by the brand owner, with licence recorded next to the file (`<file>.licence.txt`: source, licence, date).
- Never stock people presented as our team or clients.

---

## 6. AI-generated imagery

**Policy decision D-05 is still open (N-21).** The VIG imagery examples look like atmospheric renders, which suggests the style can be produced with AI, but the VIG does not say so.

**Interim rule until D-05 is decided: no AI-generated images on any external material.** AI images may be used for internal concepts, mood boards and layout placeholders, labelled `AI concept` in the file name and on the canvas. AI-generated *diagrams* built from our own templates are not images in this sense and are allowed.

When D-05 allows AI imagery, follow `brand/elements/imagery/ai-image-generation.md`: the prompt recipe, the never-list (no people's faces, no client sites, no product screens, no text, no logos) and the review checklist.

---

## 7. Image library

```
brand/imagery/
├── vig-reference/    the three VIG imagery examples (reference only, N-21)
├── team-photos/      (create)      firstname-lastname.jpg, consent recorded
├── client-visits/    <client-slug>-<YYYY-MM-DD>-<n>.jpg, permission in proof/
├── events/           <event-slug>-<YYYY-MM-DD>-<n>.jpg
├── product/          niha and approved client screenshots, redacted
└── stock-approved/   with .licence.txt per file
```

- Originals at full resolution; export per `print-and-production.md` section 4 for print (300 dpi at size) and per medium for screen.
- Every image used externally has alt text (accessibility rules in `design-rules.md`).

---

## 8. Checklist

- [ ] Right visual type for the job (section 1)
- [ ] Brand photography meets all four VIG principles: natural light, human scale, built meets nature, deep tones
- [ ] No stock clichés; nothing bright or saturated
- [ ] Consent and permissions recorded for people, clients and sites
- [ ] Screenshots real or labelled `Concept`; redaction checklist passed
- [ ] No text over photos beyond the allowed exceptions; frame and radius per spec
- [ ] No AI images on external material until D-05
- [ ] Alt text written
