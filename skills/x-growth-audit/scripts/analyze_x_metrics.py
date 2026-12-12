#!/usr/bin/env python3
"""Deterministic X growth metrics analyzer, voice-guide staleness checker, and audit verifier."""

import argparse
import csv
import datetime as dt
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

REQUIRED_CSV_COLS = {
    "date",
    "post_url",
    "pillar",
    "format",
    "impressions",
    "likes",
    "replies",
    "reposts",
    "bookmarks",
    "profile_visits",
    "new_follows",
}


def parse_nonneg_int(val: str | None, col: str, row_num: int, warnings: list[str]) -> int:
    raw = (val or "").strip().replace(",", "")
    if not raw:
        warnings.append(f"Row {row_num}: empty value in '{col}', treated as 0.")
        return 0
    try:
        num = float(raw)
    except ValueError:
        warnings.append(f"Row {row_num}: non-numeric value '{val}' in '{col}', treated as 0.")
        return 0
    if not math.isfinite(num) or num < 0:
        warnings.append(f"Row {row_num}: invalid number '{val}' in '{col}', treated as 0.")
        return 0
    return int(num)


def pct(num: float, den: float) -> float:
    return round((num / den) * 100.0, 2) if den > 0 else 0.0


def analyze_csv(csv_path: Path) -> dict:
    if not csv_path.is_file():
        return {"error": f"CSV path is not a regular file: {csv_path}"}

    warnings: list[str] = []
    try:
        f = csv_path.open("r", encoding="utf-8-sig", newline="")
    except OSError as exc:
        return {"error": f"Could not open CSV: {exc}"}

    with f:
        try:
            reader = csv.DictReader(f)
            fieldnames = {(c or "").strip() for c in (reader.fieldnames or [])}
        except UnicodeError as exc:
            return {"error": f"CSV encoding error (expected UTF-8): {exc}"}

        missing_cols = sorted(REQUIRED_CSV_COLS - fieldnames)
        if missing_cols:
            return {"error": f"CSV missing required columns: {', '.join(missing_cols)}"}

        rows = []
        seen_urls: set[str] = set()
        for row_num, raw_row in enumerate(reader, start=2):
            row = {(k or "").strip(): v for k, v in raw_row.items()}
            url = (row.get("post_url") or "").strip()
            if url and url in seen_urls:
                warnings.append(f"Row {row_num}: duplicate post_url '{url}' skipped.")
                continue
            if url:
                seen_urls.add(url)

            imp = parse_nonneg_int(row.get("impressions"), "impressions", row_num, warnings)
            likes = parse_nonneg_int(row.get("likes"), "likes", row_num, warnings)
            replies = parse_nonneg_int(row.get("replies"), "replies", row_num, warnings)
            reposts = parse_nonneg_int(row.get("reposts"), "reposts", row_num, warnings)
            bookmarks = parse_nonneg_int(row.get("bookmarks"), "bookmarks", row_num, warnings)
            visits = parse_nonneg_int(row.get("profile_visits"), "profile_visits", row_num, warnings)
            follows = parse_nonneg_int(row.get("new_follows"), "new_follows", row_num, warnings)
            eng = likes + replies + reposts + bookmarks
            rows.append(
                {
                    "date": (row.get("date") or "").strip(),
                    "post_url": url,
                    "pillar": (row.get("pillar") or "Unassigned").strip(),
                    "format": (row.get("format") or "unknown").strip(),
                    "impressions": imp,
                    "likes": likes,
                    "replies": replies,
                    "reposts": reposts,
                    "bookmarks": bookmarks,
                    "engagements": eng,
                    "eng_rate_pct": pct(eng, imp),
                    "bookmark_rate_pct": pct(bookmarks, imp),
                    "profile_visits": visits,
                    "new_follows": follows,
                }
            )

    if not rows:
        return {"error": "CSV has 0 valid data rows."}

    tot_imp = sum(r["impressions"] for r in rows)
    tot_likes = sum(r["likes"] for r in rows)
    tot_replies = sum(r["replies"] for r in rows)
    tot_reposts = sum(r["reposts"] for r in rows)
    tot_bookmarks = sum(r["bookmarks"] for r in rows)
    tot_eng = tot_likes + tot_replies + tot_reposts + tot_bookmarks
    tot_visits = sum(r["profile_visits"] for r in rows)
    tot_follows = sum(r["new_follows"] for r in rows)

    def group_by(key: str) -> list[dict]:
        buckets = defaultdict(list)
        for r in rows:
            buckets[r[key]].append(r)
        out = []
        for k, items in buckets.items():
            imp = sum(i["impressions"] for i in items)
            eng = sum(i["engagements"] for i in items)
            fol = sum(i["new_follows"] for i in items)
            out.append(
                {
                    key: k,
                    "posts": len(items),
                    "low_sample": len(items) < 3,
                    "impressions": imp,
                    "avg_impressions": round(imp / len(items), 1),
                    "eng_rate_pct": pct(eng, imp),
                    "new_follows": fol,
                    "impression_share_pct": pct(imp, tot_imp),
                    "follow_share_pct": pct(fol, tot_follows),
                }
            )
        return sorted(out, key=lambda x: x["impressions"], reverse=True)

    # Pillar x Format cross-tab for confound visibility
    pxf_buckets = defaultdict(list)
    for r in rows:
        pxf_buckets[(r["pillar"], r["format"])].append(r)
    pillar_x_format = [
        {
            "pillar": p,
            "format": fmt,
            "posts": len(items),
            "avg_impressions": round(sum(i["impressions"] for i in items) / len(items), 1),
            "new_follows": sum(i["new_follows"] for i in items),
        }
        for (p, fmt), items in sorted(pxf_buckets.items())
    ]

    dates = sorted(r["date"] for r in rows if r["date"])
    ranked = [r for r in rows if r["impressions"] > 0] or rows
    sorted_posts = sorted(ranked, key=lambda r: (r["impressions"], r["engagements"]), reverse=True)

    return {
        "posts_count": len(rows),
        "date_range": {"min": dates[0], "max": dates[-1]} if dates else None,
        "totals": {
            "impressions": tot_imp,
            "likes": tot_likes,
            "replies": tot_replies,
            "reposts": tot_reposts,
            "bookmarks": tot_bookmarks,
            "engagements": tot_eng,
            "eng_rate_pct": pct(tot_eng, tot_imp),
            "bookmark_rate_pct": pct(tot_bookmarks, tot_imp),
            "profile_visits": tot_visits,
            "new_follows": tot_follows,
            "visit_to_follow_pct": pct(tot_follows, tot_visits),
        },
        "by_pillar": group_by("pillar"),
        "by_format": group_by("format"),
        "pillar_x_format": pillar_x_format,
        "top_posts": sorted_posts[:3],
        "bottom_posts": sorted_posts[-2:] if len(sorted_posts) >= 2 else sorted_posts,
        "warnings": warnings,
    }


