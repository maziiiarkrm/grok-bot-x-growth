# Teardown Rubric and Worked Examples

Read this when sizing a sample, scoring accounts, writing notes, or turning the matrix into takeaways. All accounts and numbers are fictional.

## Contents
1. Sample sizing
2. Scoring rubric by dimension
3. Per-account notes: good vs bad
4. Finding whitespace
5. Evidence labelling rules
6. Worked mini-teardowns across niches
7. Failure modes
8. Requesting reads from intel-scout
9. From takeaway to next action

## 1. Sample sizing

| Account posts per day | Sample | Why |
|---|---|---|
| < 1 | Last 30 posts (may span 2+ months) | Enough items to see format mix |
| 1–5 | Last 14 days | Captures a normal fortnight |
| 5+ | Last 7 days | Prevents one account dominating read budget |

Read originals and replies separately; the reply ratio is often the most telling number. If a read fails for one account, keep it in the matrix with `unknown` and list it under `## Gaps & unverified`. Never refill from memory.

## 2. Scoring rubric by dimension

| Dimension | What to record | Verified part | Inferred part |
|---|---|---|---|
| Cadence | Originals and replies per sample window, time-of-day clusters | Counts, timestamps | "Posts at US morning to catch East Coast" |
| Format mix | Share of single posts, threads, quotes, media, long-form | Counts per format | Which format carries the account |
| Hook patterns | First-line structures used 3+ times | Example first lines (quoted) | Pattern names ("number + reversal") |
| Reply ratio | Replies : originals; who they reply to | Counts | Relationship strategy |
| Bio / pinned | Offer, proof, CTA, link destination type | The text as read | Conversion intent |
| Voice | Sentence length, emoji, humour, stance | Quoted examples | Persona label |

## 3. Per-account notes: good vs bad

**Devtools peer.**
- Bad: "Great account, posts a lot of useful content about databases. Very engaging." — no pattern, no evidence.
- Good: "Pattern: every Tuesday a 'one query, before/after' screenshot post [INFERRED]. 6 of 30 posts in sample [VERIFIED]. Example: <post URL from read> [VERIFIED]. Don't copy the snark; the user's voice is calmer."

**Fitness creator (aspirational).**
- Bad: "Has 400k followers so everything they do works." — follower count as proof; no read.
- Good: "Reply ratio 3.2 replies per original over 14 days [VERIFIED]; most replies answer form-check questions [INFERRED]. Their growth engine looks like replies, not posts."

**Fintech competitor.**
- Bad: "Their engagement rate is about 5%." — invented metric.
- Good: "Engagement rate unknown (no analytics access). Visible: pinned post is a calculator tool with a waitlist CTA [VERIFIED]."

## 4. Finding whitespace

| Signal in matrix | Whitespace | Owner skill |
|---|---|---|
| Every account posts takes, nobody shows work | Build-in-public with screenshots | `x-content-drafter` |
| All bios list credentials, none state an outcome | Outcome-led bio | `x-profile-positioning` |
| Peers ignore replies under big accounts | Thoughtful reply strategy | `x-engagement-playbook` |
| Nobody turns their long-form into threads | Repurposing engine | `x-content-repurposer` |
| Competitors launch with one post | Structured launch arc | `x-launch-campaign` |
| Pinned posts with no offer | Lead magnet / newsletter pin | `x-conversion-funnel` |

A takeaway is good when it is (a) a gap you saw in 2+ accounts, (b) something the user can credibly do, and (c) handed to one skill.
- Bad: "Post more threads." — not a gap; no owner.
- Good: "None of the 6 peers explain incidents publicly; the user writes postmortems at work → monthly 'incident teardown' thread (owner: x-content-drafter)."

## 5. Evidence labelling rules

- `[VERIFIED]`: you read it this run (count, quote, URL, bio text) or the user pasted it.
- `[INFERRED]`: your interpretation of verified data. Never attach a number to an inferred claim.
- `unknown`: no data. Better than a plausible guess.
- URLs: only post URLs returned by the read, each on a line with `[VERIFIED]`.

## 6. Worked mini-teardowns across niches

**AI tooling (4 accounts).** Matrix showed 3 of 4 posting model-release takes within hours [INFERRED from timestamps]; none posted reproducible evals. Whitespace: "weekend eval threads with notebooks" (owner: x-content-drafter); bio adds "I test AI tools so you don't have to" (owner: x-profile-positioning).

**Creator economy (5 accounts).** All 5 pinned posts sell a course [VERIFIED]; none offer a free starter resource. Whitespace: free template as lead magnet (owner: x-conversion-funnel).

**Crypto research (6 accounts).** Reply ratios ranged 0.2 to 2.8 [VERIFIED]; the two fastest-growing by the user's own observation reply most [INFERRED]. Whitespace: daily 20-minute reply window on on-chain data posts (owner: x-engagement-playbook).

## 7. Failure modes

| Failure | Symptom | Fix |
|---|---|---|
| Vanity benchmarking | Follower counts as the main metric | Compare structure, not size |
| Invented precision | "4.7% engagement" without analytics | Write `unknown` |
| Gatekeeper bypass | Engagement bot reads timelines | Route through `intel-scout` |
| Copycat takeaways | "Post their thread in your voice" | Name the pattern and adapt it |
| Too many accounts | 20-row matrix, no insight | Cap at 10, split by peer vs aspirational |
| Stale teardown | Reusing last month's reads | Re-read or mark the date plainly |

## 8. Requesting reads from intel-scout

In `Standard` and `Full Team`, the bot running this skill is `intel-scout` itself. If another bot (e.g. `content-studio`) wants a teardown, it sends a request instead of reading X:

- Good request: "Teardown request: @alpha, @beta, @gamma (peers), @delta (aspirational). Sample: last 14 days, originals + replies. Output: `intel/YYYY-MM-DD-teardown.md`. Purpose: find format gaps for next month's pillar plan."
- Bad request: "Look at the big accounts in my niche and tell me what works." — no handles, no sample, unbounded reads.

`intel-scout` confirms the list with the user, reads within its normal budget, and writes the file. The `quote-radar` add-on never runs teardowns; its read budget covers its Lists only.

## 9. From takeaway to next action

| Takeaway type | Downstream skill | What the handoff file gets |
|---|---|---|
| Bio / pinned gap | `x-profile-positioning` | A proposed change for user confirmation |
| Format gap | `x-content-drafter` | 2–3 draft ideas in the next batch |
| Long-form content no one atomizes | `x-content-repurposer` | A source the user already owns |
| Reply-strategy gap | `x-engagement-playbook` | Watchlist additions (Tier A/B) |
| Offer / CTA gap | `x-conversion-funnel` | Offer options to choose from |
| Weak launches in the niche | `x-launch-campaign` | A launch shape to try next time |

Re-run the teardown every 2–4 weeks at most; structural patterns move slowly, and weekly teardowns mostly burn read budget.
