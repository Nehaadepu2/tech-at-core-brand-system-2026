#!/usr/bin/env python3
"""Validate the brand repository.

Checks:
  JSON      every *.json parses
  TOKENS    brand/templates/html/build_tokens.py --check passes (MD tables = CSS = JSON)
  LINKS     markdown links and backticked repo paths resolve (outside brand/_archive/)
  OBSOLETE  superseded identity terms only appear in deprecation context (outside brand/_archive/)
  HEX       hex colours in active docs and code are palette colours or documented non-tokens
  EMDASH    no em dash characters anywhere (organisation rule)
  ELEMENTS  element documents have frontmatter, an element_id and ordered section numbers incl. 14
  YAML      markdown frontmatter parses (only if PyYAML is installed; skipped otherwise)
Usage: python3 scripts/validate_repo.py        (exit 1 on any failure)
No third-party dependencies.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "brand" / "_archive"
TEXT_EXT = {".md", ".json", ".py", ".css", ".html", ".svg", ".txt", ".gpl"}
EXTERNAL = ("positioning/", "proof/", "slide-db/", "content/", "playbooks/", "channels/", "recipes/", "reference/niha",
            "conventions.md", "context.md", "map.md", "_archive/legacy-collateral", "pitches/", "ux/foundation")
REPO_ROOTS = ("brand/", "ai/", "scripts/", ".github/", ".vscode/")
ROOT_FILES = {"README.md", "AGENTS.md", "CLAUDE.md", "AI_BRAND_INSTRUCTIONS.md", "CHANGELOG.md", "ASSET_INVENTORY.md",
              "BRAND_RULES_COVERAGE.md", "NEEDS_CONFIRMATION.md"}
PALETTE = {"#00943C", "#064B32", "#4EE796", "#E9FFEF", "#FFFFFF", "#F4F1EE", "#252525", "#686868"}
NON_TOKENS = {"#080809", "#1E1C1A", "#F6FFF8", "#FAFFFB", "#0E3F3A", "#D2D2D2", "#0A0A0A", "#082414", "#000000", "#777777",
              "#5D5D5D"}  # documented in design-tokens.md 1.2 or used as neutral preview backgrounds
OBSOLETE = ["Pine Teal", "pine-teal", "Fresh Mint", "fresh-mint", "Soft Sky", "soft-sky", "Golden Apricot", "golden-apricot",
            "Sage Mist", "sage-mist", "Lavender Haze", "lavender-haze", "Earth Walnut", "earth-walnut", "Mint Tint",
            "mint-tint", "Ghost Teal", "ghost-teal", "Core Flow Focus", "googly", "Canvas", "Cream"]
MOTIF = re.compile(r"\bM[1-6]\b")
CONTEXT = re.compile(r"deprecat|supersed|archiv|never|not |no |previous|2026-11|legacy|old|history|historic|removed|replac|instead|was |were |avoid|leftover|frozen|forbid|must not|don't|do not|\bvs\b|banned", re.I)
FUTURE = re.compile(r"planned|\(T\d|\bT\d\.\d|to be (built|rebuilt|created)|\(create\)|future|target tree|not yet", re.I)
SKIP_OBSOLETE_FILES = {"CHANGELOG.md", "scripts/validate_repo.py"}

problems = []


def rel(p):
    return str(p.relative_to(ROOT))


def active_files():
    for p in ROOT.rglob("*"):
        if p.is_file() and ARCHIVE not in p.parents and ".git" not in p.parts and "__pycache__" not in p.parts:
            yield p


def check_json():
    n = 0
    for p in active_files():
        if p.suffix == ".json":
            n += 1
            try:
                json.loads(p.read_text(encoding="utf-8"))
            except Exception as e:
                problems.append(("JSON", rel(p), str(e)))
    for p in ARCHIVE.rglob("*.json"):
        n += 1
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            problems.append(("JSON", rel(p), str(e)))
    return n


def check_tokens():
    r = subprocess.run([sys.executable, "-I", str(ROOT / "brand/templates/html/build_tokens.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        problems.append(("TOKENS", "brand/foundation/design-tokens.md", r.stdout.strip()))


def resolve(md: Path, target: str):
    target = target.split("#", 1)[0].strip()
    if not target:
        return True
    if target.startswith(("http://", "https://", "mailto:")):
        return True
    cands = [md.parent / target, ROOT / target]
    return any(c.exists() for c in cands)


def check_links():
    n = 0
    for p in active_files():
        if p.suffix != ".md":
            continue
        text = p.read_text(encoding="utf-8")
        for m in re.finditer(r"\]\(([^)\s]+)\)", text):
            n += 1
            if not resolve(p, m.group(1)):
                problems.append(("LINKS", rel(p), f"markdown link not found: {m.group(1)}"))
        for m in re.finditer(r"`([^`\s]+)`", text):
            t = m.group(1).rstrip(".,;:)").split("#", 1)[0]
            line = text[text.rfind("\n", 0, m.start()) + 1:text.find("\n", m.end())]
            if FUTURE.search(line):
                continue
            if any(ch in t for ch in "<>{}*|$") or "..." in t or t.endswith("/-"):
                continue
            is_repo = t.startswith(REPO_ROOTS) or t in ROOT_FILES
            if not is_repo or t.startswith(EXTERNAL) or any(t.startswith(r + e) for r in REPO_ROOTS for e in EXTERNAL):
                continue
            if "_archive/legacy-collateral" in t:
                continue
            n += 1
            if not (ROOT / t).exists() and not (p.parent / t).exists():
                problems.append(("LINKS", rel(p), f"path not found: {t}"))
    return n


def check_text():
    for p in active_files():
        if p.suffix not in TEXT_EXT:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        r = rel(p)
        if chr(0x2014) in text:
            problems.append(("EMDASH", r, f"{text.count(chr(0x2014))} em dash(es)"))
        if p.suffix in {".md", ".py", ".css", ".html"} and r not in SKIP_OBSOLETE_FILES:
            for i, line in enumerate(text.splitlines(), 1):
                hits = [t for t in OBSOLETE if t in line] + (["M1-M6 motif"] if MOTIF.search(line) and "motif" in line.lower() else [])
                if hits and not CONTEXT.search(line):
                    problems.append(("OBSOLETE", f"{r}:{i}", f"{', '.join(hits)}: {line.strip()[:90]}"))
        if p.suffix in {".md", ".css", ".html", ".py"} and r not in {"scripts/validate_repo.py"}:
            for i, line in enumerate(text.splitlines(), 1):
                for h in re.findall(r"#[0-9A-Fa-f]{6}\b", line):
                    hu = h.upper()
                    if hu not in PALETTE and hu not in NON_TOKENS and not CONTEXT.search(line):
                        problems.append(("HEX", f"{r}:{i}", f"{h} is not a palette colour: {line.strip()[:80]}"))


def check_elements():
    n = 0
    for p in sorted((ROOT / "brand/elements").rglob("*.md")):
        if p.name in ("README.md", "_TEMPLATE.md"):
            continue
        n += 1
        t = p.read_text(encoding="utf-8")
        if not t.startswith("---") or "element_id:" not in t.split("---")[1]:
            problems.append(("ELEMENTS", rel(p), "missing frontmatter or element_id"))
        nums = [int(x) for x in re.findall(r"^## (\d+)\. ", t, re.M)]
        if nums != sorted(nums) or len(nums) != len(set(nums)):
            problems.append(("ELEMENTS", rel(p), f"section numbers out of order: {nums}"))
        if 14 not in nums:
            problems.append(("ELEMENTS", rel(p), "no section 14 (AI design instructions)"))
    return n


def check_yaml():
    try:
        import yaml
    except ImportError:
        print("note: PyYAML not installed, frontmatter check skipped")
        return 0
    n = 0
    for p in active_files():
        if p.suffix == ".md":
            t = p.read_text(encoding="utf-8")
            if t.startswith("---"):
                n += 1
                try:
                    yaml.safe_load(t.split("---")[1])
                except Exception as e:
                    problems.append(("YAML", rel(p), str(e).splitlines()[0]))
    return n


def main():
    nj = check_json()
    ny = check_yaml()
    check_tokens()
    nl = check_links()
    check_text()
    ne = check_elements()
    for kind, where, msg in problems:
        print(f"{kind:9s} {where}: {msg}")
    print(f"\nchecked {nj} JSON files, {ny} frontmatters, {nl} links/paths, {ne} element documents")
    print("OK: repository valid" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