def compute_wow(curr: dict, prev: dict) -> dict:
    ct = curr["totals"]
    pt = prev["totals"]
    return {
        "impressions_delta": ct["impressions"] - pt["impressions"],
        "impressions_delta_pct": pct(ct["impressions"] - pt["impressions"], pt["impressions"]),
        "eng_rate_pp_delta": round(ct["eng_rate_pct"] - pt["eng_rate_pct"], 2),
        "new_follows_delta": ct["new_follows"] - pt["new_follows"],
        "new_follows_delta_pct": pct(ct["new_follows"] - pt["new_follows"], pt["new_follows"]),
    }


def check_voice_freshness(voice_path: Path, today: dt.date) -> dict:
    raw = voice_path.read_text(encoding="utf-8")
    m = re.search(r"last\s+refreshed[^:\n]*:(?:\*\*)?\s*(?:\*\*)?(\d{4}-\d{2}-\d{2})", raw, re.IGNORECASE)
    if not m:
        return {"last_refreshed": None, "age_days": None, "stale": True, "note": "No Last refreshed YYYY-MM-DD date found."}
    try:
        ref_date = dt.date.fromisoformat(m.group(1))
    except ValueError:
        return {"last_refreshed": m.group(1), "age_days": None, "stale": True, "note": f"Invalid Last refreshed date: {m.group(1)}"}
    age = (today - ref_date).days
    if age < 0:
        return {"last_refreshed": m.group(1), "age_days": age, "stale": False, "warning": f"Last refreshed date {m.group(1)} is in the future relative to {today.isoformat()}."}
    return {
        "last_refreshed": m.group(1),
        "age_days": age,
        "stale": age > 30,
        "note": f"Stale ({age} days old > 30-day refresh threshold)" if age > 30 else f"Fresh ({age} days old)",
    }


