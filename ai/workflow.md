---
title: AI design workflow
type: ai-instructions
status: live
last_updated: 2026-12-02
owner: Jay
---

# AI Design Workflow

Every AI design task runs through these six stages. Stages 1-3 happen before any file is created.

```
1 BRIEF -> 2 READ -> 3 PLAN -> 4 BUILD -> 5 CHECK -> 6 REPORT
             ^                              |
             +---------- fix failures ------+
```

## 1. Brief

Confirm or infer, and write down:

| Field | Example | Source |
|-------|---------|--------|
| Artifact | A-L02 LinkedIn image | `brand/artifacts/README.md` catalogue |
| Audience / persona | `cto` | `brand/adaptation.md` section 6 |
| Stage | awareness | `brand/adaptation.md` section 3.2 |
| Geo / language | `in` / `en` | `brand/adaptation.md` section 8 |
| Intensity | 3 | resolution order, `brand/adaptation.md` section 2 |
| Format | 1080 x 1350 | artifact spec |
| Content source | GTM repo `proof/`, `positioning/` | composition file |

**Gate:** if artifact, audience or content source is unknown and cannot be inferred, ask before building.

## 2. Read

In this order: `brand/foundation/README.md` -> `brand/foundation/design-rules.md` -> the `ai/tasks/` file -> the application document in `brand/elements/applications/` -> every element document for elements you will use -> the artifact spec in `brand/artifacts/` -> `NEEDS_CONFIRMATION.md` items referenced by those documents.

## 3. Plan

Write a short plan before building:

- Template / layout ID (`brand/foundation/layout-patterns.md`)
- Surfaces and their colours (from roles in `design-tokens.md` section 2)
- The brand moment per surface (which pattern, or none at intensity 1)
- Graphic elements (max two per layout)
- Type roles and sizes per text block
- Assets with file paths
- Interim rules (`N-xx`) you will rely on

**Gate:** if the plan needs a value that is neither in the tokens nor in an interim rule, stop and ask.

## 4. Build

- Start from the generator or template if one exists (`brand/templates/README.md`).
- Use tokens and asset files only. No raw hex, no redrawn artwork.
- Content from data files and sources; placeholders in `{braces}` for anything unsourced.

## 5. Check

Run `ai/brand-compliance-checklist.md` and the application section of `ai/design-review-checklist.md`. For print PDFs run `check_layout.py`. Render and look at the result (screenshot or PDF) at 100% and 300%.

**Gate:** fix every failure, or report it as a known exception with the reason.

## 6. Report

Present the result with the compliance report (`AI_BRAND_INSTRUCTIONS.md` section 4).
