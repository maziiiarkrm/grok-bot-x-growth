#!/usr/bin/env python3
"""Verify an X launch campaign plan: phases, window, X-weighted limits, approval stops, sourced claims, no automation."""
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


PHASES = [("pre-launch", "Pre-launch (T-7 to T-1)", 2), ("launch day", "Launch day (T0)", 1), ("post-launch", "Post-launch (T+1 to T+7)", 2)]


def check(path: str, mode: str, voice: str | None) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    text = Path(path).read_text(encoding="utf-8")
    secs = sections(text)
    if not re.search(r"(?i)status:\**\s*draft\s*[—–-]\s*pending user approval", text):
        errors.append("Header must say 'Status: draft — pending user approval'.")
    win = re.search(r"(?i)window:\**\s*T-(\d+)\s*(?:to|→|–|-)\s*T\+(\d+)", text)
    if not win:
        errors.append("Missing 'Window: T-<n> to T+<m>' line.")
    else:
        pre, post = int(win.group(1)), int(win.group(2))
        if not (7 <= pre + post <= 14):
            errors.append(f"Window T-{pre} to T+{post} spans {pre + post} days; keep it within 7–14.")
    brief = find_section(secs, "launch brief")
    if brief is None or len([l for l in brief.splitlines() if l.strip().startswith("-") and "<" not in l]) < 1:
        errors.append("'## Launch brief' needs at least 1 real fact line.")
        brief = brief or ""
    posts: list[str] = []
    for key, label, minimum in PHASES:
        body = find_section(secs, key)
        if body is None:
            errors.append(f"Missing phase section '## {label}'.")
            continue
        blocks = text_blocks(body)
        if len(blocks) < minimum:
            errors.append(f"'## {label}' needs at least {minimum} post blocks (found {len(blocks)}).")
        for i, b in enumerate(blocks, 1):
            if re.search(r"<[^>\n]{2,}>", b):
                errors.append(f"{label} #{i}: unresolved <placeholder>.")
            limit = 25000 if (mode == "premium" and key == "launch day" and i == 1) else 280
            n = x_len(b)
            if n > limit:
                errors.append(f"{label} #{i}: {n} X-weighted chars > {limit}.")
            elif n > 280:
                warnings.append(f"{label} hero: long post; hook must land before the 280-char fold.")
        if key == "launch day":
            if "reply tree" not in body.lower():
                errors.append("Launch day needs a 'Reply tree' (link self-reply, FAQ replies).")
            if "visual needed:" not in body.lower():
                errors.append("Launch day needs a 'Visual needed:' demo handoff.")
        posts += blocks
    ally = find_section(secs, "ally")
    if ally is None or "draft" not in ally.lower():
        errors.append("Missing '## Ally / partner outreach kit (draft-only)' section marked draft-only.")
    if find_section(secs, "claims to verify") is None:
        errors.append("Missing '## Claims to verify' section.")
    stops = find_section(secs, "approval stops")
    if stops is None or "always ask" not in stops.lower():
        errors.append("'## Approval stops' must exist and state Always Ask (user approves final wording).")
    timing = re.compile(r"(?i)\b\d+\s?(?:hours?|hrs?|h|minutes?|mins?|days?|weeks?)\b")
    for t in unsourced_stats([timing.sub(" ", p) for p in posts], brief):
        errors.append(f"Claim '{t}' in a post is not in '## Launch brief' (use [FILL: ...] and list it in Claims to verify).")
    low = "\n".join(posts).lower()
    for term in banned_terms(voice):
        if term in low:
            errors.append(f"Banned phrase in posts: '{term}'.")
    for h in automation_hits(text):
        errors.append(f"Automation instruction found: '{h}'. Campaigns are draft-only; no auto-DMs or auto-posting.")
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
