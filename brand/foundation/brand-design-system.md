---
title: Brand design system (VIG transcription)
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, vig, logo, color, typography, iconography, patterns, imagery, applications]
source: "brand/tac-vig-2026-12.pdf (t.a.c Visual Identity Guidelines 2026, December edition: 22 numbered pages + cover, contents, 9 dividers, closing)"
supersedes: "brand/_archive/2026-11-previous-identity/foundation/brand-design-system.md"
---

# Brand Design System

The 2026-12 t.a.c Visual Identity Guidelines (VIG), read once and written down in full so nobody has to open the PDF again. If this file and the PDF ever disagree, the PDF wins and this file gets fixed.

This file is the **summary transcription**. Every element also has its own detailed rule document in `brand/elements/` (index: `brand/elements/README.md`). Exact values live in `design-tokens.md`.

**Provenance tags used in every foundation file:**

| Tag | Meaning |
|-----|---------|
| `[VIG]` | Stated in the VIG. Do not change without a new VIG. |
| `[Measured]` | Not stated, but measured from the VIG's own pages (vector geometry or pixel sampling on its 1920 x 1080 frames). House default until the designer confirms. |
| `[Repo]` | A decision made for this repo's work. Not in the VIG. Can be changed by the repo owner. |

Open questions are numbered `N-xx` and tracked in `NEEDS_CONFIRMATION.md` at the repo root. Visual reference frames from the PDF live in `reference/` (`vig-00-cover.jpg` to `vig-33-closing.png`, numbered by VIG frame).

**What changed from the previous identity:** everything visual. The 2026-11 identity (Pine Teal `#0E3F3A`, Fresh Mint, pastel secondaries, the `t`-in-a-tile logo, multi-colour ribbon patterns, motifs M1-M6, character illustration, googly-eye blobs) is **deprecated** and archived in `brand/_archive/2026-11-previous-identity/`. The brand model text, the typefaces (Geist and Manrope) and the minimum logo sizes carry over. Full list: `CHANGELOG.md`.

---

## 1. Brand model `[VIG]`

See `reference/vig-02-brand-model-divider.png`, `vig-03-tagline-purpose.png`, `vig-04-core-values.png`. Detailed rules: `brand/elements/foundation/`.

The VIG defines the brand model as "the core elements that shape the brand's identity, including its purpose, values, personality, and promise."

**Company name:** `tech.at.core` (lowercase, with dots). Short form in running text and footers: `t.a.c`. The VIG mock-ups also show `TechAtCore Pvt. Ltd.` as a legal entity line on the business card (N-32).

**Tagline:** *Tech that feels human.* The VIG sets it in three ways: sentence case with a full stop on the brand model page ("Tech that feels human."), title case with a full stop in the PDF text layer ("Tech That Feels Human."), and tracked capitals without a full stop in the logo lockup and on the diary (`TECH THAT FEELS HUMAN`). Canonical form for running text pending N-27; `[Repo]` until then use **"Tech that feels human."** in copy and the lockup artwork for the logo.

**Cover line:** "An identity for people shaping what comes next: confident, curious, and always in motion."

**Purpose:**
> We exist at the intersection of humanity and technology, where code meets character and innovation serves real lives. Our work connects advanced technology with real world needs, building products, platforms, and experiences shaped by a deep understanding of how people interact with technology in their everyday lives. This allows us to turn complex challenges into solutions that are structured, reliable, and easy to use.
>
> At tech.at.core, innovation is driven by purpose. Every line of code, interface, and system we create is designed to solve real problems and deliver lasting value for organisations and the people they serve.

**Core values** (shown around a fingerprint mark labelled "At Our Core"):

| # | Value | Statement |
|---|-------|-----------|
| 01 | Humanity First | People are never secondary to product. Every solution must improve lives, not complicate them. |
| 02 | Craftsmanship Matters | Details are respect. Precision is care. Quality is not an upgrade, it is the baseline. |
| 03 | Curious & Bold | We question assumptions. We explore fearlessly. We innovate with intention. |
| 04 | Simple Brilliance | Complex problems deserve elegant solutions. If it's not clear, it's not finished. |

