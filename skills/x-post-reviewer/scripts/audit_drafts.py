#!/usr/bin/env python3
"""Deterministic pre-flight auditor for X draft batches and review reports."""
import argparse
import re
import sys
from pathlib import Path

URL_RE = re.compile(r"https?://[^\s<>]+")
TRAILING_PUNCT = ".,);:!?]\"'"
HASHTAG_RE = re.compile(r"(?<!\w)#[A-Za-z0-9_]+")
PLACEHOLDER_RE = re.compile(r"\[(?:FILL|VERIFY|TODO|INSERT)[^\]]*\]|<FILL[^>]*>", re.IGNORECASE)
BANNED_HEADER_RE = re.compile(
    r"(?i)(?:banned\s+phrases?|words,\s*clich[eé]s,?\s*and\s+habits\s+to\s+avoid)\b[^:]*:(.*)"
)
QUOTED_RE = re.compile(r'"([^"]+)"|“([^”]+)”|‘([^’]+)’|(?<!\w)\'([^\']+)\'(?!\w)')
POST_LANGS = {"text", "x-post", "post"}
FORBID_RE = re.compile(r"(?i)\b(?:none|zero|never|avoid|no\s+emoji|no\s+emojis|no\s+exclamation|no\s+hashtags)\b")
ALLOW_RE = re.compile(r"(?i)\b(?:sparingly|occasional|occasionally|fine|allowed|max\s+[1-9]|use\s+[1-9])\b")


def char_weight(ch: str) -> int:
    cp = ord(ch)
    if (
        cp <= 0x10FF
        or 0x2000 <= cp <= 0x200D
        or 0x2010 <= cp <= 0x201F
        or 0x2032 <= cp <= 0x2037
    ):
        return 1
    return 2


def is_emoji(ch: str) -> bool:
    cp = ord(ch)
    return cp >= 0x1F000 or (0x2600 <= cp <= 0x27BF)


def x_weighted_len(text: str) -> int:
    total = 0
    pos = 0
    for m in URL_RE.finditer(text):
        url_start, url_end = m.start(), m.end()
        stripped = text[url_start:url_end].rstrip(TRAILING_PUNCT)
        actual_end = url_start + len(stripped)
        if not stripped or stripped in ("http://", "https://"):
            continue
        total += sum(char_weight(c) for c in text[pos:url_start])
        total += 23
        pos = actual_end
    total += sum(char_weight(c) for c in text[pos:])
    return total


def parse_post_blocks(markdown: str) -> tuple[list[tuple[str, str]], int]:
    """Extract (heading_context, body) for ```text / ```x-post / ```post blocks; also count skipped bare fences."""
    blocks: list[tuple[str, str]] = []
    skipped_bare = 0
    in_fence = False
    fence_char = ""
    fence_len = 0
    fence_lang = ""
    buf: list[str] = []
    last_heading = "Draft"

    for line in markdown.splitlines():
        stripped = line.lstrip()
        if not in_fence:
            if stripped.startswith("#"):
                last_heading = stripped.lstrip("#").strip()
            m = re.match(r"^(`{3,}|~{3,})(.*)$", stripped)
            if m:
                in_fence = True
                fence_char = m.group(1)[0]
                fence_len = len(m.group(1))
                info = m.group(2).strip().lower()
                fence_lang = info.split()[0] if info else ""
                buf = []
        else:
            if stripped.startswith(fence_char * fence_len) and stripped.strip(fence_char).strip() == "":
                in_fence = False
                body = "\n".join(buf).strip()
                if fence_lang in POST_LANGS and body:
                    blocks.append((last_heading, body))
                elif fence_lang == "" and body:
                    skipped_bare += 1
                buf = []
            else:
                buf.append(line)
    return blocks, skipped_bare


def _extract_terms(fragment: str) -> list[str]:
    terms: list[str] = []
    for groups in QUOTED_RE.findall(fragment):
        t = next((g for g in groups if g), "").strip()
        if t:
            terms.append(t)
    rem = QUOTED_RE.sub("", fragment)
    for part in re.split(r"[,;]", rem):
        cleaned = part.strip(" -*•\t\"'“”‘’.")
        if 2 <= len(cleaned) <= 40 and not cleaned.startswith("("):
            terms.append(cleaned)
    return terms


def _is_forbidden_line(value: str) -> bool:
    if ALLOW_RE.search(value):
        return False
    return bool(FORBID_RE.search(value))


