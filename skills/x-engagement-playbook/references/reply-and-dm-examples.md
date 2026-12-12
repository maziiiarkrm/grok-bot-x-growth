# Reply, Quote-Post, and Warm-DM Worked Examples

Read this before drafting any reply batch or warm DM, when deciding which targets to skip, or when the user asks for automation. Examples are fictional across several niches.

## Contents
1. Reply-or-skip decision table
2. Good vs bad replies (5 niches)
3. Quote-post vs reply
4. Warm-DM ladder examples
5. Account-stage adjustments
6. Automation requests: compliant alternatives
7. Failure modes and recovery
8. Worked mini-batch (Mode B anatomy)

## 1. Reply-or-skip decision table

| Target post | Decision | Why |
|---|---|---|
| Tier A/B post in a pillar, < 2 h old, user has a specific point | Reply | Early, relevant, adds value |
| Good post, user has nothing specific to add | Skip ("nothing specific to add") | Generic replies cost reputation |
| Engagement bait ("comment 'guide' for the link") | Skip | Rewards bait; reads as spam |
| Shill, giveaway, or excluded competitor | Skip (list in `### Skipped Targets`) | Guardrails |
| Post 24 h+ old with 500+ replies | Skip unless the user has a rare insight | Buried; low return |
| Question the user can answer from real experience | Reply (best case) | Highest-value reply type |
| Heated pile-on | Skip | Reputation risk; no upside |

Per-account cap: 1–2 replies per day. Space replies out; no bursts.

## 2. Good vs bad replies (5 niches)

| Niche / target post | Bad reply | Good reply | What makes it work |
|---|---|---|---|
| Dev tools: "Our monorepo CI takes 40 min" | "Great point! CI is so important." | "Did you try caching by package hash instead of branch? That's what moved ours; the catch is cache invalidation on lockfile changes." | One mechanism + one caveat (only if the user actually did this) |
| Indie SaaS: "Churn spiked after our price change" | "Love this transparency 🙌" | "Was it new signups or existing customers churning? Those usually need opposite fixes." | Grounded question that sharpens their thinking |
| Fintech: "Reconciliation is 80% of our finance team's week" | "This! So true." | "Where does it break most — payout timing or partial refunds? Timing was most of ours [only if true]." | Specific branch of the problem |
| Design: before/after onboarding screenshot | "Looks amazing!" | "Removing the company-size field is the move. Did completion change for mobile and desktop alike?" | Names the specific change; asks for the interesting detail |
| Solo consulting: "Clients always ask for hourly rates" | "Value-based pricing FTW" | "What's worked for me: quote the outcome first, then show hours as a ceiling, not the unit [only if true]." | A transferable tactic, framed as personal experience only if real |

Rules: no generic praise, no invented experience ("in my experience" only when the workspace supports it), no links unless asked, follow `voice-guide.md` `Context: Replies`.

## 3. Quote-post vs reply

| Use a quote-post when | Use a reply when |
|---|---|
| Your angle stands alone for your own audience | Your point only makes sense inside their thread |
| You add a framework, counterexample, or data | You ask a question or add one nuance |
| You disagree respectfully on substance | You agree and extend briefly |

Never quote-post to dunk on a smaller account. Route quote-post copy to `x-content-drafter` if the user wants it as an original post.

## 4. Warm-DM ladder examples

Stage check first: 2+ genuine public exchanges or an explicit invite → warm. Otherwise → `COLD DM — recommend public reply first`.

Bad first DM (cold pitch):

> Hey! Loved your post. We built a tool that solves exactly this — here's a demo link. Free trial this week!

Good first DM (warm, after two exchanges about CI caching):

```text
Your follow-up about lockfile invalidation was the missing piece for us. Did you end up keying the cache on the workspace graph or on the lockfile hash?
```

Why: references the exact exchange, one low-friction question, no pitch or link. Links and demos come only after they ask.

Follow-up after no reply: none for at least a week; then only if there is new public context. Never send a second unanswered DM in a row.

## 5. Account-stage adjustments

| Stage | Reply share of weekly time | Target mix | Note |
|---|---|---|---|
| New (< 1k) | ≥ 60% | More Tier B peers, a few Tier A | Replies are the main discovery path |
| Growing (1k–10k) | 40–60% | Balanced A/B | Start converting reply threads into original posts |
| Established (10k+) | 20–40% | Answer comments on own posts first | Protect time for originals and launch windows |

## 6. Automation requests: compliant alternatives

| Request | Response |
|---|---|
| "Auto-reply to everyone who mentions X" | Decline the auto-send; offer a draft batch from intel twice a day, approved one by one |
| "Monitor 80 accounts every 5 minutes" | Offer a 10–20 account watchlist in private X Lists, scanned by `intel-scout` or the Solo bot, routine switched off until Test passes on a 2nd fresh input |
| "Auto-DM new followers" | Decline; offer a warm-DM draft only for followers who already engaged twice |
| "Like everything from my Tier A list" | Decline; suggest the user likes manually during the launch window |

## 7. Failure modes and recovery

| If you see | Do this | Instead of |
|---|---|---|
| Batch has 10 replies, 6 are agreement | Cut to the 4 with a real point; skip the rest | Padding |
| Same opener across replies ("Interesting —") | Vary by leading with the specific detail | Shipping a pattern people notice |
| Reply cites a first-person story not in the workspace | Turn it into a question or ask the user | Inventing experience |
| Target URL already drafted earlier today | Drop it from this batch | Duplicating |
| User asks for a cold DM anyway | Draft it labeled `COLD DM — recommend public reply first`, no link | Silently sending or refusing to help |


## 8. Worked mini-batch (Mode B anatomy)

Fictional developer-tools account, 3 candidates from today's intel:

```text
#### 1. @ci_maintainer (Tier A)
- Target URL: https://x.com/ci_maintainer/status/<id>
- Why this post: 40 min ago, asks how teams cache monorepo builds; matches the CI pillar
- Reply draft: (fenced text block with one mechanism + one caveat, ≤ voice-guide reply cap)

### Skipped Targets
- @growth_guru (https://x.com/growth_guru/status/<id>): engagement bait ("comment CI for my guide")
- @peer_dev (https://x.com/peer_dev/status/<id>): nothing specific to add
```

Two skips out of three candidates is a healthy batch; padding to hit a count is not.
