#!/usr/bin/env python3
"""Verify X profile field limits deterministically (with X weighted post counting)."""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

URL_RE = re.compile(r"https?://\S+", re.IGNORECASE)


def x_weighted_len(text: str, count_urls_as_23: bool = True) -> int:
    """Approximate X weighted character count (URLs=23, wide/CJK/emoji=2)."""
    if count_urls_as_23:
        urls = URL_RE.findall(text)
        stripped = URL_RE.sub("", text)
        total = 23 * len(urls)
    else:
        stripped = text
        total = 0
    for ch in stripped:
        cp = ord(ch)
        if cp >= 0x1F000 or unicodedata.east_asian_width(ch) in ("W", "F"):
            total += 2
        else:
            total += 1
    return total


def main() -> int:
    parser = argparse.ArgumentParser(description="Check X profile character limits.")
    parser.add_argument("--name", default="", help="Display name (max 50 chars)")
    parser.add_argument("--bio", default="", help="Bio text (max 160 chars)")
    parser.add_argument("--pin", default="", help="Pinned post text (max 280 weighted chars unless --premium)")
    parser.add_argument("--pin-file", default="", help="Read pinned post text from a file")
    parser.add_argument("--premium", action="store_true", help="Allow X Premium long pinned post (>280 chars)")
    args = parser.parse_args()

    pin_text = args.pin
    if args.pin_file:
        pin_text = Path(args.pin_file).read_text(encoding="utf-8").strip()

    if not any(s.strip() for s in (args.name, args.bio, pin_text)):
        print("ERROR: provide at least one non-empty field (--name, --bio, --pin, or --pin-file).", file=sys.stderr)
        return 1

    ok = True
    if args.name.strip():
        n = x_weighted_len(args.name.strip(), count_urls_as_23=False)
        status = "OK" if n <= 50 else "OVER"
        if n > 50:
            ok = False
        print(f"display_name: {n}/50 ({status})")
    if args.bio.strip():
        b = x_weighted_len(args.bio.strip(), count_urls_as_23=False)
        status = "OK" if b <= 160 else "OVER"
        if b > 160:
            ok = False
        print(f"bio: {b}/160 ({status})")
    if pin_text.strip():
        p = x_weighted_len(pin_text.strip(), count_urls_as_23=True)
        limit = 25000 if args.premium else 280
        status = "OK" if p <= limit else "OVER"
        if p > limit:
            ok = False
        label = "premium" if args.premium else "standard"
        print(f"pinned_post ({label}): {p}/{limit} ({status})")

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
