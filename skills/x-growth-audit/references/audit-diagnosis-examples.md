# Audit Diagnosis Examples and Metric Traps

Read this when interpreting the analyzer output, writing findings and "next week's changes", diagnosing ops/bot hygiene, or proposing voice-guide diffs.

## Contents
1. Metric traps
2. Diagnosis patterns: symptom → likely cause → test
3. Worked example — performance section
4. Worked example — ops and bot hygiene
5. Worked example — voice drift
6. Writing "next week's changes"
7. Failure modes and recovery
8. When data is partial

## 1. Metric traps

| Trap | Example | Correct reading |
|---|---|---|
| Impressions as success | One post hit 80k impressions, 0 follows | Reach without fit; check visit→follow rate |
| Low sample | "Threads win: 2 threads averaged 9k" | n = 2; label as a hypothesis, not a finding |
| Pillar × format confound | Pillar A wins, but all its posts were threads | Can't separate pillar from format; test pillar A as a single post |
| Outlier average | One viral post lifts the weekly average 3× | Report the median alongside the mean, or exclude it with a note |
| Likes over bookmarks | Many likes, few bookmarks on "tips" posts | Bookmarks signal save-worthy value; weight them for education pillars |
| WoW swing from posting volume | Impressions −40% with half as many posts | Compare per-post averages, not totals |
| Engagement rate on tiny impressions | 25% ER on 120 impressions | Small denominators exaggerate; note it |
| Attribution of follows | Follows spiked on a day with a reply that went viral | Follows may come from replies not in the CSV; say so |

## 2. Diagnosis patterns

| Symptom | Likely cause | Test next week |
|---|---|---|
| High impressions, low profile visits | Hook travels, author isn't interesting enough | Add a specific proof line that names the user's work |
| High profile visits, low follows | Profile doesn't convert | Hand off to `x-profile-positioning`; re-check bio and pin |
| Replies low across all posts | Posts are closed statements | One post per week ends on a specific question (if the voice allows) |
| One pillar always bottom | Pillar is off-audience or under-proved | Run 2 posts with stronger proof or retire the pillar |
| Strong bookmarks, weak reposts | Useful but not identity-signaling | Test a framework card or contrarian framing |
| Everything down, posting volume steady | Possible topic fatigue or timing | Rotate hook structures; shift one window by 2 hours |

## 3. Worked example — performance section

Analyzer output (fictional SaaS founder, 7 posts):

```text
Totals: impressions 41,200 | ER 3.1% | bookmarks 212 | profile visits 640 | new follows 58 (9.1% visit→follow)
By format: thread n=2 avg 11,900 | single n=4 avg 3,900 | quote n=1 avg 1,800
By pillar: pricing n=3 avg 10,100 | product n=3 avg 2,700 | hiring n=1 avg 1,400
Top: https://x.com/.../status/111 (thread, pricing, 14,800)
```

Bad finding: "Threads perform 3× better. Post only threads."
Good finding: "Both threads were pricing posts, so format and pillar are confounded (n=2). Test: one pricing single post and one product thread next week. Visit→follow 9.1% is healthy; profile is not the bottleneck."

## 4. Worked example — ops and bot hygiene

From `ops-log.md`:

```text
- daily-intel (intel-scout): 7 runs, opened 0 times, 2 × HTTP 429
- weekly-calendar (content-studio): 1 run, used 1
- Manual: "rewrite drafts shorter" done 4 times
- Bots: content-studio and engagement-bot both read intel/ and both write engagement/
```

Findings:
- `daily-intel`: ignored 7/7 and rate-limited → propose **Pause** (reversible); check query breadth before re-enabling.
- "rewrite drafts shorter" ×4 → propose a voice rule via `x-voice-guide` (max length) rather than a new routine.
- Two bots writing `engagement/` → single-owner violation; propose merging into one bot with the `x-engagement-playbook` skill.

Nothing is deleted or merged until the user confirms each line under `## Pending User Confirmations`.

## 5. Worked example — voice drift

Inputs: `voice-guide.md` last refreshed 41 days ago; 3 `sent-vs-draft` files show the user removed "Here's the thing:" openers 5 times and shortened threads from 7 to 4 posts twice.

Proposed diffs (awaiting approval; hand to `x-voice-guide` to apply):
- Words, clichés, and habits to avoid: + "Here's the thing:"
- Structure & openings: threads default to 4–5 posts.
- Flag: guide is stale (> 30 days).

## 6. Writing "next week's changes"

Each change: specific, testable, owned by one skill, max 5.

| Weak | Strong |
|---|---|
| "Post more engaging content" | "Post 1 pricing single post Tue and compare to last week's pricing thread (owner: x-content-drafter)" |
| "Improve profile" | "Rewrite bio around the pricing pillar; visits→follows target ≥ 9% held (owner: x-profile-positioning)" |
| "Use AI less" | "Add 'Here's the thing:' to the avoid list after approval (owner: x-voice-guide)" |

## 7. Failure modes and recovery

| If you see | Do this | Instead of |
|---|---|---|
| A column is missing from the CSV | Mark that metric `Unavailable` and name the column | Estimating it |
| No prior CSV | Skip WoW; say "first week, baseline only" | Inventing a comparison |
| User says "delete the dead routines" | List them under Pending User Confirmations, recommend Pause first | Deleting |
| Audit grows past 6 KB | Cut to the top findings and max 5 changes | Dumping every metric |


## 8. When data is partial

| Available | Audit scope |
|---|---|
| CSV only | Performance section; ops and voice sections `Unavailable` with exact missing files |
| `ops-log.md` only | Ops section; performance `Unavailable — add ./x-growth-workspace/analytics/YYYY-MM-DD-metrics.csv` |
| Voice guide + sent-vs-draft only | Voice drift section only, plus freshness check |
| Nothing | No audit file; reply with the list of files to add |
