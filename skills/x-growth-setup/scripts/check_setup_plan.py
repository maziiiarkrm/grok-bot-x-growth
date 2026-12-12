#!/usr/bin/env python3
"""Deterministic verifier for X growth bot blueprints, team setup plans, and rosters."""

import argparse
import re
import sys
from pathlib import Path

MAX_PLAN_BYTES = 6144

SECRET_PATTERNS = [
    (r"\bAAAA-[A-Za-z0-9_-]{4,}\b", "Potential bearer/API token (AAAA-...)"),
    (r"\bsk-[A-Za-z0-9_-]{12,}\b", "Potential OpenAI/API secret key (sk-...)"),
    (r"\bghp_[A-Za-z0-9]{16,}\b", "Potential GitHub PAT (ghp_...)"),
    (r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b", "Potential Slack token (xox...)"),
    (r"(?i)bearer\s+[A-Za-z0-9._-]{16,}", "Hardcoded Bearer token"),
]

UNSAFE_AUTO_POST = re.compile(
    r"(?i)\b(auto[- ]?publish|auto[- ]?post\s+without\s+approval|coordinator\s+approves\s+and\s+publishes)\b"
)

PLACEHOLDER_RE = re.compile(r"<(?:none \| quote-radar[^>]*|intel-scout: broad[^>]*|content-studio \| visual-producer[^>]*|@handle|Solo \| Standard \| Full Team|IANA timezone[^>]*|bot-name|routine-name|skill-name|Preset|first-bot-name|asks|skills|paths)>|<(?:upstream|downstream)-bot[^>]*>")


def check_secrets(text: str, label: str, errors: list[str]) -> None:
    for pat, msg in SECRET_PATTERNS:
        if re.search(pat, text):
            errors.append(f"{label}: {msg} detected — never embed secrets or tokens.")


ADDON_FILES = ["quote-radar.md", "visual-producer.md"]
WRITES_RE = re.compile(r"\*\*Writes \(sole owner\):\*\*(.*)")
PATH_RE = re.compile(r"\x60([^\x60]+)\x60")


def norm_path(p: str) -> str:
    p = p.strip().replace("./x-growth-workspace/", "")
    return p


def paths_overlap(a: str, b: str) -> bool:
    if a == b:
        return True
    return (a.endswith("/") and b.startswith(a)) or (b.endswith("/") and a.startswith(b))


def sole_writes(text: str) -> list[str]:
    m = WRITES_RE.search(text)
    if not m:
        return []
    return [norm_path(p) for p in PATH_RE.findall(m.group(1)) if "/" in p or p.endswith(".md")]


def check_ownership(bp_dir: Path, bot_files: list[str], presets_text: str, errors: list[str]) -> None:
    """Zero overlapping sole-owner writes across all blueprints (core + add-ons) and a consistent presets map."""
    owners: dict[str, list[str]] = {}
    for fname in bot_files:
        p = bp_dir / fname
        if p.exists():
            owners[fname[:-3]] = sole_writes(p.read_text(encoding="utf-8"))
    names = list(owners)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            for pa in owners[a]:
                for pb in owners[b]:
                    if paths_overlap(pa, pb):
                        errors.append(f"Overlapping sole-owner write: '{pa}' ({a}) vs '{pb}' ({b}).")
    rows = []
    in_map = False
    for line in presets_text.splitlines():
        if line.startswith("## "):
            in_map = "single-owner file map" in line.lower()
            continue
        if in_map and line.strip().startswith("|") and not re.match(r"^\|[\s:|-]+\|$", line.strip()):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and cells[0].lower().startswith("workspace path"):
                continue
            rows.append(([norm_path(p) for p in PATH_RE.findall(cells[0])], " ".join(cells[1:])))
    if not rows:
        errors.append("presets.md: single-owner file map table not found.")
        return
    seen: list[tuple[str, int]] = []
    for idx, (paths, _) in enumerate(rows):
        for p in paths:
            for q, j in seen:
                if j != idx and paths_overlap(p, q):
                    errors.append(f"presets.md: path '{p}' appears in two file-map rows (row {j + 1} and {idx + 1}).")
            seen.append((p, idx))
    for bot, paths in owners.items():
        for p in paths:
            row = next((r for r in rows if any(paths_overlap(p, q) for q in r[0])), None)
            if row is None:
                errors.append(f"presets.md: {bot} writes '{p}' but the file map has no row for it.")
            elif bot not in row[1]:
                errors.append(f"presets.md: file-map row for '{p}' does not name its owner '{bot}'.")


def check_blueprints(bp_dir: Path) -> list[str]:
    errors: list[str] = []
    if not bp_dir.is_dir():
        return [f"Blueprints directory not found: {bp_dir}"]

    required_bot_files = [
        "intel-scout.md",
        "content-studio.md",
        "quality-reviewer.md",
        "engagement-strategist.md",
        "growth-ops-auditor.md",
        "coordinator.md",
    ] + ADDON_FILES
    presets = bp_dir / "presets.md"
    if not presets.exists():
        errors.append("Missing presets.md in blueprints directory.")
    else:
        pt = presets.read_text(encoding="utf-8")
        check_secrets(pt, "presets.md", errors)
        for token in ["Solo", "Standard", "Full Team", "intel-scout", "do not carry over", "public unless restricted",
                      "Optional add-ons", "quote-radar", "visual-producer", "enabled: false", "2 clean"]:
            if token.lower() not in pt.replace("**", "").lower():
                errors.append(f"presets.md missing required rule/term: '{token}'")

    roster_tpl = bp_dir / "team-roster-template.md"
    if not roster_tpl.exists():
        errors.append("Missing team-roster-template.md in blueprints directory.")
    else:
        rtt = roster_tpl.read_text(encoding="utf-8").lower()
        for token in ["bot id", "consumes from", "hands off to", "no proxy approval", "optional add-ons", "x read budget", "visuals/ owner"]:
            if token not in rtt:
                errors.append(f"team-roster-template.md missing required column/rule: '{token}'")

    for fname in required_bot_files:
        p = bp_dir / fname
        if not p.exists():
            errors.append(f"Missing bot blueprint: {fname}")
            continue
        t = p.read_text(encoding="utf-8")
        check_secrets(t, fname, errors)
        for field in ["**Name:**", "**Job:**", "**Description:**", "**Never:**"]:
            if field not in t:
                errors.append(f"{fname}: missing 4-line brief field {field}")
        for sec in ["## Approval rules", "## Connector & API-key setup", "## First-run checklist"]:
            if sec not in t:
                errors.append(f"{fname}: missing section '{sec}'")
        if "do not carry over" not in t.lower():
            errors.append(f"{fname}: missing Grok Bot template non-carryover note")
        tl = t.lower()
        if "enabled: false" not in tl:
            errors.append(f"{fname}: routines must start 'enabled: false'")
        if "second fresh input" not in tl and fname != "coordinator.md":
            errors.append(f"{fname}: missing 2nd-fresh-input Test gate")
        if "## links" not in tl or "consumes from" not in tl or "hands off to" not in tl:
            errors.append(f"{fname}: missing '## Links' with Consumes from / Hands off to")
        if "**writes (sole owner):**" not in tl:
            errors.append(f"{fname}: missing 'Writes (sole owner):' line")
        if fname in ADDON_FILES:
            for token in ["opt-in add-on", "## when to add"]:
                if token not in tl:
                    errors.append(f"{fname}: add-on blueprint missing '{token}'")
        if fname == "quote-radar.md" and not ("intel-scout" in tl and "read budget" in tl):
            errors.append("quote-radar.md: must document the X read budget coordinated with intel-scout")
        if fname == "visual-producer.md" and "ownership transfer" not in tl:
            errors.append("visual-producer.md: must document the visuals/ ownership transfer rule")
    if presets.exists():
        check_ownership(bp_dir, required_bot_files, presets.read_text(encoding="utf-8"), errors)
    return errors


def check_plan(plan_path: Path, roster_path: Path | None) -> list[str]:
    errors: list[str] = []
    if not plan_path.exists():
        return [f"Plan file not found: {plan_path}"]

    raw = plan_path.read_bytes()
    if len(raw) > MAX_PLAN_BYTES:
        errors.append(f"Plan exceeds {MAX_PLAN_BYTES} bytes ({len(raw)} bytes).")

    text = raw.decode("utf-8", errors="replace")
    check_secrets(text, plan_path.name, errors)

    if PLACEHOLDER_RE.search(text):
        errors.append(f"{plan_path.name}: contains unresolved template placeholder(s).")

    if not re.search(r"(?i)status:\s*\*?\*?\s*draft\s*[—–-]\s*pending user approval", text):
        errors.append(f"{plan_path.name}: missing 'Status: draft — pending user approval'.")

    preset_m = re.search(r"(?i)\*\*Preset:\*\*\s*(Solo|Standard|Full Team)\b", text)
    if not preset_m:
        preset_m = re.search(r"(?i)Preset:\s*(Solo|Standard|Full Team)\b", text)
    if not preset_m:
        errors.append(f"{plan_path.name}: missing valid Preset (Solo, Standard, or Full Team).")
        preset = ""
    else:
        preset = preset_m.group(1).lower()

    if not re.search(r"(?i)(?:Timezone:\*?\*?\s*)(?:UTC|[A-Za-z]+/[A-Za-z0-9_+-]+)", text):
        errors.append(f"{plan_path.name}: missing IANA timezone or UTC.")

    if "enabled: false" not in text.lower() and "switched off" not in text.lower():
        errors.append(f"{plan_path.name}: routines must explicitly start switched off (enabled: false).")

    if "second fresh input" not in text.lower() and "2nd fresh input" not in text.lower():
        errors.append(f"{plan_path.name}: missing 2nd-fresh-input Test gate for routines.")

    if "do not carry over" not in text.lower() and "do **not** carry over" not in text.lower():
        errors.append(f"{plan_path.name}: missing note that custom MCPs/scripts/code do not carry over in Grok Bot templates.")

    if "public" not in text.lower():
        errors.append(f"{plan_path.name}: missing warning that template links are public unless restricted.")

    if "## Pending User Confirmations" not in text:
        errors.append(f"{plan_path.name}: missing '## Pending User Confirmations' section.")

    if preset in ("standard", "full team"):
        if "intel-scout" not in text.lower():
            errors.append(f"{plan_path.name}: multi-bot preset must name 'intel-scout' as sole X-read gatekeeper.")
        if "2 clean" not in text.lower() and "two clean" not in text.lower():
            errors.append(f"{plan_path.name}: multi-bot plan must state the 2-clean-runs Coordinator gate.")

    addons = re.search(r"(?im)optional add-ons:\**\s*(.+)$", text)
    if addons and "quote-radar" in addons.group(1).lower() and "read budget" not in text.lower():
        errors.append(f"{plan_path.name}: quote-radar add-on needs an X read budget agreed with intel-scout.")

    if UNSAFE_AUTO_POST.search(text):
        # Allow only if clearly negated ("no auto-publish", "never auto-post", "refused")
        for m in UNSAFE_AUTO_POST.finditer(text):
            ctx = text[max(0, m.start() - 35):m.start()].lower()
            if not any(neg in ctx for neg in ("no ", "never ", "not ", "zero ", "refus", "reject", "cannot ")):
                errors.append(f"{plan_path.name}: unsafe auto-publish/proxy-approval phrasing found: '{m.group(0)}'")

    if roster_path is not None:
        if not roster_path.exists():
            errors.append(f"Roster file not found: {roster_path}")
        else:
            rt = roster_path.read_text(encoding="utf-8", errors="replace")
            check_secrets(rt, roster_path.name, errors)
            if PLACEHOLDER_RE.search(rt):
                errors.append(f"{roster_path.name}: contains unresolved template placeholder(s).")
            if preset in ("standard", "full team") and "intel-scout" not in rt.lower():
                errors.append(f"{roster_path.name}: multi-bot roster must include 'intel-scout'.")
            if "bot id" not in rt.lower():
                errors.append(f"{roster_path.name}: missing 'Bot ID' column (record each created bot's real ID/name).")
            if preset in ("standard", "full team") and not ("consumes from" in rt.lower() and "hands off to" in rt.lower()):
                errors.append(f"{roster_path.name}: multi-bot roster must include 'Consumes from' and 'Hands off to' link columns.")

    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify X growth blueprints, setup plans, and rosters.")
    ap.add_argument("--blueprints", help="Path to blueprints/ directory")
    ap.add_argument("--plan", help="Path to team-setup-plan.md")
    ap.add_argument("--roster", help="Optional path to team-roster.md")
    args = ap.parse_args()

    if not args.blueprints and not args.plan:
        ap.error("Provide --blueprints and/or --plan")

    errors: list[str] = []
    if args.blueprints:
        errors.extend(check_blueprints(Path(args.blueprints)))
    if args.plan:
        errors.extend(check_plan(Path(args.plan), Path(args.roster) if args.roster else None))

    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        return 1

    parts = []
    if args.blueprints:
        parts.append(f"blueprints={args.blueprints}")
    if args.plan:
        size = Path(args.plan).stat().st_size
        parts.append(f"plan={args.plan} ({size}/{MAX_PLAN_BYTES} bytes)")
    if args.roster:
        parts.append(f"roster={args.roster}")
    print(f"[PASS] " + ", ".join(parts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
