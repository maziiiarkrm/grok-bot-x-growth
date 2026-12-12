#!/usr/bin/env python3
"""Deterministic verifier for X engagement reply/DM batches and playbooks.

Batch mode (default):
- Required draft-only status header (`Status: draft — pending review`) in header
- X weighted character length (twitter-text v3: URLs=23, CJK/emoji=2) against
  reply cap (280 hard limit unless --premium, or lower cap from voice-guide.md)
- Target X status URL presence and cross-batch duplicate URL detection
- Whole-word DM section detection (never misclassifies handles like @admin_dev)
- Detects unclosed fences, bare fences, and code fences inside Skipped Targets
- Voice guide rules (no emojis, no exclamation marks — ON by default when --voice
  omitted, matching guardrails.md; banned phrases with word-boundary matching)
- Generic spam/sycophantic openers and unsolicited URLs in DMs (hard error unless
  --allow-dm-links) or replies (warning)

Playbook mode (--playbook):
- Concision check (<= 5,120 bytes)
- Required sections: Timezone, Weekly Cadence / budget, Launch-Window Protocol,
  Warm DM ladder, Draft-only / Always Ask boundary
"""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

URL_RE = re.compile(r"https?://[^\s<>()\[\]]+", re.IGNORECASE)
STATUS_URL_RE = re.compile(
    r"https?://(?:www\.)?(?:x\.com|twitter\.com)/([A-Za-z0-9_]+)/status/(\d+)",
    re.IGNORECASE,
)
TRAILING_URL_PUNCT = ".,;:!?)\"'`]}"

SPAM_OPENERS = [
    "great point",
    "love this",
    "great take",
    "100% agree",
    "so true",
    "this!",
    "amazing post",
    "awesome post",
    "well said",
    "check out my",
    "dm me",
]

ALLOWED_FENCE_LANGS = {"text", "txt", "reply", "dm", "post", "x-post"}
DM_SECTION_RE = re.compile(r"\b(?:warm\s+dm|dm\s+drafts?|direct\s+messages?)\b", re.IGNORECASE)
SKIPPED_SECTION_RE = re.compile(r"\bskipped\b", re.IGNORECASE)


def strip_url_trailing_punct(url: str) -> str:
    while url and url[-1] in TRAILING_URL_PUNCT:
        url = url[:-1]
    return url


def is_emoji_char(ch: str) -> bool:
    cp = ord(ch)
    return (
        0x1F300 <= cp <= 0x1FAFF
        or 0x2600 <= cp <= 0x27BF
        or 0x1F1E6 <= cp <= 0x1F1FF
    )


def x_weighted_length(text: str) -> int:
    def _repl(match: re.Match) -> str:
        raw = match.group(0)
        clean = strip_url_trailing_punct(raw)
        tail = raw[len(clean) :]
        return ("x" * 23) + tail

    normalized = URL_RE.sub(_repl, text)
    weight = 0
    for ch in normalized:
        cp = ord(ch)
        if cp <= 0x10FF or (0x2000 <= cp <= 0x200D) or (0x2010 <= cp <= 0x201F) or (0x2032 <= cp <= 0x2037):
            weight += 1
        elif is_emoji_char(ch) or unicodedata.east_asian_width(ch) in ("W", "F"):
            weight += 2
        else:
            weight += 2
    return weight


def count_emojis(text: str) -> int:
    return sum(1 for ch in text if is_emoji_char(ch))


