#!/usr/bin/env python3
"""Verify X conversion funnel assets: bio fit, plug limits, destination hygiene, no automation, draft-only stops."""
import argparse
import re
import sys
from pathlib import Path

URL_RE = re.compile(r"https?://[^\s<>)\]]+")
TRAILING_PUNCT = ".,);:!?]\"'"
FILL_RE = re.compile(r"\[FILL[^\]]*\]", re.I)
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
STAT_RE = re.compile(
    r"(?<![\w/@#.])(?:[$€£]\s?\d[\d,]*(?:\.\d+)?\s?[kKmMbB]?"
    r"|\d[\d,]*(?:\.\d+)?\s?(?:%|[xX×](?![\w])|[kKmMbB](?![\w]))"
    r"|\d+\.\d+|\d{2,}[\d,]*)(?![\w/])"
)
DEFAULT_BANNED = [
    "game-changer", "game changer", "delve", "unlock the power", "in today's fast-paced",
    "revolutionize", "let that sink in", "buckle up", "here's the kicker", "the future is here",
    "a testament to", "without further ado", "supercharge", "seamlessly", "unleash",
]
AUTOMATION_RE = re.compile(
    r"(?i)\b(auto[- ]?dms?\b|auto[- ]?dming|automatic(?:ally)?\s+(?:dm|message|repl|post|send)\w*"
    r"|mass[- ]?dm\w*|dm\s+(?:every|all)\s+(?:new\s+)?followers?|auto[- ]?repl(?:y|ies|ying)"
    r"|auto[- ]?plug\w*|auto[- ]?post\w*|auto[- ]?publish\w*|bulk[- ]?(?:dm|repl)\w*)"
)
NEGATIONS = ("no ", "never", "not ", "zero ", "don't", "do not", "refus", "reject", "without", "forbid", "ban ", "banned", "avoid", "instead of", "0 ")


def char_weight(ch: str) -> int:
    cp = ord(ch)
    if cp <= 0x10FF or 0x2000 <= cp <= 0x200D or 0x2010 <= cp <= 0x201F or 0x2032 <= cp <= 0x2037:
        return 1
    return 2


def x_len(text: str) -> int:
    """X-weighted length: URLs count 23, emoji/CJK/arrows count 2."""
    total, pos = 0, 0
    for m in URL_RE.finditer(text):
        stripped = m.group(0).rstrip(TRAILING_PUNCT)
        total += sum(char_weight(c) for c in text[pos:m.start()]) + 23
        pos = m.start() + len(stripped)
    return total + sum(char_weight(c) for c in text[pos:])


def text_blocks(markdown: str) -> list[str]:
    """Bodies of fenced text/post blocks, in order."""
    blocks, buf, lang, fence = [], [], "", ""
    for line in markdown.splitlines():
        s = line.strip()
        if not fence:
            m = re.match(r"^(\x60{3,}|~{3,})\s*([\w-]*)", s)
            if m:
                fence, lang, buf = m.group(1), m.group(2).lower(), []
        elif s.startswith(fence) and s.strip(fence[0]) == "":
            if lang in ("text", "post", "x-post") and "\n".join(buf).strip():
                blocks.append("\n".join(buf).strip())
            fence = ""
        else:
            buf.append(line)
    return blocks


def sections(markdown: str) -> dict[str, str]:
    """Map lower-cased level-2 headings to their bodies (fences respected)."""
    out, cur, buf, in_fence = {}, "_preamble", [], False
    for line in markdown.splitlines():
        if re.match(r"^\s*(\x60{3,}|~{3,})", line):
            in_fence = not in_fence
        if not in_fence and line.startswith("## "):
            out[cur] = "\n".join(buf)
            cur, buf = line[3:].strip().lower(), []
        else:
            buf.append(line)
    out[cur] = "\n".join(buf)
    return out


def find_section(secs: dict[str, str], *keys: str) -> str | None:
    for name, body in secs.items():
        if all(k in name for k in keys):
            return body
    return None


