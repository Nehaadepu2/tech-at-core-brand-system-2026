---
title: Brand compliance checklist (run before presenting any design)
type: ai-instructions
status: live
last_updated: 2026-12-02
owner: Jay
---

# Brand Compliance Checklist

Run every item. Mark pass, fail (with fix) or n/a. Report the result in the compliance report (`AI_BRAND_INSTRUCTIONS.md` section 4).

## Process
- [ ] Read `brand/foundation/README.md`, `design-rules.md`, the task file and every relevant element document
- [ ] Brief recorded: artifact, persona, stage, geo, intensity, template
- [ ] Every missing spec handled by a named interim rule (`N-xx`) or a question to the person

## Colour
- [ ] Only the 8 palette colours, referenced as tokens; no tints, gradients or off-palette hex
- [ ] Every text/background pair passes (`brand/tokens/contrast.json`): body 4.5:1, large 3:1
- [ ] No Mint Green text on light; no small text on Forest Green; no Forest Green body text
- [ ] Mint Green under about 5% of the surface; one brand field per surface

## Typography
- [ ] Geist and Manrope only (Geist Mono for code); weights from the token list
- [ ] Sizes from the scale for the medium; minimums met (web 14 px, slide 20 px, social 28 px, print 6.5 pt / body 8.5 pt)
- [ ] Left-aligned body text; headings state the point; display caps only at display size

## Logo
- [ ] File from `brand/logos/`; correct version for the space; correct colourway for the background
- [ ] At or above minimum size; clearspace empty; not altered in any way
- [ ] One logo per surface (partner logos separate and equal optical height)

## Patterns and graphic elements
- [ ] Official files only; uniform scale; approved colourway and opacity
- [ ] At most one Core Flow Hero; Ambient 10-15%; at most two graphic elements
- [ ] No text on pattern lines; patterns bleed off an edge; logo clearspace free

## Icons and imagery
- [ ] Outline icons, one set, stroke = size/16, one colour
- [ ] Imagery meets natural light, human scale, built meets nature, deep tones (or documentary rules)
- [ ] No stock clichés; no AI images on external material; rights and consent recorded

## Layout
- [ ] Built on the named template or grid; margins and safe zones respected
- [ ] Spacing from the scale; alignment exact; one idea per surface; white space kept
- [ ] Intensity elements allowed (`brand/adaptation.md` section 4)

## Content and accessibility
- [ ] Facts from `proof/` and `brand/data/`; placeholders in `{braces}` for anything unsourced
- [ ] Alt text written; colour never the only signal; reading order logical
- [ ] No em dashes; plain words; no jargon

## Output
- [ ] Rendered and visually checked at 100% and 300%
- [ ] File named per `brand/foundation/print-and-production.md`
- [ ] Compliance report included
