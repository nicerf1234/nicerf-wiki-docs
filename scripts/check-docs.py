#!/usr/bin/env python3
"""Validate Markdown documentation files in the public docs repository."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
MEDIA = ROOT / "media"

DOWNLOAD_GROUP_ID_RE = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9_-]{1,47}$")
DOWNLOAD_LEAF_RE = re.compile(r"^::downloads(?:\[([^\]]*)\])?[ \t]*$")
DOWNLOAD_CONTAINER_RE = re.compile(r"^(:{3,})downloads(?:\[([^\]]*)\])?[ \t]*$")
SHORTENER_DOMAINS = {
    "bit.ly", "bitly.com", "tinyurl.com", "t.co", "t.cn", "goo.gl", "ow.ly", "is.gd", "v.gd",
    "buff.ly", "rebrand.ly", "cutt.ly", "shorturl.at", "rb.gy", "suo.im", "dwz.cn", "url.cn",
    "s.id", "tiny.cc", "clck.ru", "adf.ly", "short.io", "bl.ink", "lnkd.in", "t.ly",
}
EXECUTABLE_EXT_RE = re.compile(
    r"\.(exe|msi|msp|bat|cmd|scr|ps1|psm1|vbs|vbe|hta|pif|cpl|reg|apk|dmg|pkg|appimage|iso)$",
    re.I,
)


def is_raw_ip_host(host: str) -> bool:
    h = (host or "").strip().lower()
    if not h:
        return False
    if h == "localhost" or h.endswith(".local") or h.endswith(".internal"):
        return True
    if h.startswith("[") and h.endswith("]"):
        return True
    if ":" in h:
        return True
    if re.match(r"^(?:\d{1,3}\.){3}\d{1,3}$", h):
        return True
    if re.match(r"^(?:\d+|0x[0-9a-f]+)$", h, re.I):
        return True
    return False


def host_in_set(host: str, domains: set[str]) -> bool:
    h = (host or "").strip().lower()
    return any(h == d or h.endswith(f".{d}") for d in domains)


def check_community_link(raw_url: str) -> str | None:
    u = (raw_url or "").strip()
    if not u or u.startswith("#"):
        return None
    if u.startswith("/"):
        if u.startswith("//") or "\\" in u:
            return f"unsafe relative URL '{u}'"
        return None
    if re.match(r"^mailto:[^\s@]+@[^\s@]+\.[^\s@]+$", u, re.I):
        return None
    if re.match(r"^(?:javascript|data|vbscript|file|blob):", u, re.I):
        return f"disallowed URL scheme '{u}'"
    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", u):
        return None
    parsed = urlsplit(u)
    scheme = (parsed.scheme or "").lower()
    if scheme not in ("http", "https"):
        return f"disallowed URL scheme '{u}'"
    host = (parsed.hostname or "").lower()
    if not host:
        return f"missing hostname in URL '{u}'"
    if is_raw_ip_host(host):
        return f"raw IP or local host link is disallowed: '{u}'"
    if host_in_set(host, SHORTENER_DOMAINS):
        return f"shortened URL ({host}) is disallowed; please use the full destination URL: '{u}'"
    path_decoded = unquote(parsed.path or "")
    if EXECUTABLE_EXT_RE.search(path_decoded):
        return f"direct executable/installer link is disallowed in public docs: '{u}'"
    return None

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

    # 6. Validate ::downloads[id] anchors, external link safety, and ::::references blocks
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
        dl_leaf = DOWNLOAD_LEAF_RE.match(line)
        if dl_leaf:
            gid = (dl_leaf.group(1) or "").strip()
            if not gid or not DOWNLOAD_GROUP_ID_RE.match(gid):
                errors.append(f"{rel}: invalid ::downloads[...] group ID on line {i + 1}.")
            body_non_ref_lines.append(line)
            i += 1
            continue
        dl_cont = DOWNLOAD_CONTAINER_RE.match(line)
        if dl_cont:
            c_len = len(dl_cont.group(1))
            gid = (dl_cont.group(2) or "").strip()
            if not gid or not DOWNLOAD_GROUP_ID_RE.match(gid):
                errors.append(f"{rel}: invalid :::downloads[...] group ID on line {i + 1}.")
            close_idx = i + 1
            while close_idx < len(lines) and not re.match(rf"^:{{{c_len},}}[ \t]*$", lines[close_idx]):
                close_idx += 1
            if close_idx >= len(lines):
                errors.append(f"{rel}: unclosed :::downloads block starting on line {i + 1}.")
            elif "\n".join(lines[i + 1 : close_idx]).strip():
                errors.append(f"{rel}: :::downloads block on line {i + 1} must not contain inline body content.")
            i = min(close_idx + 1, len(lines))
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

        # 7. Validate external hyperlinks in non-code lines (blocks dangerous schemes, shorteners, raw IPs, executables)
        masked = re.sub(
            r"!\[(?:\\.|[^\]\\])*\]\((?:<[^>]*>|[^()\s]+(?:\([^()]*\)[^()\s]*)*)(?:\s+(?:\"[^\"]*\"|'[^']*'))?\)",
            " ",
            stripped_code,
        )
        found_urls: list[str] = []
        ref_def = re.match(r"^\s{0,3}\[([^\]]+)\]:\s*(?:<([^>\r\n]+)>|([^\s\r\n]+))", masked)
        if ref_def:
            found_urls.append((ref_def.group(2) or ref_def.group(3) or "").strip())
        else:
            def _cap_md(match: re.Match[str]) -> str:
                found_urls.append((match.group(1) or match.group(2) or "").strip())
                return " "

            masked = re.sub(
                r"\[(?:\\.|[^\]\\])*\]\(\s*(?:<([^>\r\n]+)>|([^()\s]+(?:\([^()]*\)[^()\s]*)*))(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)",
                _cap_md,
                masked,
            )
            for hm in re.finditer(r"<a\b[^>]*\bhref\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))", masked, re.I):
                found_urls.append((hm.group(1) or hm.group(2) or hm.group(3) or "").strip())
            for am in re.finditer(r"<([a-zA-Z][a-zA-Z0-9+.-]*:[^\s<>]+)>", masked):
                found_urls.append(am.group(1).strip())
            for bm in re.finditer(r"\bhttps?://[^\s<>\"'`]+", masked, re.I):
                bu = bm.group(0).strip().rstrip(".,;:!?'\"，。；：！？】）>")
                if bu:
                    found_urls.append(bu)
        for u in found_urls:
            err_msg = check_community_link(u)
            if err_msg:
                errors.append(f"{rel}: {err_msg}")

if errors:
    print(f"FAILED: {len(errors)} issue(s)")
    for err in errors:
        print("-", err)
    sys.exit(1)

print(f"Passed: validated {len(md_files)} public Markdown doc(s).")