def verify_audit_file(audit_path: Path, max_bytes: int = 6144) -> dict:
    raw = audit_path.read_text(encoding="utf-8")
    size_bytes = len(raw.encode("utf-8"))
    errors: list[str] = []
    warnings: list[str] = []

    if size_bytes > max_bytes:
        errors.append(f"Audit file is too long ({size_bytes} bytes > {max_bytes}-byte concision limit).")
    elif size_bytes > int(max_bytes * 0.9):
        warnings.append(f"Audit file is near the byte cap ({size_bytes}/{max_bytes} bytes).")

    header_blob = "\n".join(raw.splitlines()[:12])
    if not re.search(r"(?:^|\n)\s*[-*]?\s*(?:\*\*)?Status\s*:?(?:\*\*)?\s*:?\s*(?:\*\*)?(?:draft|review)\b", header_blob, re.IGNORECASE):
        errors.append("Missing required approval-pending Status header in top metadata.")

    lower = raw.lower()
    for label, pattern in [
        ("Performance section", r"(?:^|\n)##\s+.*\bperformance\b"),
        ("Ops / Routines section", r"(?:^|\n)##\s+.*\b(?:ops|routines?|bot\s+hygiene)\b"),
        ("Voice-Guide Drift section", r"(?:^|\n)##\s+.*\bvoice\b"),
        ("Next Week Changes section", r"(?:^|\n)##\s+.*\b(?:next\s+week|changes|actions)\b"),
        ("Pending User Confirmations section", r"(?:^|\n)##\s+.*\b(?:pending|confirmations?)\b"),
    ]:
        if not re.search(pattern, lower):
            errors.append(f"Missing required {label}.")

    # Enforce <= 5 numbered items inside Next Week's Concrete Changes
    m_changes = re.search(
        r"(?:^|\n)##\s+[^\n]*\b(?:next\s+week|changes|actions)\b[^\n]*\n(.*?)(?=\n##\s+|\Z)",
        raw,
        re.IGNORECASE | re.DOTALL,
    )
    if m_changes:
        numbered = re.findall(r"(?:^|\n)\s*\d+\.\s+", m_changes.group(1))
        if len(numbered) > 5:
            errors.append(f"Next Week's Concrete Changes has {len(numbered)} items (max 5 allowed).")

    # Reject unresolved template placeholders
    placeholders = re.findall(r"<(?:@handle|exact [^>]+|Specific, testable change|routine, runs[^>]+|task, count[^>]+|impressions, likes[^>]+)>", raw)
    if placeholders:
        errors.append(f"Unresolved template placeholder(s) found: {', '.join(placeholders[:3])}")

    if not re.search(r"timezone\s*[:\*]+\s*(?:UTC|[A-Za-z]+/[A-Za-z_]+)", raw, re.IGNORECASE):
        warnings.append("No IANA timezone or UTC found in header.")

    return {
        "mode": "audit_verify",
        "file": str(audit_path),
        "size_bytes": size_bytes,
        "max_bytes": max_bytes,
        "errors": errors,
        "warnings": warnings,
        "passed": len(errors) == 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze X metrics CSV, check voice-guide staleness, or verify an audit file.")
    parser.add_argument("--csv", type=Path, default=None, help="Path to current period metrics CSV")
    parser.add_argument("--prev", type=Path, default=None, help="Optional path to previous period metrics CSV for WoW deltas")
    parser.add_argument("--voice", type=Path, default=None, help="Path to voice-guide.md")
    parser.add_argument("--audit", type=Path, default=None, help="Verify a saved weekly-audit.md file")
    parser.add_argument("--today", type=str, default=None, help="Override today's date (YYYY-MM-DD)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    try:
        today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    except ValueError:
        print(f"ERROR: Invalid --today date (expected YYYY-MM-DD): {args.today}", file=sys.stderr)
        return 1

    if args.audit:
        if not args.audit.is_file():
            print(f"ERROR: Audit file not found: {args.audit}", file=sys.stderr)
            return 1
        res = verify_audit_file(args.audit)
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            status = "PASS" if res["passed"] else "FAIL"
            print(f"[{status}] {res['file']} — {res['size_bytes']}/{res['max_bytes']} bytes")
            for e in res["errors"]:
                print(f"  ERROR: {e}")
            for w in res["warnings"]:
                print(f"  WARN: {w}")
        return 0 if res["passed"] else 1

    out: dict = {"today": today.isoformat()}
    has_err = False
    curr_metrics = None
    if args.csv:
        if not args.csv.is_file():
            out["metrics"] = {"error": f"CSV not found: {args.csv}"}
            has_err = True
        else:
            curr_metrics = analyze_csv(args.csv)
            out["metrics"] = curr_metrics
            if "error" in curr_metrics:
                has_err = True

    if args.prev:
        if not args.prev.is_file():
            out["prev_metrics"] = {"error": f"Previous CSV not found: {args.prev}"}
            has_err = True
        else:
            prev_metrics = analyze_csv(args.prev)
            out["prev_metrics"] = prev_metrics
            if "error" in prev_metrics:
                has_err = True
            elif curr_metrics and "error" not in curr_metrics:
                out["wow_deltas"] = compute_wow(curr_metrics, prev_metrics)

    if args.voice:
        if not args.voice.is_file():
            out["voice_freshness"] = {"error": f"Voice guide not found: {args.voice}"}
            has_err = True
        else:
            out["voice_freshness"] = check_voice_freshness(args.voice, today)

    print(json.dumps(out, indent=2))
    return 1 if has_err else 0


if __name__ == "__main__":
    sys.exit(main())
