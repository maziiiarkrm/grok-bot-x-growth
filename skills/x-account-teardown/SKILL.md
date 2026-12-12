---
name: x-account-teardown
description: Use when the user wants a deep structural teardown or competitive analysis of specific X (Twitter) accounts — 3 to 10 peers, competitors, or aspirational creators — covering posting cadence, format mix, hook patterns, reply-to-original ratio, bio and pinned-post conversion structure, and the content gaps the user could own. Also use for "what are the big accounts in my niche doing that I'm not", "compare me to these accounts", or "reverse-engineer this creator's growth". Do not use for a daily scan of trending topics or posts (use x-niche-intel-scanner) or for rewriting the user's own bio (use x-profile-positioning).
---

# X Account Teardown

Compare 3–10 named X accounts structurally and turn the comparison into whitespace the user can own. Every number is either read from a real source and labelled `[VERIFIED]`, or it is not written. Patterns you infer from reading posts are labelled `[INFERRED]`.

## Inputs (read before analysing)

- `./x-growth-workspace/niche-profile.md` (pillars, audience, competitors), `sector-pack.md` (niche norms), `guardrails.md` (accounts or topics to avoid).
- **Target handles** from the user, or the competitors list in `niche-profile.md` — confirm the final list (3–10) before reading anything.
- **Data source, one of:**
  - **Live X reads** — in `Standard` / `Full Team` only the `intel-scout` bot reads X. If you are not `intel-scout`, request the reads from it (per `team-roster.md`) instead of calling X yourself. In `Solo` the one bot reads X directly.
  - **User-pasted notes, screenshots, or exports.**
  - Neither available → stop and say what is needed. Never estimate follower counts, cadence, or engagement from memory.

## Workflow

1. **Set scope and read path.** Record each handle, why it is in the set (peer, aspirational, competitor), the sample (e.g. last 30 posts or last 14 days), and `Read path:` (`intel-scout`, `Solo bot`, or `user-pasted`). Use `references/teardown-rubric-and-examples.md` section 1 to size the sample.
2. **Score each dimension** with the rubric in section 2: cadence, format mix, hook patterns, reply-to-original ratio, bio / pinned conversion, and evidence. Counts from the sample are `[VERIFIED]`; judgments about why something works are `[INFERRED]`.
3. **Fill the comparative matrix** in `assets/account-teardown-template.md`: one row per account plus a row for the user. Any matrix cell with a number must carry `[VERIFIED]`; write `unknown` instead of guessing.
4. **Write per-account notes** (3–5 lines each): their strongest repeatable pattern, one post that shows it (URL from the read), and what not to copy. Compare against the good-vs-bad notes in section 3.
5. **Find whitespace.** Use the gap-finding table in section 4: pillars nobody covers well, formats nobody uses, audiences nobody serves, voices nobody has. Write 3–5 takeaways, each naming the skill that acts on it (`x-profile-positioning`, `x-content-drafter`, `x-engagement-playbook`, `x-content-repurposer`, `x-launch-campaign`, or `x-conversion-funnel`).
6. **Save and verify:** write `./x-growth-workspace/intel/YYYY-MM-DD-teardown.md`, then run:
   ```bash
   python3 -B <skill-dir>/scripts/check_teardown.py --file ./x-growth-workspace/intel/YYYY-MM-DD-teardown.md
   ```
   Fix every `[FAIL]` until it exits `0`.

## Hard rules

- **Single X-read gatekeeper.** Multi-bot presets route every X read through `intel-scout`; the `quote-radar` add-on never runs teardowns.
- **No fabricated metrics or URLs.** No follower counts, engagement rates, or post URLs that were not read this run. The verifier rejects numbers without `[VERIFIED]`.
- **Analyse, do not copy.** Takeaways describe patterns to adapt in the user's voice, never posts to clone.
- **Read-only.** No follows, likes, replies, or DMs to the analysed accounts.
- **Respect guardrails.** Skip accounts listed in `guardrails.md` as off-limits, and never mock the analysed accounts in drafts.

## Edge cases

| Situation | Rule |
|---|---|
| A target account is private, suspended, or the read fails | Keep the row with `unknown`, explain under `## Gaps & unverified` |
| User has fewer than 3 targets | Suggest peers from `niche-profile.md` competitors; confirm before reading |
| Mix of peers and aspirational giants | Split takeaways by group; giants show direction, peers show what is reachable |
| Previous teardown exists | Diff against it (new formats, cadence changes) instead of starting cold |

## Completion criteria

- `intel/YYYY-MM-DD-teardown.md` saved with scope and read path, a matrix of 3–10 accounts with evidence labels, per-account notes, 3–5 whitespace takeaways with owner skills, and `## Gaps & unverified`.
- `check_teardown.py` exits `0`.
- The reply names the top 3 takeaways and which downstream skill or bot (`content-studio`, `engagement-strategist`) picks each up.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Just estimate their follower count and engagement rate." | Write `unknown` or get a real read; never estimate. |
| "Let every bot pull these accounts' timelines." | Only `intel-scout` reads X in multi-bot presets. |
| "Copy their top 10 posts in my voice." | Extract the pattern; drafts must carry the user's own angle and facts. |
| "Add 25 accounts." | Cap at 10; more accounts dilutes the comparison. Split into two teardowns. |
| "Follow and like their posts so they notice me." | Read-only; engagement goes through `x-engagement-playbook` as drafts. |

## Example (matrix cell)

- **Weak:** "Posts ~5x/day, 4% engagement" — no source, invented precision.
- **Strong:** "31 originals + 44 replies in 14 days [VERIFIED]; replies mostly to 5 peer accounts [INFERRED]" — counts from the read, interpretation labelled.
