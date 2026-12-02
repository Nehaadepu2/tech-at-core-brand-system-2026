---
title: Boilerplates (company facts and contact blocks)
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, boilerplate, contact, company-facts, data]
---

# Boilerplates

Where company facts and people's contact details live, and the rules for using them. **Insert from the data files; never type these from memory.** When a value changes, change it in the data file and regenerate the artifacts that use it.

## 1. Data files (the single source)

| Data | File | Used by |
|------|------|---------|
| **People**: name (first name first), role, email, phone, WhatsApp, LinkedIn, booking link, headshot | `brand/data/people.json`, one entry per person, keyed by slug (`firstname-lastname`) | Business cards, booklet and one-pager contact blocks, signatures, landing pages |
| **Company and products**: name, tagline, footprint, website, client line, legal entities, web links, niha (line, URL, lead) | `brand/data/company.json` | Every generated artifact |
| **Event facts**: name, venue, dates, attendees (slugs), primary contact, campaign tag, quantities | `channels/events/<event>/event.json` | That event's print kit and landing page |

An empty string means "not known yet"; company values carry a `status`. Generators refuse to produce print files while a referenced value is empty (output stays DRAFT).

### How to

- **Add a person:** add an entry to `brand/data/people.json` (copy an existing one). To give them event cards, add their slug to that event's `attendees` in `event.json`. Nothing else changes.
- **Change a phone number, title or link:** edit `people.json`, then re-render (`brand/templates/README.md`).
- **Change the contact on booklets and one-pagers:** set `primary_contact` in `event.json`.
- **Name order:** first name first, everywhere (`Sanjana Mudiganti`, `Lekha Manchala`). Use `display_name` only if the printed name must differ.

### Who is in the file (2026-11-15)

| Slug | Name | Role | Complete |
|------|------|------|----------|
| `jay` | Jay | CEO | no: surname, email, phone, LinkedIn missing |
| `sanjana-mudiganti` | Sanjana Mudiganti | Chief of Staff | yes (no booking link; LinkedIn used for QR) |
| `lekha-manchala` | Lekha Manchala | Head of Product & Innovation, leads niha | yes (no booking link; LinkedIn used for QR) |

### Values seen in the 2026-12 VIG mock-ups (not confirmed)

The VIG business card, letterhead and social posts show `hello@techatcore.com`, `www.techatcore.com`, `@tech.at.core`, `TechAtCore Pvt. Ltd.` and a Hyderabad (Madhapur, HITECH City) address. They are recorded in `company.json` under `seen_in_vig_mockups` with status `needs-confirmation` (N-22, N-32). Generators must not print them until Jay moves them into the confirmed fields. The VIG phone number `+91 98300 00000` is a placeholder; never use it.

## 2. Company descriptions

These are positioning, so they are **owned by `positioning/`**. This section only points to the approved versions so artifacts know where to pull from.

| Length | Source | Status |
|--------|--------|--------|
| One line | `positioning/one-liner.md` | drafted, awaiting approval |
| 25 words | `positioning/elevator-pitches.md` | not written yet |
| 50 words | `positioning/elevator-pitches.md` | not written yet |
| Long (500-800 words) | `positioning/narrative.md` | not written yet |

## 3. Rules

- Phone numbers in international format (`+49 ...`, `+1 ...`, `+91 ...`) on all material.
- QR codes go to a person's booking link if they have one, otherwise their LinkedIn profile (computed by the generator).
- One booking link per person. Event material uses the per-event landing URL instead when one exists, for attribution (`playbooks/event-attendance.md`).
- Legal entity and imprint follow the buyer's geo on proposals, SOWs and EU web pages.
- Company values whose `status` says *verify* or *open* cannot be printed until confirmed.
