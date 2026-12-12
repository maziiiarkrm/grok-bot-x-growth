# Weekly X Growth Audit — 2026-12-07

> ILLUSTRATIVE EXAMPLE DATA for the X: @Maziiiarkrm showcase. The handle is real; every number below is illustrative example data from `analytics/2026-12-07-metrics.csv` (via `analyze_x_metrics.py`), generated to demonstrate the plugin's file formats and verifier scripts, NOT live historical metrics from @Maziiiarkrm.

- **Handle:** @Maziiiarkrm
- **Period:** 2026-11-30 to 2026-12-06
- **Timezone:** Europe/Berlin
- **Status:** draft — pending user approval (no routines deleted, no voice guide overwritten)

## 1. Performance Summary
- **Totals & WoW:** 10 posts, 41,230 impressions, 894 likes, 151 replies, 243 reposts, 960 bookmarks. Engagement rate 5.45%, bookmark rate 2.33%, 1,415 profile visits, 136 new follows, visit->follow 9.61%. WoW: Unavailable — first tracked week (no prior CSV).
- **By pillar:**
  - Crypto Intelligence & Markets: 2 posts, avg 7,125 impressions, 6.42% eng, 62 follows (low sample)
  - AI-Assisted Software Engineering & Builds: 2 posts, avg 6,360, 6.81% eng, 50 follows (low sample)
  - Crypto Culture & Ecosystems: 3 posts, avg 2,583, 3.86% eng, 15 follows
  - AI Tools & Agents: 3 posts, avg 2,170, 2.58% eng, 9 follows
- **By format:**
  - thread: 2 posts, avg 8,550, 6.57% eng, 78 follows (low sample)
  - standalone: 5 posts, avg 3,654, 5.17% eng, 49 follows
  - quote-post: 2 posts, avg 2,440, 3.11% eng, 8 follows (low sample)
  - reply: 1 post, avg 980, 2.86% eng, 1 follow (low sample)
- **Top 3 & Bottom 2:**
  - Top: ...0102 (Crypto Intelligence & Markets thread, 9,860 impressions), ...0107 (AI-Assisted Software Engineering & Builds thread, 7,240), ...0104 (AI-Assisted Software Engineering & Builds standalone, 5,480).
  - Bottom: ...0105 (AI Tools & Agents quote-post, 1,760) and ...0108 (Crypto Culture & Ecosystems reply, 980).
  - Confound: the top two are both threads in the two analysis/engineering pillars, so format and pillar cannot be separated yet. All URLs use the `https://x.com/example/status/10000000000000001xx` form.
- **Evergreen winners (for x-content-repurposer):**
  - https://x.com/example/status/1000000000000000102 (thread, 306 bookmarks, 47 follows; not news-tied)
  - https://x.com/example/status/1000000000000000104 (standalone, 3.41% bookmark rate; not news-tied)
- **Draft-to-post link:** rows ...0106, ...0107, and ...0103 are Drafts 1, 2, and 3 from `drafts/2026-12-01-drafts.md`.

## 2. Ops, Routines & Bot Hygiene
- **Ignored / wasteful routines (Pause candidates):** `weekly-teardown` ran twice and was never opened (0 uses, 0 errors). Pause candidate. Everything else was used at least 4 times.
- **Manual tasks repeated 3+ times (Skill / Routine candidates):** The user pasted a hook-pattern list into chat 3 times. Candidate: a draft-only routine, starting switched off, that reads `intel/hook-library.md` instead.
- **Bot overlap & X-read gatekeeper:** No overlap. `intel-scout` made all X reads (about 30 per day, within budget). Standard preset still fits; no add-ons needed.

## 3. Voice-Guide Drift & Refresh
- **Guide freshness:** Last refreshed 2026-12-01 (6 days old, fresh; 30-day threshold).
- **Observed drift (sent vs draft):** Unavailable — no `sent-vs-draft` file yet. One reviewer rewrite on 2026-12-01 removed an over-general opening claim and kept the measured sample.
- **Proposed `voice-guide.md` updates (awaiting approval):** Add to Signature patterns: "Claims about 'most' people or 'everyone' name the sample or data source, or are rewritten to 'in the sample window I logged'."

## 4. Next Week's Concrete Changes (Max 5)
1. Post 2 more crypto-intelligence or engineering posts as standalone posts (not threads) to separate format from pillar.
2. Repurpose the two Evergreen winners into new angles with `x-content-repurposer`; do not repost them verbatim.
3. Test one AI Tools & Agents post as a 4-post hands-on thread instead of a single post or quote-post.
4. Pause `weekly-teardown` until intel-scout has 2 more fresh account batches to analyze.

## Pending User Confirmations
- [ ] Pause the `weekly-teardown` routine
- [ ] Add the "name the sample" rule to `voice-guide.md`
- [ ] Create the `hook-library` draft-only routine (starts switched off)
