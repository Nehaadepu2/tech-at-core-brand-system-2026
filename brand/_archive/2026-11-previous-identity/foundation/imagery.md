---
title: Imagery (photography, screenshots, illustration, AI imagery)
type: brand
status: live
last_updated: 2026-11-15
owner: Jay
tags: [brand, imagery, photography, screenshots, illustration, redaction, ai-imagery]
---

# Imagery

Every picture we use: photos, product and system screenshots, illustration, stock and AI-generated images. Imagery is where off-brand and risky material most often slips in (stock clichés, unredacted client screens, mock-ups passed off as real), so this file is strict.

Provenance: illustration devices are `[VIG]`; everything else is `[Repo]` (the VIG has no photography or screenshot guidance). Which imagery is allowed at which intensity: `brand/adaptation.md` section 4.4.

---

## 1. Choosing the right visual

| You want to show... | Use | Not |
|---------------------|-----|-----|
| How a system works | Diagram (`diagrams.md`) | A photo of a server room, an abstract render |
| That it really runs | A real screenshot (section 3) | A mock-up presented as live |
| Who we are | Real photos of Jay and the team (section 2) | Stock people |
| A number or result | Stat tile (C-04) or chart | An image with a number on it |
| A concept or category | Icon (C-08) with a label | Clip-art, stock metaphors |
| Warmth, culture (intensity 4 only) | VIG character illustration, googly-eye blobs (section 4) | Those devices on sales material |
| Atmosphere / background | Core Flow pattern (C-14) or ghost `t` (C-15) | Stock textures, gradients |

---

## 2. Photography

### 2.1 Subjects

- **Real over stock, always:** Jay, the team, client sites (with permission), workshops, whiteboards, people at real screens, events we attend or host.
- People doing actual work: pairing, sketching, reviewing, presenting. Not posing.
- **Never:** handshakes, glowing brains, robots, blue circuit boards, people pointing at holograms, suits laughing at laptops.

### 2.2 Look

- Natural light, warm neutral tone. No heavy filters, no duotone, no colour grading toward blue.
- Shallow clutter: tidy the frame, remove competitor logos and personal data from screens and whiteboards before shooting.
- Crop tight on faces and hands. Leave room on one side for a Pine Teal text panel if the photo sits on a cover.

### 2.3 Placement

- Photos bleed off one edge, or sit in a rounded rectangle with `radius.frame` (component C-16).
- **Never text over a photo.** Put text on a solid Pine Teal (or Canvas) panel beside or under it.
- One hero photo per slide or page. No collages of more than 3.

### 2.4 Headshots

- One consistent style for everyone on buyer-facing material: shoulders up, plain warm-neutral background (Canvas or a soft wall), natural light, looking at camera, square crop, min 1200 x 1200 px.
- Shown in a circle or `radius.frame` square, never with drop shadows or coloured rings.
- Stored in `brand/imagery/team-photos/` as `firstname-lastname.jpg`; referenced from `brand/boilerplates.md`.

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
4. **Annotate sparingly.** Max 4 callouts with connector annotations (C-07), Pine Teal or Earth Walnut, labels in Geist 600.

### 3.2 Framing

| Context | Frame |
|---------|-------|
| Desktop web app | Minimal browser frame: 32 px top bar in `pine-teal-10` with three 10 px dots in `pine-teal-20`, no URL text (or a generic one), `radius.frame` corners |
| Mobile app | Simple device outline in Ink, 2 px, rounded; no photo-real phone mock-ups |
| Terminal / CLI | Ink background, Geist Mono, Fresh Mint prompt, white text; `radius.frame` corners |
| Code | Geist Mono on white or Canvas, Pine Teal keywords; max 12 lines on a slide |

No 3D tilted perspectives, no floating laptops, no reflections.

### 3.3 Redaction checklist

Remove or replace before an image leaves the building:

- [ ] Personal data: names, emails, phone numbers, faces in avatars, IDs
- [ ] Client names, logos and product names (unless permitted in `proof/`)
- [ ] URLs, hostnames, IPs, account or tenant IDs, API keys, tokens
- [ ] Financial figures, volumes, prices not approved in `proof/metrics.md`
- [ ] Browser tabs, bookmarks, notifications, other open apps
- [ ] File paths and usernames in terminals

Redaction style: replace with realistic synthetic values where possible. If you must mask, use a solid `pine-teal-20` block, never blur (blur can be reversed and looks careless).

---

## 4. Illustration `[VIG]`

The VIG has two playful devices:

1. **Character illustration** (VIG brand model page): flat vector person, thin black outline, white face, secondary-colour clothing (Golden Apricot sweater, Soft Sky collar), the `t` mark on the chest. Reference: `reference/vig-01-core-values.png` shows the related puzzle illustration; the character itself is on the VIG brand model page.
2. **Googly-eye colour blobs** (VIG colour pages): each palette colour as a circle with cartoon eyes and a cursor-pointer label. Reference: `reference/vig-05-color-primary.png`, `vig-06-color-secondary.png`.

`[Repo]` **Intensity 4 only** (`adaptation.md`): culture, hiring, community, team celebrations. **Never** on sales, proof, pricing, legal or security material, and never on LinkedIn posts that carry a client claim or sales message.

Do not invent new characters or mascots. New illustration needs master artwork from the designer and Gate C approval.

---

## 5. Stock imagery

- Default: **no stock.**
- If unavoidable (for example a landscape for an event city), only from `brand/imagery/stock-approved/`, chosen by the brand owner, with licence recorded next to the file (`<file>.licence.txt`: source, licence, date).
- Never stock people presented as our team or clients.

---

## 6. AI-generated imagery

**Policy pending decision D-05** (`brand/design-system-plan.md` section 14). Recommendation on the table: abstract textures and backgrounds only; never people, client sites or product screens.

**Interim rule until D-05 is decided: no AI-generated images on any external material.** (Protect by default, principle 9 of the plan.) AI-generated *diagrams* built from our own templates (`diagrams.md`, T3.4) are not images in this sense and are allowed.

---

## 7. Image library

```
brand/imagery/
├── team-photos/      firstname-lastname.jpg, consent recorded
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
- [ ] Real, not stock; no clichés
- [ ] Consent and permissions recorded for people, clients and sites
- [ ] Screenshots real or labelled `Concept`; redaction checklist passed
- [ ] No text over photos; frame and radius per spec
- [ ] Illustration only at intensity 4; no AI images until D-05
- [ ] Alt text written
