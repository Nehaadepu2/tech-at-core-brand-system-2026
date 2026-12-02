---
title: Email artifact specs
type: brand
status: live
last_updated: 2026-12-02
owner: Jay
tags: [brand, artifacts, email, signature, outbound]
---

# Email Artifact Specs

How our emails look. Short version: **email is text.** The brand shows up in the signature and in what we link to, not in HTML decoration. Follows the standard spec structure in `README.md`.

---

## A-E01 Email signature

### 1. ID and job
A-E01. Identify the sender and give one way to take the next step, consistently for everyone.

### 2. Audience and use
Every email from every team member, internal and external.

### 3. Format
HTML table, max width 600 px; also a plain-text fallback.

### 4. Intensity
1.

### 5. Structure

```
 {Name}                         Arial bold 14 px, Charcoal #252525
 {Role} · tech.at.core          Arial 13 px, Graphite Grey #686868
 {phone} · {booking link text}  Arial 13 px, Pine Green #064B32 link, underlined
 [logomark 45 px]               PNG at 2x (90 px source), alt="tech.at.core"
```

- System font stack (Arial, Helvetica, sans-serif): Geist and Manrope are not reliable in email clients.
- Logomark at **45 px**, the digital minimum; never smaller. Hosted image, not embedded attachment.
- Optional fourth line during events: `Meet me at {event} · {dates}` linking to the event page (A-W01). Remove after the event.
- Plain-text fallback: the same lines without the logo.

### 6. Density and word budget
Max 4 lines plus the logo.

### 7. Content sources
All values from `brand/boilerplates.md` (person contact block). Tagline is not repeated in the signature.

### 8. Adaptation notes
Phone in international format. No language variants.

### 9. Production
One HTML template per person in `brand/templates/` (named per `brand/templates/README.md`), generated from boilerplates. Tested in Gmail, Outlook (desktop and web) and Apple Mail, light and dark mode.

### 10. Checklist
- [ ] Values from boilerplates; phone international
- [ ] Logo 45 px, alt text set, renders in dark mode
- [ ] No more than 4 lines

### 11. Anti-patterns
Social icon walls, banners, quotes, legal disclaimers longer than the email, animated GIFs, multiple phone numbers, the legacy blue logo.

### 12. Examples
None yet.

---

## A-E03 Outbound and follow-up email

### 1. ID and job
A-E03. Start or continue a conversation with a specific person. It should read like a note from a person, because it is one.

### 2. Audience and use
Cold and warm outbound (`playbooks/cold-outbound.md`, planned), event follow-ups (`playbooks/event-attendance.md`), meeting follow-ups (`recipes/follow-up-writer.md`, planned).

### 3. Format
**Plain text** (decision D-M8 in `brand/design-system-plan.md`). The only formatting is line breaks and, where useful, a short list with hyphens.

### 4. Intensity
n/a (no design). The signature (A-E01) is the only brand element.

### 5. Structure
Subject (specific, max about 7 words) → greeting → why you, why now (one line referencing something real) → the point (2-4 short lines) → one ask → signature.

### 6. Density and word budget
First touch: under 120 words. Follow-ups: under 80 words.

### 7. Content sources
Claims from `proof/`; positioning from `positioning/`; the prospect's context from `accounts/`.

### 8. Adaptation notes
German-language outreach only for DACH contacts who write to us in German (D-04 open).

### 9. Production and attachments
- No images, no HTML templates, no tracking pixels in a first touch.
- **Link rather than attach** where possible: event page (A-W01), case study screen PDF (A-P04), POV essay. If attaching, use screen PDFs only (never print files) and name them per `print-and-production.md` section 1.
- Links written as words ("the two-page case study on {topic}") or a plain short URL, never "click here".

### 10. Checklist
- [ ] Plain text; one ask
- [ ] Under the word budget
- [ ] References something specific to the person
- [ ] Attachments are screen PDFs; claims traced

### 11. Anti-patterns
HTML newsletters sent as personal email; image banners; multiple asks; "just following up" with nothing new.

### 12. Examples
None yet.

---

## Other email artifacts

- **A-E02 Newsletter** and **A-E04 Event and dinner invitations:** P1 (T4.5). Until then: newsletter header per the catalogue entry in `brand/artifacts/README.md`; body text-first.
