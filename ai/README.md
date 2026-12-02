---
title: AI instruction files (which file is for which tool)
type: ai-instructions
status: live
last_updated: 2026-12-02
owner: Jay
---

# AI Instruction Files

The brand rules are the same for every tool; the entry points differ. **No AI tool reads every file in this repo automatically.** Each tool loads a specific file (or none) on its own; everything else is read because those entry files tell the agent to read it, or because the person points the agent to it.

## Entry points by tool

| Tool | What it loads automatically (when configured) | What to do if it does not |
|------|-----------------------------------------------|---------------------------|
| **Claude Code** (CLI, VS Code extension) | `CLAUDE.md` at the repo root, which imports `AGENTS.md` and `AI_BRAND_INSTRUCTIONS.md` | Ask Claude to "read AI_BRAND_INSTRUCTIONS.md first" |
| **GitHub Copilot Chat / agent mode in VS Code** | `.github/copilot-instructions.md` (repository instructions) and matching `.github/instructions/*.instructions.md` files (by `applyTo` glob), if instruction files are enabled in your Copilot version; prompt files in `.github/prompts/` run on demand (`/brand-review`, `/new-deck`, `/social-post`) | Attach `AI_BRAND_INSTRUCTIONS.md` to the chat (`#file`) |
| **Copilot coding agent, OpenAI Codex, Cursor, Gemini CLI and other agents that support `AGENTS.md`** | `AGENTS.md` | Point the agent to `AGENTS.md` |
| **Claude.ai / ChatGPT / other chat apps (no repo access)** | Nothing | Paste or upload `AI_BRAND_INSTRUCTIONS.md`, the relevant element documents and `brand/tokens/*.json`; use `prompt-guidelines.md` |
| **Image generators** | Nothing | Use the prompt recipe in `brand/elements/imagery/ai-image-generation.md` (internal concepts only until D-05) |

Behaviour and setting names change between tool versions; verify in your tool that the entry file was loaded (ask the agent which instructions it is following).

## Files in this folder

| File | Purpose |
|------|---------|
| `workflow.md` | The AI design workflow, step by step, with gates |
| `prompt-guidelines.md` | How people should brief an AI on a brand task; prompt templates |
| `design-restrictions.md` | The complete never-list with reasons and replacements |
| `brand-compliance-checklist.md` | Tick-box self-check every agent runs before presenting |
| `design-review-checklist.md` | Application-specific review checks (human or AI reviewer) |
| `tasks/*.md` | Task-specific instructions: presentation, social post, document, print, web/UI, image generation, email signature, merchandise |
