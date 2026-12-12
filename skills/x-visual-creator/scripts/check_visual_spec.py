#!/usr/bin/env python3
"""Deterministic verifier for X visual briefs and rendered PNG/JPEG images."""

import argparse
import re
import struct
import sys
from pathlib import Path

MAX_BRIEF_BYTES = 5120
MAX_IMAGE_BYTES = 5 * 1024 * 1024  # 5 MB X image limit
MIN_SHORT_SIDE = 600
MIN_RATIO = 0.75   # 3:4 / 4:5 portrait
MAX_RATIO = 2.0    # up to 2:1 landscape

PLACEHOLDER_RE = re.compile(
    r"<(?:Title|@handle|Data Chart \|[^>]+|16:9 \([^>]+\)|Exact CSV/URL[^>]+|Plain-English X alt text[^>]+)>"
)


def get_image_dimensions(path: Path) -> tuple[int, int] | None:
    data = path.read_bytes()
    # PNG
    if len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        w, h = struct.unpack(">II", data[16:24])
        return w, h
    # JPEG
    if len(data) >= 4 and data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                break
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", data[i + 5 : i + 9])
                return w, h
            if i + 4 > len(data):
                break
            seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
            if seg_len < 2:
                break
            i += 2 + seg_len
    return None


def check_brief(brief_path: Path) -> list[str]:
    errors: list[str] = []
    if not brief_path.exists():
        return [f"Brief file not found: {brief_path}"]

    raw = brief_path.read_bytes()
    if len(raw) > MAX_BRIEF_BYTES:
        errors.append(f"Brief exceeds {MAX_BRIEF_BYTES} bytes ({len(raw)} bytes).")

    text = raw.decode("utf-8", errors="replace")
    if PLACEHOLDER_RE.search(text):
        errors.append("Brief contains unresolved template placeholder(s).")

    if not re.search(r"(?i)status:\s*\*?\*?\s*draft\s*[—–-]\s*pending review", text):
        errors.append("Missing 'Status: draft — pending review'.")

    if not re.search(r"\b(16:9|1:1|4:5|1\.91:1)\b", text):
        errors.append("Missing X-friendly aspect ratio (16:9, 1:1, 4:5, or 1.91:1).")

    if "## Data Source" not in text:
        errors.append("Missing '## Data Source' section.")

    if "## Caption Pairing" not in text:
        errors.append("Missing '## Caption Pairing' section.")

    alt_m = re.search(r"## Alt Text\s*\n(.*?)(?=\n## |\Z)", text, re.S)
    if not alt_m:
        errors.append("Missing '## Alt Text' section.")
    else:
        alt = re.sub(r"^[>\s]+", "", alt_m.group(1).strip(), flags=re.M).strip()
        if len(alt) < 20:
            errors.append(f"Alt text is too short ({len(alt)} chars; min 20).")
        elif len(alt) > 1000:
            errors.append(f"Alt text exceeds X's 1,000-character limit ({len(alt)} chars).")

    return errors


def check_image(img_path: Path) -> tuple[list[str], str]:
    errors: list[str] = []
    if not img_path.exists():
        return [f"Image file not found: {img_path}"], ""

    size = img_path.stat().st_size
    if size == 0:
        return [f"Image file is empty: {img_path}"], ""
    if size > MAX_IMAGE_BYTES:
        errors.append(f"Image exceeds X's 5 MB limit ({size} bytes).")

    dims = get_image_dimensions(img_path)
    if dims is None:
        errors.append(f"Unsupported or unreadable image format (expected PNG or JPEG): {img_path.name}")
        return errors, ""

    w, h = dims
    if min(w, h) < MIN_SHORT_SIDE:
        errors.append(f"Image resolution too low for crisp X display ({w}x{h}; shortest side < {MIN_SHORT_SIDE}px).")

    ratio = w / h if h else 0.0
    if not (MIN_RATIO <= ratio <= MAX_RATIO):
        errors.append(f"Aspect ratio {w}x{h} ({ratio:.2f}) is outside X-friendly bounds ({MIN_RATIO}..{MAX_RATIO}).")

    return errors, f"{w}x{h}, {size} bytes"


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify X visual brief and optional rendered image.")
    ap.add_argument("--brief", required=True, help="Path to visual brief markdown file")
    ap.add_argument("--image", help="Optional path to rendered PNG/JPEG file")
    args = ap.parse_args()

    errors = check_brief(Path(args.brief))
    img_info = ""
    if args.image:
        img_errs, img_info = check_image(Path(args.image))
        errors.extend(img_errs)

    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        return 1

    bsize = Path(args.brief).stat().st_size
    msg = f"[PASS] brief={args.brief} ({bsize}/{MAX_BRIEF_BYTES} bytes)"
    if img_info:
        msg += f", image={args.image} ({img_info})"
    print(msg)
    return 0


if __name__ == "__main__":
    sys.exit(main())
