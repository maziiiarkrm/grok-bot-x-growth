#!/usr/bin/env python3
"""Filter candidate X post IDs or status URLs against seen-ids.md and optionally commit new IDs."""
import argparse
import re
import sys
from pathlib import Path

RAW_ID_RE = re.compile(r"^\d{5,}$")
STATUS_URL_RE = re.compile(r"(?:x\.com|twitter\.com)/[^/\s]+/status/(\d{5,})(?:[/?#]|$)")
SEEN_ID_RE = re.compile(r"\b\d{5,}\b")


def normalize_candidate(token: str) -> str | None:
    token = token.strip()
    if not token:
        return None
    if RAW_ID_RE.match(token):
        return token
    m = STATUS_URL_RE.search(token)
    if m:
        return m.group(1)
    return None


def load_seen(path: Path) -> set[str]:
    if not path.exists():
        return set()
    return set(SEEN_ID_RE.findall(path.read_text(encoding="utf-8")))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Deduplicate X post IDs or status URLs against seen-ids.md."
    )
    parser.add_argument("--seen", required=True, help="Path to seen-ids.md")
    parser.add_argument(
        "--ids", required=True, help="Comma-separated candidate post IDs or X status URLs"
    )
    parser.add_argument("--commit", action="store_true", help="Append unseen IDs to seen-ids.md")
    args = parser.parse_args()

    raw_tokens = [x.strip() for x in args.ids.split(",") if x.strip()]
    if not raw_tokens:
        print("ERROR: provide at least one post ID or X status URL in --ids.", file=sys.stderr)
        return 1

    invalid: list[str] = []
    deduped_batch: list[str] = []
    seen_in_batch: set[str] = set()
    batch_dupes = 0

    for tok in raw_tokens:
        norm = normalize_candidate(tok)
        if norm is None:
            invalid.append(tok)
            continue
        if norm in seen_in_batch:
            batch_dupes += 1
            continue
        seen_in_batch.add(norm)
        deduped_batch.append(norm)

    if invalid:
        print(
            f"ERROR: invalid post ID(s) or non-status URL(s): {', '.join(invalid)}",
            file=sys.stderr,
        )
        return 1

    seen_path = Path(args.seen)
    if not seen_path.exists():
        print(f"note: {seen_path} does not exist yet (0 seen IDs)")

    seen = load_seen(seen_path)
    unseen = [cid for cid in deduped_batch if cid not in seen]
    skipped = [cid for cid in deduped_batch if cid in seen]

    print(f"unseen ({len(unseen)}): {', '.join(unseen) if unseen else 'none'}")
    print(f"skipped ({len(skipped)}): {', '.join(skipped) if skipped else 'none'}")
    if batch_dupes:
        print(f"batch_duplicates_collapsed: {batch_dupes}")

    if args.commit and unseen:
        seen_path.parent.mkdir(parents=True, exist_ok=True)
        if not seen_path.exists():
            seen_path.write_text("# Seen Post IDs\n", encoding="utf-8")
        else:
            existing = seen_path.read_text(encoding="utf-8")
            if existing and not existing.endswith("\n"):
                with seen_path.open("a", encoding="utf-8") as f:
                    f.write("\n")
        with seen_path.open("a", encoding="utf-8") as f:
            for cid in unseen:
                f.write(f"- {cid}\n")
        print(f"committed {len(unseen)} new ID(s) to {seen_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
