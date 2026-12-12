#!/usr/bin/env python3
"""Verify an X account teardown: matrix columns, 3-10 accounts, evidence labels, sourced numbers, whitespace owners."""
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


REQUIRED_COLS = ["account", "cadence", "format", "hook", "reply", "bio", "evidence"]
OWNER_SKILLS = ("x-profile-positioning", "x-content-drafter", "x-engagement-playbook",
                "x-content-repurposer", "x-launch-campaign", "x-conversion-funnel")
DIGIT_RE = re.compile(r"(?<![@\w])\d")


def check(path: str) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    text = Path(path).read_text(encoding="utf-8")
    secs = sections(text)
    if re.search(r"<[^>\n!-][^>\n]{1,}>", text.replace("<!--", "")):
        errors.append("Unresolved <placeholder> left in the teardown.")
    scope = find_section(secs, "scope")
    if scope is None or not re.search(r"(?i)read path:\**\s*(intel-scout|solo bot|user-pasted)", scope):
        errors.append("'## Scope & sources' must state 'Read path:' as intel-scout, Solo bot, or user-pasted.")
    matrix = find_section(secs, "comparative matrix")
    if matrix is None:
        errors.append("Missing '## Comparative matrix'.")
    else:
        rows = [l for l in matrix.splitlines() if l.strip().startswith("|")]
        if len(rows) < 2:
            errors.append("Comparative matrix table is missing.")
        else:
            header = [c.strip().lower() for c in rows[0].strip().strip("|").split("|")]
            for col in REQUIRED_COLS:
                if not any(col in h for h in header):
                    errors.append(f"Matrix missing column containing '{col}'.")
            body = [r for r in rows[1:] if not re.match(r"^\|[\s:|-]+\|$", r.strip())]
            accounts = [r for r in body if "@user" not in r.lower() and "(user)" not in r.lower() and "(you)" not in r.lower()]
            if not (3 <= len(accounts) <= 10):
                errors.append(f"Matrix must compare 3–10 accounts (found {len(accounts)}, excluding the user's own row).")
            for r in body:
                cells = [c.strip() for c in r.strip().strip("|").split("|")]
                name = cells[0] if cells else "?"
                if "[verified]" not in r.lower() and "[inferred]" not in r.lower():
                    errors.append(f"Matrix row {name}: needs [VERIFIED] or [INFERRED] evidence labels.")
                for c in cells[1:]:
                    if DIGIT_RE.search(c) and "[verified]" not in c.lower():
                        errors.append(f"Matrix row {name}: number without [VERIFIED] in cell '{c[:50]}'.")
    for key in ("per-account", "whitespace", "gaps"):
        if find_section(secs, key) is None:
            errors.append(f"Missing section containing '{key}'.")
    for key in ("per-account", "whitespace"):
        body = find_section(secs, key) or ""
        for line in body.splitlines():
            if stat_tokens(line) and "[verified]" not in line.lower():
                errors.append(f"Number without [VERIFIED]: '{line.strip()[:70]}'.")
    for line in text.splitlines():
        for u in URL_RE.findall(line):
            if "[verified]" not in line.lower():
                errors.append(f"URL without [VERIFIED] label (only URLs read this run): {u}")
    ws = find_section(secs, "whitespace") or ""
    bullets = [l for l in ws.splitlines() if l.strip().startswith("-")]
    if len(bullets) < 3:
        errors.append(f"'## Whitespace takeaways' needs 3–5 bullets (found {len(bullets)}).")
    for b in bullets:
        if not any(s in b for s in OWNER_SKILLS):
            errors.append(f"Takeaway has no owner skill: '{b.strip()[:70]}'.")
    if len(bullets) > 5:
        warnings.append("More than 5 takeaways; keep the strongest 3–5.")
    return errors, warnings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--file", required=True)
    a = ap.parse_args()
    if not Path(a.file).exists():
        print(f"[FAIL] File not found: {a.file}")
        return 2
    errors, warnings = check(a.file)
    return report(a.file, errors, warnings)


if __name__ == "__main__":
    sys.exit(main())
