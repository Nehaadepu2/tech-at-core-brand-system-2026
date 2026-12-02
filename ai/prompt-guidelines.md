---
title: AI prompt guidelines for brand work
type: ai-instructions
status: live
last_updated: 2026-12-02
owner: Jay
---

# AI Prompt Guidelines

How to brief Claude, Copilot or another AI on a tech.at.core design task so the result is on-brand the first time.

## 1. Always include

1. **The rule source:** "Follow AI_BRAND_INSTRUCTIONS.md in the tech-at-core-brand-system-2026 repo." (In chat apps without repo access, attach it plus the element documents you need and `brand/tokens/colors.json`, `typography.json`.)
2. **The artifact and its ID** (from `brand/artifacts/README.md`), the format and the intensity.
3. **The audience** (persona key) and stage.
4. **The content** or where it comes from; say explicitly which numbers are approved.
5. **What output you want** (HTML file, JSON content for a generator, PowerPoint, critique only).
6. **"Include the compliance report."**

## 2. Templates

**New design**

```
Follow AI_BRAND_INSTRUCTIONS.md.
Create: {artifact ID and name}, {format}, intensity {n}, for {persona} at {stage}.
Content: {text or file}. Approved numbers: {list or "none, use placeholders"}.
Use template {S-xx or application document}. Output: {file type}.
Use only tokens and asset files from the repo. Include the compliance report.
```

**Edit an existing design**

```
Follow AI_BRAND_INSTRUCTIONS.md. Change only {what}. Keep everything else.
After the change, re-run the brand compliance checklist and report.
```

**Review**

```
Review {file} against ai/brand-compliance-checklist.md and the {application} section of
ai/design-review-checklist.md. List failures with rule file and section, and the smallest fix.
```

**Image (internal concept only until D-05)**

```
Use the prompt recipe in brand/elements/imagery/ai-image-generation.md.
Subject: {built meets nature scene}. Ratio {16:9 | 4:5}. Label the output "AI concept".
```

## 3. Do not

- Ask for "something more modern / fun / colourful" without naming the rule to bend; the AI will invent colours.
- Paste screenshots of the VIG and ask the AI to match them by eye; point to the extracted assets and tokens.
- Ask the AI to "recreate the logo" or "make a version of the pattern"; ask it to place the files.
- Accept output that lacks the compliance report.

## 4. Good and bad prompt

| Bad | Good |
|-----|------|
| "Make a LinkedIn post about our AI work, make it pop." | "Follow AI_BRAND_INSTRUCTIONS.md. Create A-L02c statement post, 1080 x 1350, intensity 3, persona cto, awareness. Text: 'Most AI pilots stall at the same four gates.' Charcoal background, Core Arches bottom-right, white logotype top-left. Output: one HTML file. Include the compliance report." |
