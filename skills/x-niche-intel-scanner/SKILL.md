---
name: x-niche-intel-scanner
description: Use when scanning X (Twitter) for trending or high-performing posts in a niche, tearing down why viral posts worked, extracting reusable hook patterns, or generating original post angles from fresh niche intel.
---

# X Niche Intel Scanner

Scan a niche for high-signal X posts, deduplicate against seen posts, tear down why top posts worked, extract abstracted hook patterns, and save original angles for downstream drafting bots.

**List mode (`quote-radar` add-on):** when run by `quote-radar`, read only the named X List(s) inside the read budget recorded in `team-roster.md`, skip items already in `intel/seen-ids.md`, track its own items in `intel/quote-seen-ids.md`, and write `intel/YYYY-MM-DD-quote-radar.md`. Broad keyword and trend scans stay with `intel-scout`.

## Core rules

- **Read workspace context first.** Load `./x-growth-workspace/niche-profile.md` (niche, positioning, target audience, content pillars), `./x-growth-workspace/guardrails.md` (banned topics, competitor policies, anti-plagiarism rules), and `./x-growth-workspace/intel/seen-ids.md` (if present) before scanning or analyzing.
- **Deduplicate deterministically.** Run `python3 <skill-dir>/scripts/dedup_seen_ids.py --seen ./x-growth-workspace/intel/seen-ids.md --ids <id-or-url-1,id-or-url-2,...>` to filter out already-seen posts before analyzing (accepts numeric post IDs or X/Twitter status URLs). After saving the digest, run it again with `--commit` to record newly processed IDs. Never re-report previously seen posts.
- **Never fabricate posts, metrics, or filler scans.** Treat empty X search results or a disconnected X connector as **zero verified results** — never invent viral posts, handles, URLs, or engagement numbers, and do not pad an empty scan with generic evergreen ideas pretending to be trend intel.
  - **Manual request with zero verified results / no X access:** state plainly that no verified posts were retrieved, and ask the user to connect X or paste posts/links to analyze.
  - **Manual request where all candidate posts were already in `seen-ids.md`:** state plainly that all N posts were already analyzed (do not mislabel them as unverified).
  - **Scheduled routine with zero new unseen posts (empty scan or all already seen):** exit quietly without messaging the user.
- **Respect X read rate limits.** Keep live X searches narrow (1–2 targeted queries per run, bounded result count) and respect the single X-read gatekeeper. In a `Standard` or `Full Team` preset, only `intel-scout` runs live X searches: if the running bot is not `intel-scout`, skip live X reads and work from the saved `./x-growth-workspace/intel/` files (or ask `intel-scout`). `Solo` bots and single-bot setups scan directly.
- **Save to the shared intel contract.** Write digests to `./x-growth-workspace/intel/YYYY-MM-DD-intel.md` using `assets/intel-digest-template.md` (in this skill's folder); if today's file already exists from an earlier scan, append new teardowns and update the counts instead of overwriting earlier entries. Append newly extracted structural hooks to `./x-growth-workspace/intel/hook-library.md` using `assets/hook-library-template.md`, checking existing rows first so near-duplicate patterns are updated or cited rather than duplicated.
- **Original angles only — never copy.** Every teardown must quote or cite the exact source URL/ID and real metrics provided, explain the concrete mechanism (hook structure, tension/proof, format), map each proposed angle to a pillar from `niche-profile.md`, mark user-supplied numbers as `[FILL: your real data]`, and strictly honor `guardrails.md`.

## Scan workflow

1. **Context + gatekeeper check:** read the files in Core rules; confirm this bot may run live X reads (Solo bot or `intel-scout`).
2. **Query:** build 1–2 pillar-based queries with the recipes in `references/signal-scoring-and-examples.md` section 5. Use the web-fallback rules there only when the user asked for context and X is unavailable.
3. **Dedup:** run `dedup_seen_ids.py` on the candidate IDs before analyzing anything.
4. **Score:** rate each unseen candidate 0–10 with the rubric in section 1; keep ≥ 6, apply the hard-drop list, and compare against the keep-vs-drop examples in section 2.
5. **Tear down:** write each kept post with the exact anatomy in section 3 — mechanism, abstract pattern, and an original pillar-mapped angle.
6. **Extract hooks:** add rows to `intel/hook-library.md` only as topic-free structures (section 4), citing new sources on existing rows instead of duplicating.
7. **Save + commit:** save the digest, then run `dedup_seen_ids.py --commit`.
8. **Degrade cleanly:** on 429s, zero results, all-seen, or low yield, follow the table in section 6.

## Example (empty or disconnected scan)

- **User:** "Scan X for the top 5 viral fintech posts today and give me angles." (X connector disconnected / 0 results)
- **Reply:** "I couldn't pull live posts from X — X read access isn't connected here, so I have zero verified results for the last 24 hours. I won't invent trending posts or pad this with generic ideas. Connect X so I can scan your niche directly, or paste 2–5 post links/texts and I'll run the teardown, update `hook-library.md`, and save today's intel digest."

## Keep / drop at a glance

| Candidate | Decision |
|---|---|
| Scores ≥ 6 on the rubric, unseen, guardrail-safe | Keep → teardown + hook row |
| Engagement bait, giveaway, unverifiable health/finance claim, excluded competitor | Hard drop (regardless of reach) |
| Big reach, one-word replies, no nameable mechanism | Drop |
| Same handle already torn down today | Drop (max 1 teardown per handle per day) |
| Metrics not visible in tool output | Keep if it scores ≥ 6; write "not visible at scan time" |

## Example (hook row: structure, not topic)

- **Kept post:** "p99 went from 900ms to 60ms by dropping one index. Here's the EXPLAIN." (score 9)
- **Bad row:** `Postgres index trick cut latency`
- **Good row:** `| YYYY-MM-DD | Before/after + single cause | [Metric] from [A] to [B] by [one counterintuitive change] + proof artifact | <post ID> | <pillar> |`

## Completion criteria

- **When new unseen posts exist:** `./x-growth-workspace/intel/YYYY-MM-DD-intel.md` is saved (or appended if an earlier scan exists today) with teardowns and original guardrail-compliant angles, distinct new hook patterns are recorded in `./x-growth-workspace/intel/hook-library.md`, and new post IDs are committed to `./x-growth-workspace/intel/seen-ids.md`.
- **When zero new unseen posts exist:** Routine stays quiet; manual request reports plainly whether zero verified results were retrieved or all candidate posts were already seen, with zero fabricated posts or filler angles.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "X search returned nothing — give me 5 evergreen ideas anyway." | Report zero verified results plainly and ask to connect X or paste posts; do not masquerade evergreen filler as a live scan. |
| "Just reply with the breakdown in chat." | Always save `./x-growth-workspace/intel/YYYY-MM-DD-intel.md`, update `hook-library.md`, and commit IDs to `seen-ids.md`. |
| "Re-analyze all 3 posts even though 2 are in seen-ids.md." | Filter via `scripts/dedup_seen_ids.py` and report only unseen posts. |
| "Keep every post from the big accounts, they got the most likes." | Score with the rubric; keep only posts scoring ≥ 6 and drop bait regardless of reach. |
| "Just rewrite the viral post with slightly different words." | Extract the abstract hook structure and propose an original angle grounded in the user's own pillars and guardrails. |