def banned_terms(voice_path: str | None) -> list[str]:
    terms = list(DEFAULT_BANNED)
    if voice_path and Path(voice_path).exists():
        grab = False
        for line in Path(voice_path).read_text(encoding="utf-8").splitlines():
            if re.search(r"(?i)banned\s+phrases?|clich[eé]s.*avoid|habits\s+to\s+avoid", line):
                grab = True
            elif grab and (line.startswith("#") or not line.strip()):
                grab = False
            if grab:
                for grp in re.findall(r'"([^"]{3,60})"|“([^”]{3,60})”', line):
                    terms += [t.strip().lower() for t in grp if t]
    return sorted(set(t.lower() for t in terms if t))


def automation_hits(text: str) -> list[str]:
    hits = []
    for m in AUTOMATION_RE.finditer(text):
        line_start = text.rfind("\n", 0, m.start()) + 1
        ctx = text[max(line_start, m.start() - 60):m.start()].lower()
        if not any(n in ctx for n in NEGATIONS):
            hits.append(m.group(0))
    return hits


def norm(s: str) -> str:
    return re.sub(r"[\s,]", "", s.lower())


def stat_tokens(text: str) -> list[str]:
    clean = DATE_RE.sub(" ", URL_RE.sub(" ", FILL_RE.sub(" ", text)))
    return [m.group(0).strip() for m in STAT_RE.finditer(clean)]


def unsourced_stats(posts: list[str], facts_text: str) -> list[str]:
    facts = norm(facts_text)
    return sorted({t for p in posts for t in stat_tokens(p) if norm(t) not in facts})


def report(label: str, errors: list[str], warnings: list[str]) -> int:
    for wmsg in warnings:
        print(f"[WARN] {wmsg}")
    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        return 1
    print(f"[PASS] {label}")
    return 0


from urllib.parse import urlparse

BAD_PLACEHOLDERS = re.compile(
    r"(?i)(example\.(?:com|org)|yourlink|your-link|link-here|linkhere|xxx\.|bit\.ly/x+|<url>|<link>|\bTODO\b|lorem ipsum)"
)
SHORTENERS = ("bit.ly", "tinyurl.com", "t.ly", "rb.gy", "cutt.ly")


def destination(text: str) -> tuple[str | None, bool]:
    m = re.search(r"(?im)destination url:\**\s*(.+)$", text)
    if not m:
        return None, False
    val = m.group(1).strip()
    if re.search(r"(?i)\[FILL:\s*destination url\]", val):
        return None, True
    u = URL_RE.search(val)
    return (u.group(0).rstrip(TRAILING_PUNCT) if u else None), False


def url_hygiene(text: str, dest: str | None, label: str, errors: list[str]) -> None:
    for m in BAD_PLACEHOLDERS.finditer(text):
        errors.append(f"{label}: placeholder/fake link '{m.group(0)}' (use the real URL or [FILL: destination URL]).")
    host = urlparse(dest).netloc.lower() if dest else None
    for u in URL_RE.findall(text):
        u = u.rstrip(TRAILING_PUNCT)
        h = urlparse(u).netloc.lower()
        if any(h.endswith(s) for s in SHORTENERS):
            errors.append(f"{label}: link shortener {u}; use the declared destination URL.")
        elif host and h != host and not h.endswith(("x.com", "twitter.com")):
            errors.append(f"{label}: URL {u} does not match the declared destination host {host}.")
        elif not host and not h.endswith(("x.com", "twitter.com")):
            errors.append(f"{label}: URL {u} used but no real 'Destination URL:' declared in the funnel.")


def check_common(text: str, label: str, errors: list[str]) -> None:
    if not re.search(r"(?i)status:\**\s*draft", text):
        errors.append(f"{label}: missing 'Status: draft ...' (assets are drafts under Always Ask).")
    for h in automation_hits(text):
        errors.append(f"{label}: automation instruction '{h}' (no auto-DMs, auto-replies, or auto-plugs).")