The previous identity paired each value with a secondary colour and an icon. **The 2026-12 VIG does not.** Values are not colour-coded.

### How the brand model shows up in our GTM design `[Repo]`

Our buyers are CTOs, VPs of Engineering and Chief AI Officers. Read the values as design behaviour:

| Value | Design behaviour in collateral |
|-------|-------------------------------|
| Humanity First | Use the buyer's words, not our category language. Real people and calm, human-scale imagery over stock clichés. |
| Craftsmanship Matters | Alignment, spacing and type sizes follow the tokens exactly. A misaligned slide is a claim that we ship sloppy code. |
| Curious & Bold | One strong idea per page or slide. Big two-tone display type, confident white space. |
| Simple Brilliance | If a page needs a second read, cut it. Diagrams over bullet lists. Respect each artifact's word budget (`brand/artifacts/`). |

Positioning, personality, voice and tone are only partly defined by the VIG. What exists and what is missing: `brand/elements/foundation/` (N-29).

---

## 2. Logo `[VIG]`

See `reference/vig-06-logo-primary-logomark.png`, `vig-07-logo-horizontal.png`, `vig-08-logo-donts.png`. Detailed rules: `brand/elements/logo/`. Files: `brand/logos/`.

### 2.1 The mark

A lowercase **`t`** joined to a **`c`** that is split into two rounded segments (the "tc" of tech.at.core). In full colour the `t` is **Pine Green** and both `c` segments are **Forest Green** `[Measured]`. In the white version every part is white.

The previous `t`-in-a-rounded-tile logo is deprecated.

### 2.2 Logo family

| Version | VIG name | What it is | Use it for |
|---------|----------|-----------|-----------|
| **Primary logomark, full colour** | "Primary Black Logotype" (N-34) | Pine Green `t` + Forest Green `c`; shown on a white rounded tile | Light backgrounds. App icons, favicons, social avatars, compact spaces |
| **Primary logomark, white** | "Primary White Logotype" | White `tc` on a Forest Green rounded tile | Dark backgrounds |
| **Horizontal logotype** | "Horizontal logotype" | Mark + `tech.at.core` wordmark to its right | Wide layouts or limited vertical space. The VIG calls it "the preferred version" for those layouts |
| **Horizontal logotype with tagline** | "Horizontal logotype with tagline" | Horizontal logotype + `TECH THAT FEELS HUMAN` under the wordmark, tracked caps | Covers, closings, business cards, diary covers |

The VIG body text calls the compact version the "Primary Logomark" while its heading says "Primary Logotype" (N-34). This repo uses **logomark** for the mark alone and **horizontal logotype** for mark + wordmark.

`[Measured]` Colour use of the horizontal logotype: white on Forest Green (logo page, letterhead, social), white on Pine Green (business card front, diary), white on Charcoal (social), and full colour (Pine Green + Forest Green mark, Forest Green wordmark) on white (minimum-size example). No other colourways are shown (N-04).

`[Measured]` The mark inside the horizontal logotype is drawn with a shorter `t` ascender than the standalone logomark (aspect 0.92 vs 0.82). Use each lockup file as supplied; never swap marks between them (N-26).

### 2.3 Clearspace

| Version | Minimum clearspace on all sides |
|---------|--------------------------------|
| Primary logomark | **1/3 of the logo's width** (basis, mark alone or tile, pending N-03; `[Repo]` use the mark width) |
| Horizontal logotype | **1/2 of the logomark height (X)** |

No text, graphics or other visual elements enter the clearspace. That includes patterns and graphic elements.

### 2.4 Minimum size

| Version | Print | Digital |
|---------|-------|---------|
| Primary logomark | **10 mm (0.4 in) wide** | **45 px wide** |
| Horizontal logotype (with or without tagline) | **10 mm (0.4 in) wide** as printed in the VIG (N-02) | **120 px wide** |

`[Repo]` Until N-02 is answered, do not print the horizontal logotype below **30 mm** wide (at 10 mm the mark would be about 1.5 mm tall and the tagline unreadable); 30 mm is roughly the print equivalent of 120 px at screen viewing distance.

