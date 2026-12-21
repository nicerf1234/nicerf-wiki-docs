#!/usr/bin/env python3
"""Validate Markdown documentation files in the public docs repository."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
MEDIA = ROOT / "media"

errors: list[str] = []

if not DOCS.is_dir() or not (DOCS / "zh").is_dir() or not (DOCS / "en").is_dir():
    raise SystemExit("Missing docs/zh/ or docs/en/ directory.")

md_files = sorted(DOCS.rglob("*.md"))

for path in md_files:
    rel = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8")

    # 1. Must start with YAML frontmatter containing non-empty title
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", text, re.S)
    if not m:
        errors.append(f"{rel}: missing YAML frontmatter block (--- ... ---).")
        continue
    fm, body = m.group(1), m.group(2)
    title_match = re.search(r"^title:\s*(.+?)\s*$", fm, re.M)
    if not title_match or not title_match.group(1).strip("\"' "):
        errors.append(f"{rel}: missing non-empty `title` in frontmatter.")

    # 2. Must have non-empty body
    if not body.strip():
        errors.append(f"{rel}: document body is empty.")

    # 3. Disallow raw script/iframe injection
    if re.search(r"<\s*(script|iframe|object|embed)\b", body, re.I):
        errors.append(f"{rel}: contains disallowed HTML tag (<script>/<iframe>/<object>/<embed>).")

    # 4. Verify local /wiki/media/ image references exist in media/
    for ref in re.findall(r"/wiki/media/([^)\"'\s>]+)", body):
        media_file = MEDIA / ref
        if not media_file.is_file():
            errors.append(f"{rel}: referenced media file not found: media/{ref}")

    # 5. Disallow broken generated-file headers inside public docs
    if "<!-- Generated" in text:
        errors.append(f"{rel}: generated file marker should not be committed in public docs.")

    # 6. Validate ::::references blocks and inline :ref[id] citations (no orphans / duplicates / unsafe URLs)
    lines = body.splitlines()
    in_fence = ""
    in_fence_len = 0
    ref_blocks = 0
    ref_ids: set[str] = set()
    body_non_ref_lines: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if in_fence:
            body_non_ref_lines.append(line)
            if re.match(rf"^ {{0,3}}{re.escape(in_fence)}{{{in_fence_len},}}[ \t]*$", line):
                in_fence = ""
                in_fence_len = 0
            i += 1
            continue
        fm = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fm:
            in_fence = fm.group(1)[0]
            in_fence_len = len(fm.group(1))
            body_non_ref_lines.append(line)
            i += 1
            continue
        om = re.match(r"^(:{3,})references[ \t]*$", line)
        if om:
            colons = len(om.group(1))
            depth = 1
            j = i + 1
            while j < len(lines):
                if re.match(rf"^:{{{colons},}}[a-zA-Z][a-zA-Z0-9_-]*(?:\[[^\]]*\])?[ \t]*$", lines[j]):
                    depth += 1
                elif re.match(rf"^:{{{colons},}}[ \t]*$", lines[j]):
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            if j < len(lines):
                ref_blocks += 1
                inner = lines[i + 1 : j]
                k = 0
                while k < len(inner):
                    cm = re.match(r"^(:{3,})ref\[([^\]]+)\][ \t]*$", inner[k])
                    if cm:
                        c_col = len(cm.group(1))
                        rid = cm.group(2).strip()
                        c_end = k + 1
                        while c_end < len(inner) and not re.match(rf"^:{{{c_col},}}[ \t]*$", inner[c_end]):
                            c_end += 1
                        if c_end < len(inner):
                            if not re.match(r"^[a-zA-Z0-9_-]{1,40}$", rid):
                                errors.append(f"{rel}: invalid reference ID '{rid}'.")
                            elif rid in ref_ids:
                                errors.append(f"{rel}: duplicate reference ID '{rid}'.")
                            else:
                                ref_ids.add(rid)
                            entry_text = "\n".join(inner[k + 1 : c_end]).strip()
                            if not entry_text:
                                errors.append(f"{rel}: reference '{rid}' has empty title.")
                            else:
                                lm = re.match(r"^\[(?:\\.|[^\]\\])*\]\((.+)\)$", entry_text)
                                if lm:
                                    rurl = lm.group(1).strip()
                                    if rurl.startswith("<") and rurl.endswith(">"):
                                        rurl = rurl[1:-1].strip()
                                    if rurl.startswith("/"):
                                        if rurl.startswith("//") or "\\" in rurl:
                                            errors.append(f"{rel}: reference '{rid}' has unsafe relative path '{rurl}'.")
                                    elif not re.match(r"^https?://[^\s/]+", rurl, re.I):
                                        errors.append(f"{rel}: reference '{rid}' has disallowed URL scheme '{rurl}'.")
                            k = c_end + 1
                            continue
                    k += 1
                i = j + 1
                continue
        body_non_ref_lines.append(line)
        i += 1

    if ref_blocks > 1:
        errors.append(f"{rel}: found {ref_blocks} ::::references blocks; at most one is allowed.")

    in_fence = ""
    in_fence_len = 0
    seen_orphans: set[str] = set()
    for line in body_non_ref_lines:
        if in_fence:
            if re.match(rf"^ {{0,3}}{re.escape(in_fence)}{{{in_fence_len},}}[ \t]*$", line):
                in_fence = ""
                in_fence_len = 0
            continue
        fm = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fm:
            in_fence = fm.group(1)[0]
            in_fence_len = len(fm.group(1))
            continue
        stripped_code = re.sub(r"(`+)(?:(?!\1).)*?\1", "", line)
        for m_ref in re.finditer(r"(?<!:):ref\[([a-zA-Z0-9_-]{1,40})\]", stripped_code):
            rid = m_ref.group(1)
            if rid not in ref_ids and rid not in seen_orphans:
                seen_orphans.add(rid)
                errors.append(f"{rel}: orphan citation :ref[{rid}] has no matching entry in ::::references.")

if errors:
    print(f"FAILED: {len(errors)} issue(s)")
    for err in errors:
        print("-", err)
    sys.exit(1)

print(f"Passed: validated {len(md_files)} public Markdown doc(s).")