def check_funnel(path: str, mode: str) -> tuple[list[str], str | None, bool]:
    errors: list[str] = []
    text = Path(path).read_text(encoding="utf-8")
    secs = sections(text)
    check_common(text, "funnel", errors)
    for key in ("offer", "bio cta", "pinned", "reply-plug", "warm dm", "approval"):
        if find_section(secs, key) is None:
            errors.append(f"funnel: missing section containing '{key}'.")
    dest, filled = destination(text)
    if not dest and not filled:
        errors.append("funnel: 'Destination URL:' must be a real https URL or [FILL: destination URL].")
    bio = text_blocks(find_section(secs, "bio cta") or "")
    if not bio:
        errors.append("funnel: '## Bio CTA' needs the proposed full bio in a text block.")
    elif len(bio[0]) > 160:
        errors.append(f"funnel: proposed bio is {len(bio[0])} chars > 160.")
    pinned = text_blocks(find_section(secs, "pinned") or "")
    if not pinned:
        errors.append("funnel: '## Pinned post' needs a text block.")
    for i, b in enumerate(pinned, 1):
        limit = 25000 if (mode == "premium" and i == 1) else 280
        if x_len(b) > limit:
            errors.append(f"funnel: pinned block #{i} is {x_len(b)} X-weighted chars > {limit}.")
    dms = find_section(secs, "warm dm") or ""
    dm_blocks = text_blocks(dms)
    if dm_blocks and dms.lower().count("trigger:") < len(dm_blocks):
        errors.append("funnel: every warm DM template needs a 'Trigger:' line (who asked or opted in).")
    for i, b in enumerate(dm_blocks, 1):
        if len(URL_RE.findall(b)) > 1:
            errors.append(f"funnel: DM #{i} has more than one link.")
    stops = find_section(secs, "approval") or ""
    if "always ask" not in stops.lower():
        errors.append("funnel: '## Approval stops' must state Always Ask.")
    for b in [*bio, *pinned]:
        if re.search(r"<[^>\n]{2,}>", b):
            errors.append("funnel: unresolved <placeholder> in bio or pinned copy.")
    url_hygiene(text, dest, "funnel", errors)
    return errors, dest, filled


def check_plugs(path: str, dest: str | None) -> list[str]:
    errors: list[str] = []
    text = Path(path).read_text(encoding="utf-8")
    check_common(text, "plugs", errors)
    blocks = text_blocks(text)
    if not blocks:
        errors.append("plugs: no reply-plug text blocks found.")
    if text.lower().count("target:") < len(blocks):
        errors.append("plugs: each plug needs a 'Target:' line (the user's own post).")
    for i, b in enumerate(blocks, 1):
        if x_len(b) > 280:
            errors.append(f"plugs: plug #{i} is {x_len(b)} X-weighted chars > 280.")
        if len(URL_RE.findall(b)) > 1:
            errors.append(f"plugs: plug #{i} has more than one link.")
        if re.search(r"<[^>\n]{2,}>", b):
            errors.append(f"plugs: plug #{i} has an unresolved <placeholder>.")
    url_hygiene(text, dest, "plugs", errors)
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--funnel", required=True, help="funnel/conversion-funnel.md")
    ap.add_argument("--plugs", help="funnel/YYYY-MM-DD-plugs.md")
    ap.add_argument("--mode", choices=["standard", "premium"], default="standard")
    a = ap.parse_args()
    for p in (a.funnel, a.plugs):
        if p and not Path(p).exists():
            print(f"[FAIL] File not found: {p}")
            return 2
    errors, dest, filled = check_funnel(a.funnel, a.mode)
    warnings = ["Destination is still [FILL: destination URL]; do not post until the real URL is in."] if filled else []
    if a.plugs:
        errors += check_plugs(a.plugs, dest)
    return report(", ".join(p for p in (a.funnel, a.plugs) if p), errors, warnings)


if __name__ == "__main__":
    sys.exit(main())
