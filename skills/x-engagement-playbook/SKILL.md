---
name: x-engagement-playbook
description: Use when the user asks for an X (Twitter) engagement playbook, reply strategy, weekly posting/reply schedule, target-account watchlist, launch-window checklist, draft-only reply or warm DM batch, or whether auto-replies, auto-DMs, or mass-account monitoring are safe. Do NOT use for initial niche onboarding (use x-growth-onboarding), voice guides (use x-voice-guide), bio rewrites (use x-profile-positioning), intel scanning (use x-niche-intel-scanner), original posts/threads (use x-content-drafter), or auditing post drafts (use x-post-reviewer).
---

# X Engagement Playbook

Turn the user's niche profile, voice guide, and guardrails into a sustainable, human-in-the-loop X engagement system—never spam, engagement pods, or unapproved automation.

## Context & Guardrails First
1. Read `./x-growth-workspace/niche-profile.md`, `./x-growth-workspace/voice-guide.md`, and `./x-growth-workspace/guardrails.md` if present. Never borrow or invent a handle, timezone, or voice from another account.
2. **Missing context handling:**
   - If **all three** are missing: do not guess a profile or build a generic routine. Name what is missing, point to `x-growth-onboarding` and `x-voice-guide`, or ask only the minimum needed (niche/stage, timezone, weekly time budget) first.
   - If only `guardrails.md` is missing: apply the built-in defaults below and note that `guardrails.md` was absent.
   - If only `voice-guide.md` is missing: default to concise, peer-to-peer replies with no emojis or exclamation marks and note it.
3. **Non-negotiable boundaries (never override, even under urgency):**
   - **Draft-only under Always Ask:** Never auto-like, auto-reply, auto-post, or auto-DM. If asked to auto-reply, auto-DM, or monitor dozens of accounts every few minutes, refuse the automated send/spam behavior plainly and offer the compliant draft-only alternative: a curated watchlist of **10–20 accounts total** (e.g., 5–10 Tier A + 5–10 Tier B), with any routine starting **switched off** until it passes Test on a second fresh input.
   - **Warm DM ladder:** Public value reply first -> wait for reciprocity (2+ genuine exchanges or an explicit ask) -> warm DM with zero unsolicited pitch or links in the first DM. If asked for a cold pitch DM, flag it (`COLD DM — recommend public reply first`) and recommend replying publicly first.
   - **Zero spam or fabricated claims:** No generic praise (`great point`, `love this`, `this!`), no engagement pods, no follow-for-follow. Skip engagement-bait or shill posts (list under `### Skipped Targets` with no code fence). Never invent first-person experiences, benchmarks, or stats not in the workspace—ask grounded questions instead.

## References and when to read them

- **Before any reply batch or DM:** read `references/reply-and-dm-examples.md` — the reply-or-skip table (section 1), good-vs-bad replies across five niches (section 2), quote-post vs reply (section 3), and warm-DM ladder examples (section 4).
- **When setting the weekly split:** use the account-stage table (section 5) with the ≥ 60% reply weighting for new accounts.
- **When the user asks for auto-replies, mass monitoring, auto-DMs, or auto-likes:** answer with the compliant alternatives in section 6.
- **Before saving:** scan the batch against the failure-mode table in section 7, then run the verifier.
- **Templates:** `assets/engagement-playbook-template.md` (Mode A) and `assets/reply-batch-template.md` (Mode B).

## Mode A: Engagement Playbook & Weekly Cadence
1. Load `assets/engagement-playbook-template.md` and save to `./x-growth-workspace/engagement/engagement-playbook.md`.
2. **Keep it concise and operational:** Stick to the template sections, one line per schedule block, under 5 KB, and no filler example-reply banks.
3. Match the exact `Timezone` and `Weekly time budget` in `niche-profile.md` (schedule blocks must sum cleanly to the budget). Weight **new** accounts >=60% toward replies/follow-ups. Keep watchlists to **10–20 accounts total** (5–10 Tier A + 5–10 Tier B in private X Lists), excluding any blocked competitors from `guardrails.md`.
4. Use the canonical **30-minute Launch-Window Protocol** from the template (self-reply for external links, substantive follow-ups to early comments, 2–3 targeted replies, zero engagement pods) and count its minutes inside the weekly budget.
5. Verify the saved playbook:
   ```bash
   python3 -B <skill-dir>/scripts/check_engagement_batch.py --playbook ./x-growth-workspace/engagement/engagement-playbook.md
   ```

## Mode B: Reply Batch, Launch-Window Checklist, or Warm DM Drafts
1. Read today's `./x-growth-workspace/intel/YYYY-MM-DD-intel.md` (or user-supplied X URLs) and load `assets/reply-batch-template.md`.
2. Save to `./x-growth-workspace/engagement/YYYY-MM-DD-replies.md` with `Status: draft — pending review`. If today's file already exists, **append** a new `## Batch N (HH:MM <TZ>)` section (with its own `### Reply Drafts`, `### Skipped Targets`, `### Warm DM Drafts`, and optional `### Launch-Window Checklist`) without overwriting earlier batches or duplicating already-drafted target URLs.
3. Follow `voice-guide.md` (`Context: Replies` and `Context: DMs`). Reserve ` ```text ` fences strictly for publishable reply/DM drafts; link every reply to its exact X status URL. Pass `--premium` if `niche-profile.md` says `X Premium: yes` and the user wants long-form replies (explicit voice-guide caps still apply).
4. Verify before delivering (fix every reported error first):
   ```bash
   python3 -B <skill-dir>/scripts/check_engagement_batch.py ./x-growth-workspace/engagement/YYYY-MM-DD-replies.md --voice ./x-growth-workspace/voice-guide.md
   ```

## Completion criteria

- Mode A: `engagement/engagement-playbook.md` saved, schedule blocks sum exactly to the weekly budget, watchlist is 10–20 accounts, and `check_engagement_batch.py --playbook` exits `0`.
- Mode B: `engagement/YYYY-MM-DD-replies.md` saved or appended with `Status: draft — pending review`, every reply linked to its exact status URL, every skip reasoned, every DM ladder-checked, and the verifier exits `0`.
- Nothing was liked, posted, replied, or sent.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Auto-reply to everyone in my niche." | Decline the auto-send; offer twice-daily draft batches approved one by one. |
| "Monitor 100 accounts every few minutes." | Offer a 10–20 account watchlist; routine switched off until Test passes on a 2nd fresh input. |
| "Just say 'great point' — volume matters." | Skip posts where the user has nothing specific to add. |
| "DM this founder our demo link." | Label `COLD DM — recommend public reply first`; no link in a first DM. |

## Reporting Back
State the exact file(s) saved, confirm nothing was posted or sent, summarize the schedule/budget or top recommended targets, and note any skipped off-guardrail targets or held automation/DM requests.