def load_voice_rules(path: Path) -> dict:
    rules = {
        "banned": [],
        "no_excl": False,
        "no_emoji": False,
        "no_hashtags": False,
        "note": None,
    }
    if not path.exists():
        rules["note"] = f"note: voice guide not found ({path}); skipping voice-rule checks"
        return rules

    lines = path.read_text(encoding="utf-8").splitlines()
    phrases: list[str] = []
    capturing = False

    for line in lines:
        low = line.lower()
        # Check labelled mechanics lines strictly
        pm = re.search(r"(?i)\*\*punctuation[^:]*:\*\*(.*)|^\s*-?\s*punctuation\s*:(.*)", line)
        if pm:
            val = (pm.group(1) or pm.group(2) or "").strip()
            if _is_forbidden_line(val) and ("!" in val or "exclamation" in val.lower() or "none" in val.lower()):
                rules["no_excl"] = True
        em = re.search(r"(?i)\*\*emojis?[^:]*:\*\*(.*)|^\s*-?\s*emojis?\s*:(.*)", line)
        if em:
            val = (em.group(1) or em.group(2) or "").strip()
            if _is_forbidden_line(val):
                rules["no_emoji"] = True
        hm = re.search(r"(?i)\*\*(?:hashtags?|formatting)[^:]*:\*\*(.*)|^\s*-?\s*(?:hashtags?|formatting)\s*:(.*)", line)
        if hm:
            val = (hm.group(1) or hm.group(2) or "").strip()
            if re.search(r"(?i)\b(?:no\s+hashtags|zero\s+hashtags|never\s+use\s+hashtags|avoid\s+hashtags)\b", val) or (
                "hashtag" in low and _is_forbidden_line(val)
            ):
                rules["no_hashtags"] = True

        m = BANNED_HEADER_RE.search(line)
        if m:
            rest = m.group(1).strip()
            if rest:
                phrases.extend(_extract_terms(rest))
            capturing = True
            continue
        if capturing:
            if re.match(r"^\s*[-*•]\s+", line) and not re.match(r"^\s*-\s+\*\*[^*]+:\*\*", line):
                phrases.extend(_extract_terms(re.sub(r"^\s*[-*•]\s+", "", line).strip()))
            elif line.strip() == "":
                continue
            else:
                capturing = False

    seen: set[str] = set()
    for p in phrases:
        k = p.lower()
        if k in ("hashtag", "hashtags", "no hashtags"):
            rules["no_hashtags"] = True
            continue
        if k not in seen:
            seen.add(k)
            rules["banned"].append(p)
    return rules


def matches_phrase(phrase: str, body: str) -> bool:
    pat = r"(?i)(?<!\w)" + re.escape(phrase) + r"(?!\w)"
    return bool(re.search(pat, body))


def main() -> int:
    parser = argparse.ArgumentParser(description="Pre-flight auditor for X draft batches and review reports.")
    parser.add_argument("--file", required=True, help="Path to markdown drafts or review file")
    parser.add_argument("--mode", choices=["standard", "premium"], default="standard")
    parser.add_argument("--voice-guide", help="Optional path to voice-guide.md")
    args = parser.parse_args()

    p = Path(args.file)
    if not p.exists():
        print(f"ERROR: file not found: {p}", file=sys.stderr)
        return 1

    blocks, skipped_bare = parse_post_blocks(p.read_text(encoding="utf-8"))
    if skipped_bare:
        print(f"note: skipped {skipped_bare} bare code fence(s); tag publishable posts as ```text")
    if not blocks:
        print(f"ERROR: no ```text / ```x-post / ```post blocks found in {p}", file=sys.stderr)
        return 1

    if args.voice_guide:
        rules = load_voice_rules(Path(args.voice_guide))
    else:
        rules = {
            "banned": [], "no_excl": False, "no_emoji": False, "no_hashtags": False,
            "note": "note: --voice-guide omitted; running length/placeholder/URL checks only",
        }
    if rules["note"]:
        print(rules["note"])

    limit = 280 if args.mode == "standard" else 25000
    any_fail = False

    for i, (heading, body) in enumerate(blocks, 1):
        wlen = x_weighted_len(body)
        issues: list[str] = []
        warnings: list[str] = []

        if wlen > limit:
            issues.append(f"over {limit} by {wlen - limit}")

        ph = PLACEHOLDER_RE.findall(body)
        if ph:
            issues.append(f"unfilled placeholder(s): {', '.join(ph)}")

        hits = [bp for bp in rules["banned"] if matches_phrase(bp, body)]
        if hits:
            issues.append(f"banned phrase(s): {', '.join(hits)}")

        hashtags = HASHTAG_RE.findall(body)
        if rules["no_hashtags"] and hashtags:
            issues.append(f"hashtags forbidden ({', '.join(hashtags)})")

        emojis = [c for c in body if is_emoji(c)]
        if rules["no_emoji"] and emojis:
            issues.append(f"emoji forbidden ({len(emojis)})")

        excls = body.count("!")
        if rules["no_excl"] and excls:
            issues.append(f"exclamation marks forbidden ({excls})")

        is_self_reply = "self-reply" in heading.lower()
        if URL_RE.search(body) and not is_self_reply:
            warnings.append("in-post external URL (consider self-reply for reach)")

        if args.mode == "premium" and wlen > 280:
            warnings.append("past 280 fold (verify hook lands before char 280)")

        if issues:
            any_fail = True
            verdict = "FAIL: " + "; ".join(issues)
        else:
            verdict = "PASS"

        warn_str = f" | WARN: {'; '.join(warnings)}" if warnings else ""
        print(f"Block {i} [{heading}]: {wlen}/{limit} X-weighted chars — {verdict}{warn_str}")

    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main())
