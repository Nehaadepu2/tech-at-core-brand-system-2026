---
title: Web artifact specs
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, artifacts, web, landing-page, events, qr]
---

# Web Artifact Specs

How our web pages look and are built. Follows the standard spec structure in `README.md`. Tokens: `brand/foundation/design-tokens.md` (screen scale 4.5, CSS block section 9).

---

## A-W01 Per-event landing page

### 1. ID and job
A-W01. The page every event QR code and event link points to. It turns a hallway conversation into a booked follow-up and makes every scan attributable to the event (`playbooks/event-attendance.md`).

### 2. Audience and use
People we met at an event, scanning a business card (A-R03) or booklet (A-R01) on their phone, often minutes after the conversation; and people who saw the pre-announce post (A-L04). One page per event, live from the pre-announce until about 30 days after.

### 3. Format
Single mobile-first web page.

| Property | Value |
|----------|-------|
| URL | `{domain}/{event-slug}` (domain is an open value in `brand/boilerplates.md`; slug kebab-case, e.g. `rise-of-ai-2027`) |
| Design width | 375 px first; scales to 1280 px max content width |
| Weight | Under 1 MB total on first load, images included |
| Speed | Largest content visible in under 2.5 s on a 4G phone |
| Fonts | Geist and Manrope, self-hosted `woff2`, subset, `font-display: swap`; system fallback per tokens |

### 4. Intensity
3. Event pages are awareness-to-consideration and should feel like the booklet in your hand.

### 5. Structure (mobile order, top to bottom)

```
 ┌───────────────────────┐
 │ [logo]                │  horizontal logotype, white, on Pine Green header
 │ SEE YOU AT / MET AT   │  eyebrow, Soft Mint
 │ {Event name}          │  `type.display` (scaled to fit 2 lines), Soft Mint + Mint Green accent
 │ {City} · {dates}      │  white
 │ [ Book 30 minutes ]   │  primary button
 ├───────────────────────┤
 │ Why we are here       │  2-3 lines, Soft Mint section
 │ • {talking point 1}   │  3 points max, from positioning
 │ • {talking point 2}   │
 │ • {talking point 3}   │
 ├───────────────────────┤
 │ Proof                 │  one S-08-style case card with one stat
 ├───────────────────────┤
 │ [Jay photo] Jay, CEO  │  contact block from boilerplates
 │ email · LinkedIn      │
 │ [ Book 30 minutes ]   │  repeated
 │ [ Download booklet ]  │  secondary button, booklet screen PDF
 ├───────────────────────┤
 │ footer: imprint ·     │  legal links, small
 │ privacy · ©           │
 └───────────────────────┘
```

**Components:**
- Header: Pine Green (or white), Core Split / Core Arches cropped right on desktop only; mobile drops the pattern.
- **Primary button:** Forest Green fill, white Manrope 700 text at 19 px+ (large text 3.96:1), `radius.pill`, min height 48 px, full width on mobile; on a Pine Green header use a Soft Mint fill with Pine Green text. Focus state: 3 px Pine Green outline offset 2 px (Mint Green on dark).
- **Secondary button:** transparent, 2 px Pine Green border, Pine Green text, `radius.pill`.
- Links: Pine Green, underlined (Mint Green on dark).
- Sections alternate Pine Green header, Soft Mint, white. No more than one dark section after the header. Visual rules: `brand/elements/applications/landing-pages.md`.
- Desktop (above 768 px): header splits into text left / Jay photo right; proof card and contact sit side by side.

### 6. Density and word budget
Under 150 words on the whole page. Headline max 6 words. Each talking point max 12 words.

### 7. Content sources
Event name, city, dates: the event's own website (checked), logged in `channels/events.md`. Talking points: `positioning/` and the pre-announce post. Proof: `proof/case-studies/`. Contact and legal URLs: `brand/boilerplates.md`. Booklet: the RGB screen export of A-R01.

### 8. Adaptation notes
- DACH events: English page by default; a German version only if the event language is German (D-04 open).
- Imprint and privacy links per geo of the legal entity running the page (`brand/boilerplates.md`). An imprint (Impressum) is required for German web presence.

### 9. Production and tracking
- Built from the HTML template (`brand/templates/html/`, T3.4) with a per-event data file; no page builders that cannot meet the weight budget.
- **QR codes** point to the short URL with tracking: `{domain}/{event-slug}?utm_source={card|booklet|onepager}&utm_medium=print&utm_campaign={event-slug}`. One QR variant per print piece so we know which piece was scanned.
- Social and email links use `utm_medium=social` / `email`.
- **Booking button** goes to the booking link from `brand/boilerplates.md`, with the event slug passed if the booking tool supports it.
- **Analytics:** privacy-friendly, cookieless analytics preferred. If any tool sets non-essential cookies, a consent banner is required before it runs (GDPR / ePrivacy). Record which tool in `channels/events.md`.
- Open Graph image: 1200 x 627 event card (A-L02c layout).
- Kill or redirect the page to the homepage 30 days after the event; keep the data.

### 10. Checklist
- [ ] Event name, city and dates checked against the event's site
- [ ] Loads under 1 MB; tested on a real phone over mobile data
- [ ] Booking link works and is tagged; booklet PDF is the screen export
- [ ] QR variants per print piece with correct UTM values; tested on two phones
- [ ] Imprint and privacy links present; consent banner if any cookies are set
- [ ] Alt text on Jay's photo and proof image; button text says what happens
- [ ] Open Graph image set

### 11. Anti-patterns
Pointing QR codes at the homepage (loses attribution); a full website menu on the page; autoplay video; a form asking for ten fields instead of a booking link; tracking pixels without consent.

### 12. Examples
None yet.

---

## Other web artifacts

- **A-W02 Gated download landing page** and **A-W03 Website pages:** P2, specified in T5.6.
- **A-O02 Product Hunt launch kit:** P2, after decision D-01.