### 2.5 Don'ts `[VIG]`

1. Do not change the alignment of the logo (no re-arranging, re-spacing or re-proportioning the `t` and `c`).
2. Do not stylise the logo with outlines, glows or any other technique.
3. Respect the distance guidelines so each logo has enough breathing room.
4. Do not skew, rotate or stretch the logo.

`[Repo]` additions: never recolour (only the two approved colourways), never retype the wordmark in a font, never place the full-colour logo on Forest Green, Pine Green, Mint Green or busy photography, never use the deprecated `t`-tile logo. Full misuse list: `brand/elements/logo/logo-misuse.md`.

---

## 3. Colour `[VIG]`

See `reference/vig-10-colour-primary.png`, `vig-11-colour-secondary.png`. Detailed rules per colour: `brand/elements/colour/`. Exact values, roles and contrast: `design-tokens.md` sections 1-3.

The VIG: "Each color has a defined purpose and should be used according to the brand guidelines. Always use the approved color values."

### 3.1 Primary

| Name | Hex | RGB | Meaning (VIG) |
|------|-----|-----|---------------|
| **Forest Green** | `#00943C` | 0, 148, 60 | Growth, progress and forward-thinking innovation. Inspired by the vitality of nature: energy, optimism, possibility. Continuous evolution, collaboration, technology designed to create meaningful impact. |
| **Pine Green** | `#064B32` | 6, 75, 50 | Stability, clarity and grounded thinking. Inspired by evergreen landscapes: trust, confidence, lasting strength. Reliability, thoughtful decisions, sustainable growth. |

### 3.2 Secondary

The VIG: the secondary palette "brings balance, freshness, and versatility to the brand while complementing the primary greens."

| Name | Hex | RGB | Role (VIG) |
|------|-----|-----|------------|
| **Mint Green** | `#4EE796` | 78, 231, 150 | Vibrancy and energy; progress, creativity, innovation |
| **Soft Mint** | `#E9FFEF` | 233, 255, 239 | A light, calming touch; clarity and approachability |
| **Pure White** | `#FFFFFF` | 255, 255, 255 | Clean, open space for a refined experience |
| **Warm Off-White** | `#F4F1EE` | 244, 241, 238 | Clean, open space for a refined experience |
| **Charcoal** | `#252525` | 37, 37, 37 | Depth and contrast |
| **Graphite Grey** | `#686868` | 104, 104, 104 | A balanced neutral for supporting text, icons and subtle details |

CMYK and Pantone: **not provided** (N-01). See `design-tokens.md` 1.4.

### 3.3 How the VIG combines colour `[Measured]`

| Surface | Background | Headline | Body | Accent |
|---------|-----------|----------|------|--------|
| Section divider (dark) | Pine Green | Soft Mint display caps | Soft Mint / white | Soft Mint section number |
| Section divider (light) | Soft Mint, with Core Flow Ambient | Two-tone display: Charcoal + Forest Green | Charcoal | Forest Green section number |
| Content page | Pure White | Charcoal (H2 54 px) | Charcoal | Forest Green numbers; Graphite Grey 40% rules |
| Tagline panel | Pine Green, Core Flow lines in Soft Mint at 30% | White | n/a | n/a |
| Brand closing | Forest Green, Core Flow lines at low opacity | Soft Mint display caps | Soft Mint | n/a |
| Social post (brand) | Forest Green | White | Soft Mint | Soft Mint pill with Forest Green text |
| Social post (neutral) | Charcoal | White, last word in Soft Mint | White | Mint Green tag, Forest Green button |
| Letterhead | White page, Forest Green header band | Charcoal (Geist Bold) | Charcoal | Forest Green signature title |

The VIG renders a near-black `#080809` on some dark pages and headings; it is not a palette colour. Use Charcoal (N-05).

---

## 4. Typography `[VIG]`

See `reference/vig-13-type-geist.png`, `vig-14-type-manrope.png`, `vig-15-type-hierarchy.png`. Detailed rules: `brand/elements/typography/`. Font files: `brand/typography/files/`.

