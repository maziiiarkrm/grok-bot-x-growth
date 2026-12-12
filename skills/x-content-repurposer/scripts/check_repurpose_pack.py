#!/usr/bin/env python3
"""Verify an X repurpose pack: sections, X-weighted limits, attribution, sourced stats, banned cliches."""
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


def check(path: str, mode: str, voice: str | None) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    text = Path(path).read_text(encoding="utf-8")
    secs = sections(text)
    if not re.search(r"(?i)status:\**\s*draft\s*[—–-]\s*pending review", text):
        errors.append("Header must say 'Status: draft — pending review'.")
    src = re.search(r"(?im)^\s*-\s*\*\*Source:\*\*\s*(.+)$", text)
    if not src or "<" in src.group(1) or len(src.group(1).strip()) < 5:
        errors.append("Missing source attribution line ('- **Source:** <title> — <URL or user-pasted>').")
    facts = find_section(secs, "source facts")
    if facts is None or len([l for l in facts.splitlines() if l.strip().startswith("-") and "<" not in l]) < 2:
        errors.append("'## Source facts' needs at least 2 real fact lines (with locations).")
        facts = facts or ""
    need = [("thread", "Thread", 3), ("standalone", "Standalone posts", 3), ("quote", "Quote / reply angles", 2)]
    all_posts: list[str] = []
    for key, label, minimum in need:
        body = find_section(secs, key)
        blocks = text_blocks(body) if body is not None else []
        if body is None:
            errors.append(f"Missing section '## {label}'.")
        elif len(blocks) < minimum:
            errors.append(f"'## {label}' needs at least {minimum} text blocks (found {len(blocks)}).")
        for i, b in enumerate(blocks, 1):
            if re.search(r"<[^>\n]{2,}>", b):
                errors.append(f"{label} #{i}: unresolved <placeholder>.")
            limit = 25000 if (mode == "premium" and label == "Standalone posts") else 280
            n = x_len(b)
            if n > limit:
                errors.append(f"{label} #{i}: {n} X-weighted chars > {limit}.")
            elif n > 280:
                warnings.append(f"{label} #{i}: long post; make sure the hook lands before the 280-char fold.")
        all_posts += blocks
    vis = find_section(secs, "visual")
    if vis is None or "visual needed:" not in vis.lower():
        errors.append("Missing '## Visual handoff' with a 'Visual needed:' line.")
    for t in unsourced_stats(all_posts, facts):
        errors.append(f"Stat '{t}' appears in a post but not in '## Source facts' (use [FILL: ...] or add the sourced fact).")
    header = text.split("## Thread")[0]
    for b in all_posts:
        for u in URL_RE.findall(b):
            u = u.rstrip(TRAILING_PUNCT)
            if u not in header:
                errors.append(f"URL {u} in a post is not declared in the header or Source facts.")
    low = "\n".join(all_posts).lower()
    for term in banned_terms(voice):
        if term in low:
            errors.append(f"Banned phrase in posts: '{term}'.")
    for h in automation_hits(text):
        errors.append(f"Automation/auto-post instruction found: '{h}'. Packs are draft-only.")
    return errors, warnings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--file", required=True)
    ap.add_argument("--mode", choices=["standard", "premium"], default="standard")
    ap.add_argument("--banned-from", dest="voice")
    a = ap.parse_args()
    if not Path(a.file).exists():
        print(f"[FAIL] File not found: {a.file}")
        return 2
    errors, warnings = check(a.file, a.mode, a.voice)
    return report(f"{a.file} ({a.mode})", errors, warnings)


if __name__ == "__main__":
    sys.exit(main())
