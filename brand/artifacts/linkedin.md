---
title: LinkedIn artifact specs
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, artifacts, linkedin, social, carousel, posts]
---

# LinkedIn Artifact Specs

How every LinkedIn post, image, carousel and profile asset looks and is made. LinkedIn is our highest-volume visual channel: Jay posts weekly (non-negotiable #3, `context.md`). Follows the standard spec structure in `README.md`.

Linked, not repeated:

- **Grids and base layouts** (1080 x 1350 frame, carousel frame, banner zones): `brand/foundation/layout-patterns.md` section 5
- **Intensity rules:** `brand/adaptation.md` (LinkedIn family default 3, range 2-3)
- **Posting cadence, themes, engagement rules:** `channels/linkedin.md` (planned)
- **What to say:** `positioning/`, `content/pov/`; voice in `brand/elements/foundation/voice-and-tone.md`
- **Export and file naming:** `brand/foundation/print-and-production.md` section 1

Platform limits (character counts, file sizes) change; the values below were current when written. If LinkedIn changes them, update this file.

---

## Composition file for every post

Each post is a markdown file in `content/linkedin/YYYY/MM/YYYY-MM-DD-slug.md` with the frontmatter from `conventions.md`, including the design brief (`artifact: A-L0x`, `intensity`, `format`, `template`). Body sections, in order:

1. **Post text** (exactly as it will be published)
2. **Image / document** (path to the exported file, or "none")
3. **Alt text** (required whenever there is an image)
4. **Sources** (the `proof/` or `positioning/` file behind every claim; not published)

---

## A-L01 Text-only post

### 1. ID and job
A-L01. A founder or team voice post that earns attention with an idea, not a graphic. Most of Jay's posts.

### 2. Audience and use
CTOs, engineering and AI leaders in our ICP, plus peers and partners. Use when the idea is the asset. Add an image (A-L02) only if it makes the idea clearer, not to decorate.

### 3. Format
LinkedIn text. Platform maximum about 3,000 characters; the feed shows roughly the first two lines (about 200 characters on desktop, fewer on mobile) before "see more".

### 4. Intensity
n/a (no visual). Formatting rules below are the design.

### 5. Structure

```
Hook line                      ← one sentence, must work alone before "see more"
                               ← blank line
Context: 1-2 short lines
                               ←
Point 1 / story beat
Point 2
Point 3
                               ←
What it means for the reader   ← the takeaway
                               ←
Close: a question or a clear next step
```

### 6. Density and word budget
- Typical 120-250 words. Over 300 words: make it a carousel (A-L03) or an essay (`content/pov/`).
- Paragraphs of 1-2 lines, a blank line between each.
- Hook line max about 12 words.

### 7. Content sources
POVs in `content/pov/`, proof in `proof/`, positioning in `positioning/`. Every number or client reference traces to `proof/`.

### 8. Adaptation notes
- CTO / CAIO audience: one concrete technical detail beats three generalities.
- DACH audience: English by default; German posts only when the content is DACH-specific (D-04 open).

### 9. Production
Written in the composition file; published as-is. No formatting tools that produce Unicode bold or italic letters (screen readers cannot read them).

### 10. Checklist
- [ ] Hook works alone before "see more"
- [ ] Short paragraphs with blank lines
- [ ] Lists use plain hyphens or numbers, not emoji bullets
- [ ] Emoji: none by default, max 1 if it carries meaning
- [ ] Hashtags: 0-3, at the end, specific (not #AI #Innovation #Tech)
- [ ] Mentions only of people and companies who agreed or with a real relationship; client names only if `proof/logos.md` allows
- [ ] No Unicode "fancy" bold/italic text; no em dash characters (repo style)
- [ ] Every claim traced in the Sources section

### 11. Anti-patterns
Engagement bait ("Agree?", "Comment YES"), one-word-per-line poetry, walls of hashtags, humblebrags without substance, unsourced numbers, tagging prospects to get their attention.

### 12. Examples
None yet. Add links to the first strong posts here.

---

## A-L02 Single image post

### 1. ID and job
A-L02. One image that makes one point faster than words can: a number, a quote, a statement, a diagram or a real moment.

### 2. Audience and use
As A-L01. Use one of the five archetypes below; never invent a sixth without adding it here.

### 3. Format
1080 x 1350 px (4:5 portrait, preferred: takes the most feed space) or 1200 x 627 px for link previews. PNG for text-heavy images, JPG 85% for photos, sRGB.

### 4. Intensity
Default 3, allowed 2-3. Photos of culture and team moments can be A-L07 (intensity 4).

### 5. Structure: the five archetypes

Base frame for all: 6 columns, 72 px margin (`layout-patterns.md` 5.1). Horizontal logotype top-left, at least 180 px wide (VIG social posts), except on A-L02e.

**A-L02a Stat card**
```
 ┌──────────────────────────┐
 │ EYEBROW (topic)          │  Geist 600, 28 px, Charcoal / Soft Mint on dark
 │                          │
 │ {n}%                     │  Geist 700, 240-320 px, Forest Green / Mint Green on dark
 │                          │
 │ what the number means,   │  Manrope 400, 44-52 px, max 3 lines
 │ in plain words           │
 │                          │
 │ SOURCE · YEAR            │  eyebrow style, 28 px
 │ [logo]                   │
 └──────────────────────────┘
```
Background: white or Soft Mint, or Pine Green / Charcoal. One number only. Source must be in `proof/metrics.md`.

**A-L02b Quote card**
```
 │ “                        │  Geist 800, 200 px, Forest Green (light) / Mint Green (dark)
 │ The quote, max 30 words  │  Geist 500, 56-64 px
 │                          │
 │ NAME · ROLE · COMPANY    │  eyebrow style, 28 px
```
Client quotes only with permission recorded in `proof/testimonials.md`. Jay's own lines may be quoted.

**A-L02c Statement**
One sentence in Geist Bold 88-110 px, max 5 lines: Forest Green or Charcoal background with white text (last word may be Soft Mint), or white with Charcoal text and one Forest Green word. Optional Core Arches or Core Corner (C-14) cropped at a corner. Nothing else.

**A-L02d Diagram**
One diagram from `brand/foundation/diagrams.md`, **max Level 2** (phone screens), max 7 nodes, node labels at least 32 px. Title as a statement at the top. White or Soft Mint background.

**A-L02e Photo**
A real moment (event, workshop, team at work) per `brand/foundation/imagery.md`. Full-bleed, no text on the photo, no logo needed. If text is essential, use a Pine Green or Charcoal band at the bottom (max 25% of height) with one line.

### 6. Density and word budget
Max 30 words on any image (excluding source line). Minimum text 28 px (labels), 32 px (body). Test at 33% zoom on a phone.

### 7. Content sources
Numbers: `proof/metrics.md`. Quotes: `proof/testimonials.md`. Diagrams: from `proof/case-studies/` or `slide-db/methodology/`. Photos: `brand/imagery/`.

### 8. Adaptation notes
- Awareness posts (most): intensity 3.
- Posts that reference a client deliverable or case study: intensity 2 (no hero patterns), so it reads as evidence.
- Rotate Forest Green, Charcoal, Pine Green, white and Soft Mint backgrounds across a week (`layout-patterns.md` 5.1).

### 9. Production
Template per archetype (Canva or HTML, register in `brand/templates/README.md` once T3.2 / T3.4 exist). Export and naming per `print-and-production.md` section 1.

### 10. Checklist
- [ ] One of the five archetypes, from its template
- [ ] Max 30 words; text at least 32 px; readable at 33% zoom
- [ ] Number, quote or client reference traced to `proof/`
- [ ] Alt text written (for a stat card: the number and its meaning)
- [ ] No stock imagery, no AI images (D-05), no illustration (none exists in the 2026-12 VIG)

### 11. Anti-patterns
Screenshots of text, slides reused unchanged as posts (wrong ratio, tiny text), photos with text overlaid, multiple numbers on one card, logo walls.

### 12. Examples
None yet.

---

## A-L03 Document carousel

### 1. ID and job
A-L03. Teach one idea in a sequence of pages; the format with the longest dwell time.

### 2. Audience and use
Use for frameworks, step-by-step ideas, condensed POVs, case-study stories. Not for anything that fits in one image.

### 3. Format
1080 x 1350 px per page, exported as one PDF, sRGB (`print-and-production.md` section 1). Set the PDF title to the carousel headline; LinkedIn shows it as the document title.

### 4. Intensity
Default 3, allowed 2-3.

### 5. Structure

| Page | Content | Template |
|------|---------|----------|
| 1 Cover | Hook headline, max 8 words; optional subline | S-01 adapted to portrait: Charcoal with white + Forest Green, or Pine Green with Soft Mint + Mint Green two-tone display title |
| 2 | The problem or the stakes | S-05 Statement (white or Soft Mint) |
| 3 to n-2 | One point per page | S-04 (text + diagram / screenshot), S-05, S-06 (one stat), DG diagrams |
| n-1 | Proof: the closest real example | S-08 adapted (one stat) |
| n Closing | One call to action (follow, read the POV, book a call) + horizontal logotype | S-12 adapted |

- 6-10 pages. Page counter top-right (`3 / 8`) in eyebrow style.
- Max one dark (Pine Green or Charcoal) page in three, plus cover and closing.

### 6. Density and word budget
Max 30 words per page. Minimum text 32 px.

### 7. Content sources
As A-L02. Condensed POV carousels link the source essay in `content/pov/`.

### 8. Adaptation notes
Diagram pages max Level 2. Case-study carousels at intensity 2.

### 9. Production
Template set in Canva or HTML (T3.2 / T3.4). Export and naming per `print-and-production.md` section 1. The post text (A-L01 rules) summarises the carousel in 2-4 lines, because documents carry no alt text: the post text is the accessible version.

### 10. Checklist
- [ ] 6-10 pages; cover hook max 8 words; one point per page
- [ ] Max 30 words and min 32 px on every page
- [ ] Page counter; closing page has exactly one call to action
- [ ] PDF title set; file within size limit
- [ ] Post text summarises the carousel

### 11. Anti-patterns
15+ pages, a full deck re-exported, pages without a counter, a sales pitch on page 2, multiple calls to action.

### 12. Examples
None yet.

---

## A-L04 Event pre-announce and recap posts

### 1. ID and job
A-L04. Pre-announce: surface people at an event who were not on our target list. Recap: turn the event into a lesson people want to read.

### 2. Audience and use
Timing and copy rules: `playbooks/event-attendance.md` (pre-announce 5 days out; recap in week 1, names no one).

### 3. Format
Pre-announce: A-L01 text, optionally with an A-L02c statement card. Recap: A-L01 text with an A-L02e photo, or an A-L03 carousel of 3-5 learnings.

### 4. Intensity
3.

### 5. Structure
**Pre-announce card (A-L02c variant):**
```
 │ EYEBROW: SEE YOU AT        │
 │ {Event name}               │  display, Soft Mint on Pine Green or white on Charcoal (VIG event post)
 │ {City} · {dates}           │  Manrope 44 px, white
 │ Talking about: {2-3 topics}│  Manrope 40 px
 │ [logo]                     │
```
**Recap:** photo or carousel; learnings phrased as patterns, no attendee names, no logos of other companies without permission.

### 6. Density and word budget
As A-L02 / A-L03.

### 7. Content sources
Event details from `channels/events.md`; topics from `positioning/`.

### 8. Adaptation notes
DACH events: English unless the event language is German.

### 9. Production
Event card template (T3.2 / T3.4), one per event. Export and naming per `print-and-production.md` section 1.

### 10. Checklist
- [ ] Event name, city and dates correct (from the event's own site)
- [ ] Recap names no one and shows no third-party logos without permission
- [ ] Booking or landing link is the per-event URL (A-W01), not the homepage

### 11. Anti-patterns
"Excited to announce" with no reason to meet; selfies with badge lanyards as the only content; tagging every speaker.

### 12. Examples
None yet.

---

## A-L05 Profile banner and photo

### 1. ID and job
A-L05. Make every t.a.c profile look like one company at a glance.

### 2. Audience and use
Jay, every team member who posts, and the company page.

### 3. Format

| Asset | Size |
|-------|------|
| Personal banner | 1584 x 396 px (zones: `layout-patterns.md` 5.3) |
| Personal profile photo | Square, at least 400 x 400 px, per headshot spec `brand/foundation/imagery.md` 2.4 |
| Company page cover | 1128 x 191 px |
| Company page logo | 300 x 300 px, primary logomark app-icon tile (white mark on Forest Green, `brand/logos/interim/png/tac-app-icon-forest-512.png`) |

### 4. Intensity
3 (banners), 2 (company page cover).

### 5. Structure
- **Personal banner:** Pine Green background; Core Arches or Hero crop in Soft Mint at 30% in the left 40% (behind the profile photo zone, pattern only); right 60%: one line in Geist Bold 48-56 px, white or Soft Mint, derived from `positioning/one-liner.md`; small horizontal logotype bottom-right.
- **Team banners:** the same template for everyone; only the line may vary by role, and only from an approved list kept in this file once written.
- **Company cover:** Forest Green with Core Arches in Mint Green at 30%, white horizontal logotype with tagline, no other text (the cover is cropped differently on every device).

### 6. Density and word budget
Banner: one line, max 8 words.

### 7. Content sources
Line: `positioning/one-liner.md`. Photos: `brand/imagery/team-photos/`.

### 8. Adaptation notes
None; profiles are identical for all audiences.

### 9. Production
Banner template (T3.2). Check the mobile crop on a phone before publishing.

### 10. Checklist
- [ ] Current identity only (no blue legacy banners; see legacy sweep T6.5)
- [ ] Nothing important in the profile photo zone
- [ ] Headshot matches the team style

### 11. Anti-patterns
Personal banners with stock skylines, conference photos, lists of services or logos of clients.

### 12. Examples
None yet.

---

## Other LinkedIn artifacts

- **A-L06 Team member posts** and **A-L07 Hiring and culture posts:** P1, specified in T4.5. Until then: team members follow A-L01 to A-L03; hiring and culture posts follow the VIG hiring post (Forest Green, Core Arches, Soft Mint pill) at intensity 3-4 (`brand/adaptation.md`).
- **A-L08 Other social profiles:** P2 (T5.5).
