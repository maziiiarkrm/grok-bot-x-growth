# Signal Scoring, Hook Extraction, and Query Recipes

Read this when choosing which candidate posts to keep, writing teardowns, adding rows to `intel/hook-library.md`, designing X search queries or a web fallback, or deciding what to do when a scan is empty or rate-limited.

## Contents
1. Signal score (0–10)
2. Keep vs drop — worked examples
3. Teardown anatomy
4. Hook extraction: structure, not topic
5. Query-design recipes
6. Rate-limit and empty-day degradation
7. Failure modes and recovery

## 1. Signal score (0–10)

Score every unseen candidate before writing a teardown. Keep ≥ 6; drop < 6 (list drops by ID only, one line each, if the user wants them).

| Factor | 0 | 1 | 2 |
|---|---|---|---|
| Audience fit | Off-niche crowd | Adjacent audience | The exact audience in `niche-profile.md` |
| Engagement quality | Likes only / bait replies | Some substantive replies | Bookmarks or reply threads with real discussion (when visible) |
| Mechanism clarity | Can't say why it worked | Partly explainable | Clear hook + proof + format you can name |
| Pillar transfer | No pillar match | Weak match | Direct original angle for a pillar |
| Recency / freshness | Old, already widely covered | Days old | Inside the scan window and still active |

Hard drops regardless of score: engagement bait ("comment X for the link"), giveaways, unverifiable claims presented as fact, posts breaking `guardrails.md` (banned topics, named competitors the user excludes), and accounts that buy engagement.

Normalize for size: a 2k-follower account with 40 thoughtful replies beats a 500k account with 300 one-word replies. Record exact metrics as observed; never estimate missing ones.

## 2. Keep vs drop — worked examples

| Candidate (fictional, summarized) | Score | Verdict | Why |
|---|---|---|---|
| Postgres engineer: "We cut p99 from 900ms to 60ms by dropping one index. Here's the EXPLAIN." + screenshot, 2.1k bookmarks | 9 | Keep | Specific number, proof artifact, high bookmark ratio, transfers to a performance pillar |
| Big account: "AI will change everything. Agree?" 4k likes, replies are one-word | 3 | Drop | No mechanism beyond reach; question bait |
| Fintech founder thread: "5 reconciliation bugs that cost us real money", each with a fix | 8 | Keep | Listicle with concrete failures; strong for a "failures and fixes" pillar |
| "RT + follow to win a license" | 0 | Drop (hard) | Giveaway bait |
| Design lead: before/after of one onboarding screen with conversion change "[from their dashboard]" | 7 | Keep | Visual proof; attribute the number strictly to them |
| News repost of a funding round with no commentary | 4 | Drop | Nothing to tear down; at most a one-line note in the digest |
| Biotech post claiming a cure from a preprint | 2 | Drop (hard) | Unverifiable health claim; breaks accuracy guardrails |

## 3. Teardown anatomy

Each kept post gets exactly these fields (matching `assets/intel-digest-template.md`):

```text
### 1. @handle — [Post ID](https://x.com/handle/status/ID)
- Observed metrics (exact only): 2,140 bookmarks, 310 replies, 18 hours old (as seen at scan time)
- Core hook / format: Before/after number + single cause + proof screenshot (single post)
- Why it worked (mechanism): The number creates a gap ("how?"), the single cause makes it feel learnable, the screenshot pre-empts "source?" replies.
- Extracted abstract hook pattern: "[Metric] went from [A] to [B] by [one surprising change]. Here's the [proof artifact]."
- Original angle for our account:
  - Pillar: Reconciliation failures and fixes
  - Angle: The one payout-timing setting that removed our month-end mismatches — show the before/after count [FILL: your real data]
```

Bad teardown (do not write): "Great post, very engaging, uses a strong hook. We should post something similar about databases." — no mechanism, no pattern, no original angle, no pillar.

## 4. Hook extraction: structure, not topic

A library row must be reusable for a different topic. Strip nouns; keep the move.

| Too topical (bad row) | Abstract structure (good row) |
|---|---|
| "Postgres index trick cut latency" | "[Metric] from [A] to [B] by [one counterintuitive change] + proof" |
| "5 mistakes I made raising a seed" | "[N] [costly mistakes] I made doing [hard thing], each with the fix" |
| "Everyone's wrong about microservices" | "Unpopular: [common practice] is [wrong] for [specific segment]. Reason: [mechanism]" |
| "Here's my Notion setup" | "My exact [system] for [recurring job], in [N] steps, with the template" |
| "I quit my job to build X" | "[Time] ago I [big decision]. What happened: [honest numbers or outcomes]" |

Before adding a row: search existing rows for the same move. If it exists, cite the new source ID on that row instead of duplicating. Name patterns with a short handle ("Before/after + single cause") so drafters can reference them.

## 5. Query-design recipes

Keep live X reads to 1–2 targeted queries per run. Build them from pillars, not from broad niche words.

| Goal | Query shape (X search operators) | Notes |
|---|---|---|
| Proof-heavy posts in a pillar | `("p99" OR "latency") (postgres OR mysql) min_faves:100 -filter:replies lang:en` | Swap terms per pillar; raise `min_faves` for noisy niches |
| Problems people ask about | `"how do you" (reconciliation OR payouts) -filter:links lang:en` | Good for reply and thread ideas |
| Peer accounts' recent posts | `from:handle1 OR from:handle2 since:YYYY-MM-DD` | Use the watchlist; respects rate limits better than broad search |
| Fresh tool or release chatter | `"<product> release" OR "<product> changelog" -is:retweet` | Verify the release on the official page before any angle depends on it |

Operator support varies by API tier and tool; if an operator is rejected, drop it and filter in code rather than widening the query.

Web fallback (when X read is unavailable and the user asks for context, not "viral posts"): official changelogs, engineering blogs, GitHub releases, newsletters named in `sector-pack.md`. Label the digest `Source: fetched batch` and never present web items as X posts or invent their engagement.

## 6. Rate-limit and empty-day degradation

| Condition | Manual run | Scheduled routine |
|---|---|---|
| HTTP 429 / rate limit | Stop, report the limit and reset time if known, save what was already verified | Stop quietly; record the failure in `ops-log.md` if the bot owns it, otherwise report the failed source on the next run |
| 0 results | Say "zero verified results"; offer to adjust the query or analyze pasted posts | Exit quietly |
| All candidates already in `seen-ids.md` | Say "all N posts were already analyzed" | Exit quietly |
| < 2 candidates score ≥ 6 | Save only those; state the low yield | Save only if ≥ 1 kept; otherwise exit quietly |
| Running bot is not `intel-scout` in Standard/Full Team | Work from saved `intel/` files or ask `intel-scout` | Never call X directly |

Never reuse yesterday's posts as today's intel and never top up a thin day with evergreen ideas labeled as trends.

## 7. Failure modes and recovery

| If you see | Do this | Instead of |
|---|---|---|
| Digest full of big-account generic takes | Raise the score threshold; add proof terms to the query | Keeping them for volume |
| Hook library rows mention specific products | Rewrite as abstract structures | Leaving topic-bound rows |
| An "original angle" paraphrases the source | Change the mechanism or the evidence to the user's own | Swapping synonyms |
| Metrics missing from the tool output | Write "not visible at scan time" | Estimating |
| Same handle dominates every digest | Cap at 1 teardown per handle per day | Letting one account set the agenda |