| Typeface | Role (VIG) | Weights shown in VIG specimens |
|----------|-----------|----------------------|
| **Geist** | Primary typeface. "Clean geometry, balanced proportions, and modern character reflect our technology-first approach while maintaining exceptional readability." Product interfaces, presentations, marketing. | X-Light, Light, Regular, Medium |
| **Manrope** | Secondary typeface. "Exceptional readability, clean aesthetics, and modern versatility." Brings clarity and warmth to **longer content**. | X-Light, Light, Regular, Medium |

### 4.1 Hierarchy `[VIG]`

| Hierarchy | Typeface | Size / line height | Weight |
|-----------|----------|--------------------|--------|
| Display / Hero | Geist | 120 / 120 px | ExtraBold |
| H1, Page title | Geist | 72 / 72 px | ExtraBold |
| H2, Section title | Geist | 54 / 54 px | Bold |
| H3, Subsection | Geist | 32 / 32 px | Bold |
| H4, Component title | Geist | 24 / 24 px | Bold |
| H5, Card heading | Geist | 20 / 20 px | Bold |
| Body Large | Manrope | 20 / 27 px | Regular |
| Body Regular | Manrope | 16 / 24 px | Regular |
| Body Small | Manrope | 14 / 21 px | Regular |

The hierarchy resolves the previous identity's gap (specimen showed only light weights): headings are **Geist Bold (700) and ExtraBold (800)**, body is **Manrope Regular (400)**. Black (900) is no longer used. Captions, buttons, labels, eyebrows and letter spacing are not specified (N-11, N-13); `[Repo]` values are in `design-tokens.md` 4.4.

Both typefaces are SIL OFL: free to install for Microsoft 365, upload to Canva and self-host on the web. Static files for every weight the system uses (ExtraLight to ExtraBold) are in `brand/typography/files/static/`.

---

## 5. Iconography `[VIG]`

See `reference/vig-17-icons.png`. Detailed rules: `brand/elements/iconography/iconography.md`. Reference artwork: `brand/icons/vig-reference/`.

- **Purpose:** "a consistent visual language that supports navigation, communication, and user understanding."
- **Style:** "clean outlines, balanced proportions, and a minimal visual style." Outline only. "Consistent stroke weight and spacing."
- **Grid:** **16 x 16 px**, with a keyline construction (circle + square) shown in the VIG.
- **Colour** `[Measured]`: Charcoal-like dark strokes on Soft Mint; white strokes on Forest Green.
- **Caps and joins** `[Measured]`: rounded.
- **Examples in the VIG:** home, search, location pin, leaf (sprout), mail, phone, music note, cursor arrow.
- **Stroke** `[Measured]`: about 1/16 of the icon size (N-14).

No icon library is named (N-16). `[Repo]` interim: Lucide (decision D-M4), stroke scaled to match the VIG examples.

---

## 6. Graphic patterns `[VIG]`

See `reference/vig-18-patterns-divider.png` to `vig-22-graphic-elements.png`. Detailed rules, one document per pattern: `brand/elements/patterns/`. Files: `brand/patterns/interim/`.

The VIG: "The graphic pattern is inspired by the organic flow of a human fingerprint, symbolizing individuality, connection, and trust. Combined with smooth geometric forms, it represents the harmony between advanced technology and human centric design, reinforcing the idea of technology that feels intuitive and personal."

**Construction `[Measured]`:** monoline ridges (single-colour lines of one weight, rounded ends) running as concentric, rounded-rectangle "stadium" loops around a small core, like a fingerprint. Lines break into segments at irregular points, as fingerprint ridges do. On a 1920 x 1080 frame the line is about 2.5-3 px and the line-to-line pitch about 24 px (gap about 8x the line weight).

The previous multi-colour ribbon Core Flow, its Focus variant and motifs M1-M6 are deprecated.

### 6.1 Primary patterns

| Pattern | VIG rule | Opacity |
|---------|----------|---------|
| **Pattern 1: Core Flow Hero** | "For high impact brand moments: covers, title slides and key visual sections." **One per layout.** | **100%** |
| **Pattern 2: Core Flow Ambient** | "A subtle background for slides, documents and web pages." "Never behind body text if it reduces contrast." | **10-15%** |