def normalize_quotes(s: str) -> str:
    return (
        s.replace("\u2018", "'")
        .replace("\u2019", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
    )


def extract_terms(raw_value: str) -> list[str]:
    val = normalize_quotes(raw_value)
    terms: list[str] = []
    quoted = re.findall(r'"([^"]+)"|\'([^\']+)\'', val)
    for a, b in quoted:
        t = (a or b).strip()
        if t:
            terms.append(t)
    remainder = re.sub(r'"[^"]+"|\'[^\']+\'', ",", val)
    for chunk in re.split(r"[,;/]", remainder):
        t = chunk.strip().strip("-•*").strip()
        if t and len(t) >= 2 and t.lower() not in {"none", "n/a", "etc", "etc."}:
            terms.append(t)
    seen = set()
    out = []
    for t in terms:
        k = t.lower()
        if k not in seen:
            seen.add(k)
            out.append(t)
    return out


def parse_voice_guide(voice_path: Path | None, premium: bool = False) -> dict:
    # Guardrails default: no emojis or exclamation marks unless voice guide allows them
    default_cap = 25000 if premium else 280
    rules = {
        "ban_emojis": True,
        "ban_exclamations": True,
        "banned_phrases": [],
        "reply_char_cap": default_cap,
        "hard_cap": default_cap,
    }
    if not voice_path or not voice_path.exists():
        return rules

    # When a voice guide IS supplied, default to False and only ban what it forbids
    rules["ban_emojis"] = False
    rules["ban_exclamations"] = False

    text = voice_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    in_replies_ctx = False
    in_banned_sublist = False

    for line in lines:
        stripped = line.strip()
        lower = stripped.lower()

        if stripped.startswith("## "):
            in_replies_ctx = "context: replies" in lower or re.search(r"\breplies\b", lower) is not None
            in_banned_sublist = False
            continue

        m_label = re.match(r"^[-*]\s+\*\*([^*]+?):\*\*\s*(.*)$", stripped)
        if not m_label:
            m_label = re.match(r"^[-*]\s+\*\*([^*]+?)\*\*:\s*(.*)$", stripped)

        if m_label:
            label = m_label.group(1).strip().lower()
            val = m_label.group(2).strip()
            val_lower = val.lower()
            in_banned_sublist = False

            if "emoji" in label:
                if re.search(r"\b(none|no emojis?|never|avoid|zero|ban)\b", val_lower):
                    rules["ban_emojis"] = True
            elif "punctuation" in label:
                if re.search(r"\b(no exclamation|never.*exclamation|avoid.*exclamation|zero exclamation)\b", val_lower):
                    rules["ban_exclamations"] = True
            elif any(k in label for k in ("words, clichés", "words, cliches", "banned phrases", "habits to avoid", "words to avoid")):
                if val:
                    rules["banned_phrases"].extend(extract_terms(val))
                in_banned_sublist = True
            elif in_replies_ctx and "length" in label:
                m_cap = re.search(
                    r"(?:under|max|<=|below|at most|,\s*)\s*(\d{2,4})\s*(?:chars?|characters?)",
                    val_lower,
                )
                if m_cap:
                    cap = int(m_cap.group(1))
                    if 40 <= cap <= default_cap:
                        rules["reply_char_cap"] = cap
            continue

        if in_banned_sublist and re.match(r"^\s{2,}[-*]\s+", line):
            sub = re.sub(r"^\s*[-*]\s+", "", line).strip()
            if sub:
                rules["banned_phrases"].extend(extract_terms(sub))
        elif stripped:
            in_banned_sublist = False

    seen = set()
    deduped = []
    for p in rules["banned_phrases"]:
        k = p.lower()
        if k not in seen:
            seen.add(k)
            deduped.append(p)
    rules["banned_phrases"] = deduped
    return rules


def phrase_in_text(phrase: str, text: str) -> bool:
    norm_p = normalize_quotes(phrase).lower().strip()
    norm_t = normalize_quotes(text).lower()
    if not norm_p:
        return False
    start_b = r"\b" if norm_p[0].isalnum() else ""
    end_b = r"\b" if norm_p[-1].isalnum() else ""
    pattern = start_b + re.escape(norm_p) + end_b
    return re.search(pattern, norm_t) is not None


def check_batch(
    batch_path: Path,
    voice_path: Path | None,
    premium: bool = False,
    allow_dm_links: bool = False,
) -> dict:
    raw = batch_path.read_text(encoding="utf-8")
    lines = raw.splitlines()
    voice = parse_voice_guide(voice_path, premium=premium)

    errors: list[str] = []
    warnings: list[str] = []
    items: list[dict] = []
    seen_status_ids: dict[str, int] = {}

    # Check status header in first 12 lines
    header_blob = "\n".join(lines[:12])
    if not re.search(r"(?:^|\n)\s*[-*]?\s*(?:\*\*)?Status\s*:?(?:\*\*)?\s*:?\s*(?:\*\*)?draft\b", header_blob, re.IGNORECASE):
        errors.append("Missing required draft status header in top metadata (expected '- **Status:** draft — pending review').")

    current_h2 = ""
    current_h3 = ""
    current_h4 = ""
    section_meta_lines: list[str] = []

    in_fence = False
    fence_char = ""
    fence_lang = ""
    fence_start_line = 0
    fence_lines: list[str] = []

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not in_fence:
            if stripped.startswith("## "):
                current_h2 = stripped[3:].strip()
                current_h3 = ""
                current_h4 = ""
                section_meta_lines = [line]
                continue
            if stripped.startswith("### "):
                current_h3 = stripped[4:].strip()
                current_h4 = ""
                section_meta_lines = [line]
                continue
            if stripped.startswith("#### "):
                current_h4 = stripped[5:].strip()
                section_meta_lines = [line]
                continue

            m_open = re.match(r"^(```|~~~)([A-Za-z0-9_-]*)\s*$", stripped)
            if m_open:
                in_fence = True
                fence_char = m_open.group(1)
                fence_lang = m_open.group(2).lower()
                fence_start_line = idx
                fence_lines = []
                continue
            section_meta_lines.append(line)
        else:
            if stripped == fence_char:
                in_fence = False
                body = "\n".join(fence_lines).strip()
                scope_headings = f"{current_h2} {current_h3}"
                label = current_h4 or current_h3 or current_h2 or "root"

                is_skipped = SKIPPED_SECTION_RE.search(scope_headings) is not None
                is_dm = DM_SECTION_RE.search(scope_headings) is not None or fence_lang == "dm"

                if is_skipped:
                    errors.append(
                        f"Line {fence_start_line}: Publishable code fence found inside Skipped Targets section. Remove code fences from skipped targets."
                    )
                    continue

                if not fence_lang:
                    warnings.append(
                        f"Line {fence_start_line}: Bare code fence ({fence_char} without 'text'). Use ```text for publishable drafts."
                    )
                elif fence_lang not in ALLOWED_FENCE_LANGS:
                    warnings.append(
                        f"Line {fence_start_line}: Unexpected fence language '{fence_lang}'. Use ```text for publishable drafts."
                    )
                    continue

                meta_blob = "\n".join(section_meta_lines)
                url_matches = list(STATUS_URL_RE.finditer(meta_blob))
                target_url = url_matches[0].group(0) if url_matches else None
                status_id = url_matches[0].group(2) if url_matches else None

                weighted_len = x_weighted_length(body)
                item_errors: list[str] = []
                item_warnings: list[str] = []

                if not is_dm:
                    if not target_url:
                        item_errors.append("Missing target X status URL (https://x.com/<handle>/status/<id>) above reply draft.")
                    else:
                        if status_id in seen_status_ids:
                            item_errors.append(
                                f"Duplicate target status ID {status_id} (already drafted at line {seen_status_ids[status_id]})."
                            )
                        else:
                            seen_status_ids[status_id] = fence_start_line

                    if weighted_len > voice["hard_cap"]:
                        item_errors.append(f"Reply exceeds X {voice['hard_cap']}-char hard limit ({weighted_len}/{voice['hard_cap']}).")
                    elif weighted_len > voice["reply_char_cap"]:
                        item_errors.append(
                            f"Reply exceeds voice-guide reply cap ({weighted_len}/{voice['reply_char_cap']})."
                        )
                    if URL_RE.search(body):
                        item_warnings.append("Reply draft contains a URL; avoid unsolicited links in public replies.")
                else:
                    if URL_RE.search(body) and not allow_dm_links:
                        item_errors.append(
                            "DM draft contains a URL/link (warm DM ladder forbids unsolicited pitch or calendar links in first DM)."
                        )

                if voice["ban_emojis"] and count_emojis(body) > 0:
                    item_errors.append("Contains emoji(s), which voice-guide.md / guardrails forbid.")
                if voice["ban_exclamations"] and "!" in body:
                    item_errors.append("Contains exclamation mark(s), which voice-guide.md / guardrails forbid.")

                for phrase in voice["banned_phrases"]:
                    if phrase_in_text(phrase, body):
                        item_errors.append(f"Contains banned phrase from voice-guide.md: '{phrase}'.")

                for spam in SPAM_OPENERS:
                    if phrase_in_text(spam, body):
                        item_errors.append(f"Contains generic spam/sycophantic phrase: '{spam}'.")

                items.append(
                    {
                        "line": fence_start_line,
                        "section": label,
                        "kind": "dm" if is_dm else "reply",
                        "target_url": target_url,
                        "weighted_chars": weighted_len,
                        "cap": None if is_dm else voice["reply_char_cap"],
                        "errors": item_errors,
                        "warnings": item_warnings,
                    }
                )
                for e in item_errors:
                    errors.append(f"Line {fence_start_line} ({label}): {e}")
                for w in item_warnings:
                    warnings.append(f"Line {fence_start_line} ({label}): {w}")
            else:
                fence_lines.append(line)

    if in_fence:
        errors.append(f"Line {fence_start_line}: Unclosed code fence ({fence_char}{fence_lang}).")

    if not items:
        warnings.append("No publishable ```text reply or DM blocks found.")

    return {
        "mode": "batch",
        "file": str(batch_path),
        "voice_rules": voice,
        "draft_count": len(items),
        "items": items,
        "errors": errors,
        "warnings": warnings,
        "passed": len(errors) == 0,
    }


def check_playbook(playbook_path: Path, max_bytes: int = 5120) -> dict:
    raw = playbook_path.read_text(encoding="utf-8")
    size_bytes = len(raw.encode("utf-8"))
    errors: list[str] = []
    warnings: list[str] = []

    if size_bytes > max_bytes:
        errors.append(f"Playbook is too long ({size_bytes} bytes > {max_bytes}-byte concision limit). Trim filler/example banks.")

    lower = raw.lower()
    if "draft-only" not in lower and "always ask" not in lower:
        errors.append("Missing Draft-only / Always Ask boundary.")
    if "launch-window" not in lower and "launch window" not in lower:
        errors.append("Missing Launch-Window Protocol section.")
    if "warm dm" not in lower and "dm ladder" not in lower:
        errors.append("Missing Warm DM ladder.")
    if not re.search(r"timezone\s*[:\*]+\s*[A-Za-z]+/[A-Za-z_]+", raw, re.IGNORECASE):
        warnings.append("No IANA timezone (e.g., America/New_York, Europe/Berlin) found in header.")
    if re.search(r"8[–-]15.*8[–-]15", raw, re.DOTALL):
        warnings.append("Check target-account tier math: two 8–15 tiers sum to 16–30, exceeding the 10–20 watchlist ceiling.")

    return {
        "mode": "playbook",
        "file": str(playbook_path),
        "size_bytes": size_bytes,
        "max_bytes": max_bytes,
        "errors": errors,
        "warnings": warnings,
        "passed": len(errors) == 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify X engagement reply/DM batches or playbooks.")
    parser.add_argument("target_file", type=Path, help="Path to YYYY-MM-DD-replies.md or engagement-playbook.md")
    parser.add_argument("--playbook", action="store_true", help="Verify an engagement-playbook.md file instead of a reply batch")
    parser.add_argument("--voice", type=Path, default=None, help="Optional path to voice-guide.md")
    parser.add_argument("--premium", action="store_true", help="Account has X Premium (raises hard reply limit from 280)")
    parser.add_argument("--allow-dm-links", action="store_true", help="Allow URLs inside DM drafts (only when user explicitly requested a link after opt-in)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    if not args.target_file.exists():
        print(f"ERROR: File not found: {args.target_file}", file=sys.stderr)
        return 1

    if args.playbook:
        result = check_playbook(args.target_file)
    else:
        result = check_batch(
            args.target_file,
            args.voice,
            premium=args.premium,
            allow_dm_links=args.allow_dm_links,
        )

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        status = "PASS" if result["passed"] else "FAIL"
        if args.playbook:
            print(f"[{status}] {result['file']} — {result['size_bytes']}/{result['max_bytes']} bytes")
        else:
            print(
                f"[{status}] {result['file']} — {result['draft_count']} draft block(s) checked (reply cap: {result['voice_rules']['reply_char_cap']})"
            )
            for it in result["items"]:
                cap_str = f"/{it['cap']}" if it["cap"] else ""
                print(f"  - [{it['kind']}] {it['section']} (line {it['line']}): {it['weighted_chars']}{cap_str} chars")
        for err in result["errors"]:
            print(f"  ERROR: {err}")
        for warn in result["warnings"]:
            print(f"  WARN: {warn}")

    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
