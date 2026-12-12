# Review Worked Examples and Edge Cases

Read this before writing verdicts in `drafts/YYYY-MM-DD-review.md`: it shows a weak draft taken to an exact verdict and surgical fix, a strong draft that passes untouched, and the edge cases scripts can't catch.

## Contents
1. Verdict decision table
2. Worked example 1 — weak draft → fix
3. Worked example 2 — strong draft passes cleanly
4. Worked example 3 — blocked draft
5. Edge cases: Premium long-form, quote-posts, thread drop-off
6. Subtle AI-slop tells that pass regex checks
7. Surgical-fix rules
8. Failure modes and recovery

## 1. Verdict decision table

| Finding | Verdict | Action |
|---|---|---|
| Passes script, voice, guardrails, and fact-check | `ready — pending user approval` | Keep as-is; say why it passed in one line |
| Voice/banned phrase/length/link/fluff issues only | `ready — pending user approval` after rewrite | Rewrite in voice; show revised copy in a `text` block |
| Any `[FILL: ...]` left | `blocked — unfilled placeholder` | Name each missing value |
| External claim not confirmed by a primary source (or search offline) | `blocked — unverified claim` | Mark `UNVERIFIED`; name the source needed |
| Guardrail violation that changes meaning (banned topic) | `blocked` with reason, or rewrite removing the topic if the post survives | Explain which `guardrails.md` line |

## 2. Worked example 1 — weak draft → fix

Source draft (fictional developer-tools account, standard tier):

> Excited to announce our new caching layer!!! It's a total game-changer and makes everything 10x faster 🚀 Check it out: https://example.com/blog/cache

Review entry:

```text
## Draft 2 — Final Verdict: ready — pending user approval
- Issues found: 3 exclamation marks (voice: none); emoji (voice: none); banned phrases "excited to announce", "game-changer"; unsourced "10x faster"; external link in main post.
- Fact-check notes: "10x faster" is the user's own claim with no benchmark in the workspace → removed rather than asserted.
- Action taken: rewritten below; link moved to self-reply.
```

Revised copy:

```text
Shipped a read-through cache in front of the plugin registry. Cold starts no longer wait on the network.
```

Self-reply:

```text
How it works and the trade-offs: https://example.com/blog/cache
```

Why this is the right fix: the claim shrank to what's true without a number, the voice rules now pass, and the link moved without losing it. If the user has a real benchmark, offer: "Add your measured before/after and I'll put it back."

## 3. Worked example 2 — strong draft passes cleanly

> Our deploys failed 3 times this week [user-provided]. Same cause each time: a migration that locked the orders table. Fix: add the index concurrently, then backfill.

```text
## Draft 4 — Final Verdict: ready — pending user approval
- Issues found: none (audit_drafts.py pass; voice rules met; no external claims)
- Fact-check notes: internal claim supplied by the user; no external verification needed.
- Action taken: kept as-is.
```

Don't polish a passing draft for the sake of changing something; unnecessary edits erode the user's voice.

## 4. Worked example 3 — blocked draft

> The EU's new payments rule takes effect March 1 and will cut chargebacks by 40%.

```text
## Draft 5 — Final Verdict: blocked — unverified claim
- Issues found: date and percentage are external claims.
- Fact-check notes: UNVERIFIED — needs the official regulation text or regulator page for the effective date, and a primary source for the 40% figure. Live search returned 0 primary sources.
- Action taken: blocked pending user input. Optional safe rewrite asserts only user-provided facts.
```

Quote the original with `>`; never put the blocked text in a `text` fence.

## 5. Edge cases

| Case | What to check | Typical fix |
|---|---|---|
| X Premium long-form | First 280 chars stand alone; body sections each carry one idea; total within Premium limits | Rewrite the opening to problem + payoff; cut sections that repeat |
| Quote-post | Adds a mechanism, counterpoint, or data — not agreement; attributes the quoted account's numbers to them | Add one concrete angle or recommend skipping |
| Thread hook → Post 2 drop-off | Post 2 pays off Post 1 directly; no background or "let me explain" | Move the first concrete step into Post 2 |
| Thread with a link mid-thread | External link only in the last post or a self-reply | Move it |
| Reply draft | Shorter than posts; no pitch; no link unless asked | Trim and remove the pitch |
| Mentions a competitor | Check `guardrails.md` naming policy | Compare categories, not names |
| Screenshot or chart referenced | The numbers in the copy must match the visual brief | Align or flag |

## 6. Subtle AI-slop tells that pass regex checks

Scripts catch banned words; these need judgment:
- **Triplet cadence:** "faster, simpler, and more reliable" in every draft.
- **Symmetric contrast:** "It's not about X. It's about Y." used as a template.
- **Empty intensifiers:** "truly", "incredibly", "deeply" with no proof.
- **Abstract nouns doing the work:** "unlock efficiency", "drive alignment".
- **Generic closer:** "What do you think?" on every post when the voice guide doesn't use it.
- **Uniform sentence length:** every sentence 12–15 words; real voices vary.
- **Fake specificity:** "Many teams I've talked to..." with no count or source.

Fix by swapping in a concrete noun, number, or artifact from the user's material, or cutting the line.

## 7. Surgical-fix rules

- Change the minimum needed to pass; keep the user's distinctive words.
- Never add facts, numbers, anecdotes, or names that aren't in the user's material.
- Fix order: guardrails → facts → length → voice → hook/pacing.
- Re-run `audit_drafts.py` on the review file after every rewrite batch.

## 8. Failure modes and recovery

| If you see | Do this | Instead of |
|---|---|---|
| Rewrite sounds better but not like the user | Revert to the original and fix only the flagged issues | Shipping your own voice |
| Unsure whether a stat is external | Treat it as external and block | Assuming it's the user's |
| Script passes but the draft is generic | Flag slop tells from section 6 and rewrite | Marking it ready because the script passed |
| Blocked text ended up in a `text` fence | Convert to a `>` blockquote and re-run the script | Leaving it |