### 6.2 Supporting patterns

"Built from core flow with the same line weight, rounded ends and gap rhythm. Use them to add variety while staying in one family."

| Pattern | Concept (VIG) | Use (VIG) |
|---------|--------------|-----------|
| **Core Split** | The fingerprint cut and shifted | Campaign visuals, covers and announcements |
| **Core Arches** | Ridges rising as arches | Event backdrops, social posts and culture moments |
| **Core Corner** | A quarter fingerprint anchored in a corner | Framing slides, cards and product moments |

### 6.3 Graphic elements

"Small elements built from Core Flow for everyday assets: marks, frames, lines and accents. **Use one or two per layout.**"

| Element | Category (VIG) |
|---------|----------------|
| Mark Full | Marks |
| Mark Half | Marks |
| Mark Quarter | Marks |
| Bullet | Marks |
| Bracket Frame | Framing |
| Corner Accent | Framing |
| Number Holder | Framing |
| Pill Frame | Framing |
| Badge Seal | Accents |
| Border Strip | Lines |
| Underline | Lines |
| Wave Strip | Lines |

Detailed rules per element: `brand/elements/graphic-elements/`. Files: `brand/graphic-elements/interim/`.

### 6.4 Pattern colour `[Measured]`

| Background | Line colour | Opacity |
|------------|-------------|---------|
| Pure White | Forest Green | 100% (Hero, supporting patterns) or 10-15% (Ambient) |
| Soft Mint | Forest Green | about 10-15% (ambient on dividers) |
| Pine Green | Soft Mint | 30% |
| Forest Green | Mint Green | 30% (letterhead header), lighter green lines on social and closing |
| Charcoal | Grey lines (value not stated) | n/a (N-19) |

Graphic elements are drawn in black on the VIG page; in use they take one approved colour (N-18).

---

## 7. Imagery `[VIG]`

See `reference/vig-24-imagery.jpg`. Detailed rules: `brand/elements/imagery/`. Reference images: `brand/imagery/vig-reference/`.

"Consistent imagery creates a recognizable visual language, strengthens brand storytelling, and brings the idea of Tech that Feels Human to life across every brand touchpoint."

"Quiet architecture, deep nature and natural light. Our photography feels calm, considered and human."

| # | Principle | VIG description |
|---|-----------|-----------------|
| 01 | Natural light | Soft daylight through trees and glass. |
| 02 | Human scale | A single figure gives space a sense of size. |
| 03 | Built meets nature | Clean structures set inside living green. |
| 04 | Deep tones | Dark, rich greens. Never bright or saturated. |

The VIG imagery examples look like atmospheric renders; their source and licence are unknown, and whether AI-generated imagery is allowed on external material (decision D-05) is still open (N-21). Practical AI image rules: `brand/elements/imagery/ai-image-generation.md`.

The previous identity's character illustration and googly-eye blobs are deprecated. The 2026-12 VIG contains **no illustration style** beyond the pattern family (`brand/illustrations/README.md`).

---

## 8. Applications `[VIG]`

"Brand applications showcase how the visual identity is implemented consistently across various brand touchpoints." Detailed rules per application: `brand/elements/applications/`.

| Application | VIG frame | What the VIG shows `[Measured]` |
|-------------|-----------|-------------------------------|
| **Business cards** | `vig-26-app-business-cards.jpg` | Front: Pine Green, white horizontal logotype with tagline, fingerprint/arch lines in a lighter green at the lower right. Back: white, name in Geist Bold capitals over two lines, role, labelled contact lines (website, email, phone), company address block, full-colour logomark, a Forest Green and Mint Green strip along the bottom edge. |
| **Social media** | `vig-27-app-social-media.png` | 4:5 posts. Hiring post: Forest Green, white horizontal logotype top-left, Core Arches top-right, white Geist headline, Soft Mint subline and details, rule, URL and Soft Mint "Apply Now" pill. Event post: Charcoal, Mint Green "Tech Talks" tag, white headline with the last word in Soft Mint, Forest Green "Register Now" pill, Core Arches lower right, URL and handle. |
| **Letterhead** | `vig-28-app-letterhead.png` | Forest Green header band with white horizontal logotype left and arches at 30% Mint Green right; white page; date, salutation in Geist Bold, body in Manrope; signature with title in Forest Green; faint ghost letterform watermark (N-28); footer rule with website, email, city. |

