#!/usr/bin/env python3
"""Deterministic X-weighted character counter, voice-mechanics reporter, and banned-phrase checker."""
import argparse
import re
import sys
from pathlib import Path

URL_RE = re.compile(r"https?://[^\s<>]+")
TRAILING_PUNCT = ".,);:!?]\"'"
HASHTAG_RE = re.compile(r"(?<!\w)#[A-Za-z0-9_]+")
BANNED_HEADER_RE = re.compile(
    r"(?i)(?:banned\s+phrases?|words,\s*clich[eé]s,?\s*and\s+habits\s+to\s+avoid)\b[^:]*:(.*)"
)
QUOTED_RE = re.compile(r'"([^"]+)"|“([^”]+)”|‘([^’]+)’|(?<!\w)\'([^\']+)\'(?!\w)')
POST_LANGS = {"text", "x-post", "post"}


def char_weight(ch: str) -> int:
    """Official X (twitter-text v3) weight ranges."""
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
        raw_url = text[url_start:url_end]
        stripped = raw_url.rstrip(TRAILING_PUNCT)
        actual_end = url_start + len(stripped)
        if not stripped or stripped in ("http://", "https://"):
            continue
        seg = text[pos:url_start]
        total += sum(char_weight(c) for c in seg)
        total += 23
        pos = actual_end
    tail = text[pos:]
    total += sum(char_weight(c) for c in tail)
    return total


def parse_post_blocks(markdown: str) -> list[str]:
    """Line-based fenced code block parser; extracts only text/x-post/post blocks."""
    blocks: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    fence_lang = ""
    buf: list[str] = []

    for line in markdown.splitlines():
        stripped = line.lstrip()
        if not in_fence:
            m = re.match(r"^(`{3,}|~{3,})(.*)$", stripped)
            if m:
                in_fence = True
                fence_char = m.group(1)[0]
                fence_len = len(m.group(1))
                fence_lang = m.group(2).strip().lower()
                buf = []
        else:
            if stripped.startswith(fence_char * fence_len) and stripped.strip(fence_char).strip() == "":
                in_fence = False
                if fence_lang in POST_LANGS:
                    body = "\n".join(buf).strip()
                    if body:
                        blocks.append(body)
                buf = []
            else:
                buf.append(line)
    return blocks


def _extract_terms_from_fragment(fragment: str) -> list[str]:
    terms: list[str] = []
    for groups in QUOTED_RE.findall(fragment):
        t = next((g for g in groups if g), "").strip()
        if t:
            terms.append(t)
    if terms:
        return terms
    # Fallback: unquoted comma/semicolon-separated short terms
    for part in re.split(r"[,;]", fragment):
        cleaned = part.strip(" -*•\t\"'“”‘’.")
        if 2 <= len(cleaned) <= 40 and not cleaned.startswith("("):
            terms.append(cleaned)
    return terms


def extract_banned_phrases(voice_guide_path: Path) -> tuple[list[str], str | None]:
    if not voice_guide_path.exists():
        return [], f"note: --banned-from file not found ({voice_guide_path}); skipping banned-phrase scan"
    lines = voice_guide_path.read_text(encoding="utf-8").splitlines()
    phrases: list[str] = []
    capturing_bullets = False

    for line in lines:
        m = BANNED_HEADER_RE.search(line)
        if m:
            rest = m.group(1).strip()
            if rest:
                phrases.extend(_extract_terms_from_fragment(rest))
            capturing_bullets = True
            continue
        if capturing_bullets:
            if re.match(r"^\s*[-*•]\s+", line) and not re.match(r"^\s*-\s+\*\*[^*]+:\*\*", line):
                bullet_body = re.sub(r"^\s*[-*•]\s+", "", line).strip()
                phrases.extend(_extract_terms_from_fragment(bullet_body))
            elif line.strip() == "":
                continue
            else:
                capturing_bullets = False

    # Deduplicate preserving order
    seen: set[str] = set()
    unique: list[str] = []
    for p in phrases:
        key = p.lower()
        if key not in seen:
            seen.add(key)
            unique.append(p)

    note = None
    if not unique:
        note = f"note: 0 banned phrases extracted from {voice_guide_path}"
    return unique, note


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check X-weighted character lengths, mechanics counts, and banned phrases in drafts."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", help="Path to markdown drafts file (checks ```text / ```x-post / ```post blocks)")
    group.add_argument("--text", help="Single post text to check")
    parser.add_argument(
        "--mode",
        choices=["standard", "premium"],
        default="standard",
        help="Account tier: standard enforces <=280; premium reports fold (280) and checks <=25000",
    )
    parser.add_argument("--banned-from", help="Optional path to voice-guide.md for banned-phrase scan")
    args = parser.parse_args()

    posts: list[tuple[str, str]] = []
    if args.text is not None:
        if not args.text.strip():
            print("ERROR: --text is empty.", file=sys.stderr)
            return 1
        posts.append(("Post 1", args.text.strip()))
    else:
        p = Path(args.file)
        if not p.exists():
            print(f"ERROR: file not found: {p}", file=sys.stderr)
            return 1
        blocks = parse_post_blocks(p.read_text(encoding="utf-8"))
        if not blocks:
            print(f"ERROR: no ```text / ```x-post / ```post blocks found in {p}", file=sys.stderr)
            return 1
        for i, b in enumerate(blocks, 1):
            posts.append((f"Block {i}", b))

    banned: list[str] = []
    if args.banned_from:
        banned, note = extract_banned_phrases(Path(args.banned_from))
        if note:
            print(note)

    limit = 280 if args.mode == "standard" else 25000
    failed = False

    for label, body in posts:
        wlen = x_weighted_len(body)
        hits = [bp for bp in banned if bp.lower() in body.lower()]
        hashtags = len(HASHTAG_RE.findall(body))
        emojis = sum(1 for c in body if is_emoji(c))
        excls = body.count("!")

        status = "OK"
        if wlen > limit:
            status = f"FAIL (over {limit} by {wlen - limit})"
            failed = True
        elif hits:
            status = f"FAIL (banned phrase: {', '.join(hits)})"
            failed = True

        fold_note = " [past 280 fold]" if (args.mode == "premium" and wlen > 280) else ""
        print(
            f"{label}: {wlen}/{limit} X-weighted chars{fold_note} "
            f"(hashtags={hashtags}, emoji={emojis}, != {excls}) — {status}"
        )

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
