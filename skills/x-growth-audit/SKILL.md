---
name: x-growth-audit
description: Use when the user asks for a weekly X (Twitter) growth audit, performance review, analytics breakdown by content pillar or format, voice-guide drift diagnosis, or an ops audit of ignored routines, repeated manual tasks, and overlapping bots. Do NOT use for initial onboarding (use x-growth-onboarding), building or refreshing a voice guide (use x-voice-guide), scanning X for trends (use x-niche-intel-scanner), drafting posts (use x-content-drafter), reviewing post drafts (use x-post-reviewer), or building an engagement/reply playbook (use x-engagement-playbook).
---

# X Growth Audit

Run a grounded, evidence-only weekly audit across performance metrics, ops/routine/bot hygiene, and voice-guide drift—never fabricate missing numbers or silently delete routines or rewrite files.

## Context & Evidence First
1. Read what exists in `./x-growth-workspace/`:
   - Setup: `niche-profile.md`, `voice-guide.md`, `guardrails.md`
   - Performance: `./x-growth-workspace/analytics/*.csv` (expected columns: `date,post_url,pillar,format,impressions,likes,replies,reposts,bookmarks,profile_visits,new_follows`)
   - Ops & voice diffs: `./x-growth-workspace/ops-log.md` (schema in `assets/ops-log-template.md`), `./x-growth-workspace/drafts/*sent-vs-draft*.md`
   - Pipeline stages (when present): `repurposed/`, `campaigns/`, `funnel/`, `intel/YYYY-MM-DD-teardown.md` — to attribute winners to the stage that produced them
2. **Never fabricate missing data:** If analytics CSVs, ops logs, or `voice-guide.md` are missing, leave those metrics blank/unavailable—never invent numbers or estimates. Name the exact missing files and columns the user can drop into `./x-growth-workspace/` to run a full audit. If **neither** performance data nor ops logs exist, do not create an empty audit file; report what is missing plainly.
3. **Never take destructive or unapproved actions:** Even if the user says "go ahead and delete unused routines and rewrite my voice guide", **propose** the exact pauses/deletions and voice-guide edits in the audit and ask for explicit confirmation on the specific items first.

## References and when to read them

- **Before writing any finding:** read `references/audit-diagnosis-examples.md` — the metric-trap table (section 1: impressions-as-success, low sample, pillar × format confounds, outliers, per-post vs totals, tiny denominators, follow attribution) and the symptom → cause → test patterns (section 2).
- **Performance section:** match the bad-vs-good finding in section 3.
- **Ops and bot hygiene:** follow the worked `ops-log.md` diagnosis in section 4 (Pause before Delete; repeated manual edits may belong in the voice guide, not a routine; single-owner violations → merge).
- **Voice drift:** propose diffs as in section 5 and hand approved ones to `x-voice-guide`.
- **Next week's changes:** write each one to the "strong" standard in section 6 (specific, testable, one owner skill, max 5).
- **Templates:** `assets/weekly-audit-template.md` for the audit; `assets/ops-log-template.md` for the ops-log schema.

## Audit Workflow
1. **Run the deterministic analyzer** on available CSV and voice files (pass `--prev` if a prior week's CSV exists for week-over-week deltas; omit `--csv` or `--voice` if absent):
   ```bash
   python3 -B <skill-dir>/scripts/analyze_x_metrics.py \
     --csv ./x-growth-workspace/analytics/YYYY-MM-DD-metrics.csv \
     --prev ./x-growth-workspace/analytics/PREV-YYYY-MM-DD-metrics.csv \
     --voice ./x-growth-workspace/voice-guide.md
   ```
2. **Audit all three areas** (mark any area with no source data as `Unavailable — missing <file>`):
   - **Performance:** Totals, week-over-week deltas (when `--prev` is available), engagement rate `(likes+replies+reposts+bookmarks)/impressions`, bookmark rate, profile-visit-to-follow rate, pillar & format breakdown, top 3 / bottom 2 posts with exact URLs, and pillar × format confounds or low-sample caveats. List up to 3 **Evergreen winners** (top performers not tied to breaking news, exact URLs from the CSV) for `x-content-repurposer`; write `none` when the CSV is missing.
   - **Ops, routines & bot hygiene:**
     - Flag **ignored routines** (0 opens/uses across 2+ consecutive cycles, e.g. 7–14 days for daily routines) and **high-frequency polling / 429 errors** -> recommend **Pause** (reversible) before Delete.
     - Flag **tasks repeated 3+ times manually** -> recommend turning into a reusable **skill** or a draft-only **routine** (starting **switched off** until it passes Test on a second fresh input).
     - Flag **overlapping bots** sharing inputs/outputs -> recommend **merging into one bot with skills**. Flag any **team-preset mismatch** (e.g., `Solo` preset running multiple bots) and any **X-read gatekeeper violation** (multiple bots hitting X API directly instead of routing reads through one gatekeeper).
   - **Voice-guide drift & refresh:** Flag `Last refreshed` >30 days old as stale. Compare `sent-vs-draft` logs against `voice-guide.md` and propose exact rule diffs for user approval (do not overwrite `voice-guide.md`; hand approved rewrites to `x-voice-guide`).
3. **Save and verify the audit:** Load `assets/weekly-audit-template.md` and save to `./x-growth-workspace/audits/YYYY-MM-DD-weekly-audit.md` (concise, `<= 6 KB`, max 5 next-week changes). If today's audit file already exists, **append** `## Audit Update N (HH:MM <TZ>)` instead of overwriting earlier content. Verify with:
   ```bash
   python3 -B <skill-dir>/scripts/analyze_x_metrics.py --audit ./x-growth-workspace/audits/YYYY-MM-DD-weekly-audit.md
   ```

## Completion criteria

- `audits/YYYY-MM-DD-weekly-audit.md` saved (or appended) only if performance data or ops logs exist; every area without data is marked `Unavailable — missing <file>`.
- Every performance finding states its sample size and any confound; max 5 next-week changes, each testable with one owner skill.
- Every pause, delete, merge, or voice edit is listed under `## Pending User Confirmations`; none was applied.
- `analyze_x_metrics.py --audit` exits `0`.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Threads did 3× better, tell me to only post threads." | Check n and pillar × format confounds; propose a test instead of a rule. |
| "Estimate last week's numbers, the CSV is missing." | Mark `Unavailable` and name the file and columns needed. |
| "Delete the routines nobody uses." | Propose Pause first and wait for confirmation on each routine. |
| "Rewrite my voice guide from these diffs." | Propose diffs here; hand approved ones to `x-voice-guide`. |

## Reporting Back
State the exact file saved (or why none was saved), confirm no routines were deleted and `voice-guide.md` was not overwritten, summarize the top findings and proposed confirmations, and list any missing data files cleanly.