VIG application copy: business cards combine "clean layouts, modern typography, and signature brand colors"; social media should "maintain a clean, professional, and recognizable visual style" with "consistent layouts, balanced spacing, and clear messaging".

---

## 9. Merchandise `[VIG]`

Detailed rules: `brand/elements/applications/merchandise-goodies.md`, `t-shirts.md`, `diary.md`.

| Item | What the VIG shows `[Measured]` |
|------|-------------------------------|
| **Goodies** | Two colourways of mug, tote bag and water bottle: Pine Green items with the white logomark; Soft Mint items with the full-colour logomark. Logomark only, centred, no wordmark. |
| **T-shirts** | Pine Green tee with the white logomark; Soft Mint tee with the full-colour logomark; small, left chest. |
| **Diary** | Pine Green hardcover with rounded corners and a ribbon marker; `TECH THAT FEELS HUMAN` in tracked capitals top-centre; fingerprint/arch lines lower right; small white horizontal logotype lower left. VIG: "clean layouts, premium materials, and consistent brand elements". |

---

## 10. Brand expression: every piece should feel like us `[Repo]`

Correct is not enough. Every piece we make should give the reader a moment of recognition. The VIG gives us the means: the fingerprint pattern (the human behind the technology), confident two-tone display type, the two greens and calm, deep-toned imagery.

### 10.1 The rules

1. **One graphic brand moment per surface.** Every page, slide side or card side at intensity 2 and above carries exactly one Core Flow Hero, supporting pattern or full-colour field as its signature, plus at most **one or two** graphic elements (VIG rule). Core Flow Hero is **one per layout** (VIG rule).
2. **Meaning before decoration.** Choose the pattern for what it says: Hero for a brand moment, Split for change and announcements, Arches for events and culture, Corner to frame content.
3. **Calm where people read, bold where they look.** Text sits on flat colour; patterns live at the edges, bleeding off the page. Ambient pattern never reduces text contrast (VIG rule).
4. **Two-tone display headlines** are the typographic signature: one word or phrase in the main colour, the key word in the accent, e.g. "BRAND **MODEL.**", "TABLE OF **CONTENTS**". Display size only. Accent by background (contrast-checked): on Pure White / Soft Mint / Warm Off-White, Charcoal + **Forest Green**; on Charcoal, white or Soft Mint + **Forest Green** (VIG cover, merchandise divider); on Pine Green, Soft Mint + **Mint Green** (Forest Green on Pine Green is 2.57:1, too low even for display); on Forest Green, single colour (Soft Mint or white).
5. **Restraint is the luxury.** Forest Green leads, Pine Green grounds, Mint Green is a small accent, neutrals do the rest. Nothing that needs explaining.
6. **Real people, real proof.** Warmth comes from the fingerprint, human-scale imagery and the buyer's own words, never from stock clichés.
7. **Make print tactile.** Heavy stock, matte or soft-touch finish; spot UV or foil only on the logomark or pattern lines, never on text (N-22).
8. **Plain words, no jargon.** Buyer-facing copy avoids insider terms and unexplained acronyms. Never print instructions meant for our team on a buyer's copy.
9. **Text and patterns never touch.** If a folio, caption or label would land on pattern lines, move the pattern or drop the element.
10. **Precision to the pixel is a must.** The full standard and method are in `design-rules.md` section 7; no piece ships until it passes.

### 10.2 How intensity changes the brand moment

| Intensity | Brand moment |
|-----------|--------------|
| 1 Sober | None. The logo and clean typography are enough |
| 2 Professional | Covers and closing pages only: Core Flow Hero or a supporting pattern; Ambient behind section openers |
| 3 Expressive | Every surface: patterns, two-tone display type, Forest Green and Pine Green fields, atmospheric imagery |
| 4 Playful | Everything in 3, with Core Arches and bolder colour fields for culture and hiring (no illustration style exists in the 2026-12 VIG) |
