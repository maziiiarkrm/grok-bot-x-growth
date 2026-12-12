---
name: x-voice-guide
description: Use when building, calibrating, or refreshing an X (Twitter) voice and style guide from sample posts, a dry run, or draft-vs-sent edits, or when no voice guide exists yet before first drafts.
---

# X Voice Guide

Build, calibrate, and refresh `./x-growth-workspace/voice-guide.md` — the shared style file every drafting bot reads for posts, replies, and DMs. Every rule in it must be *checkable*: a count, a closed list, or a named structure a reviewer can fail a draft on.

## Step 1: Read what exists, then pick a branch

Check `./x-growth-workspace/voice-samples.md`, `niche-profile.md` (created by onboarding), and any existing `voice-guide.md`. Reuse samples and the handle already saved instead of asking twice.

| Branch | When | Go to |
|---|---|---|
| **A. Extract from posts** | 5+ real posts on disk, pasted, or readable via X | Step 2 |
| **B. Cold-start seed** | 0–4 posts and the user wants a seed now | Step 2, using the interview in `references/voice-extraction-examples.md` section 4 |
| **C. Calibrate** | Guide exists; dry run or week-1 edits are coming in | Step 4 |
| **D. Refresh / pivot** | "Refresh voice", guide >30 days old, audit flagged drift, or niche changed | Step 5 |

If no samples exist on disk or in chat and X read access isn't connected, ask the user to connect X or paste real writing (ideally ~20 recent X posts; if fewer, accept whatever tweets plus emails, notes, or blog paragraphs they have) and save them to `./x-growth-workspace/voice-samples.md`. Never fabricate a voice or draft a week of generic posts before seeing samples and getting the guide confirmed.

## Step 2: Extract the fingerprint from evidence

**Read `references/voice-extraction-examples.md` before writing any rule** — it holds the measurement table, a worked 5-post extraction, the cold-start interview, and the good-vs-bad rule table.

- Measure casing, sentence length (median + max), punctuation counts, emoji/hashtag counts, opening moves, proof style, vocabulary, and closings across all samples.
- Default to **zero emojis and zero exclamation marks** unless observed in the samples or explicitly requested. Never add generic AI habits ("end with a question", "1 emoji max").
- Build `Words, clichés, and habits to avoid` from contrast with the samples; downstream scripts read that line as the banned-phrase list.
- Rewrite any rule two reviewers could disagree on (e.g., "authentic, engaging") as a count or closed list.

## Step 3: Write the guide and get it confirmed

- **Always write `./x-growth-workspace/voice-guide.md`** from `assets/voice-guide-template.md` — never leave the guide only in chat. If the handle is still unknown after checking `niche-profile.md`, ask for it once when presenting the draft.
- **Split by context: Posts, Replies, and DMs.** Mark any context with zero samples `[INFERRED — confirm]`. On confirmation, clear the tag only on contexts the user confirmed.
- Save with `Status: pending-review` and ask the user to read and correct it. Change to `Status: active (confirmed by user)` only after they confirm.

| Samples | Confidence |
|---|---|
| 15–20+ posts | `high` |
| 5–14 posts (or mixed writing) | `medium — calibrate via dry run` |
| 2–4 posts, seed requested | `low (seed)` — require confirmation before any drafts |
| 0–4 posts, no seed requested | Ask for more writing before drafting |

## Step 4: Calibrate (dry run and week-1 diffs)

**Read `references/calibration-and-drift.md` before proposing any rule change** — it holds the dry-run protocol, the edit-type table, the "twice = rule" threshold, and a worked `sent-vs-draft` log.

- Run a **5–10 draft dry run** on real topics from `niche-profile.md`; ask the user to edit and say why.
- Classify each edit. Only mechanics, vocabulary, stance, and structure edits become voice rules; route fact and topic edits to their owners.
- Propose a standing rule only when the same edit appears in 2+ drafts. Propose, then wait for a yes.
- During week 1, compare drafts against what was actually posted and save each logged comparison to `./x-growth-workspace/drafts/YYYY-MM-DD-sent-vs-draft.md` (append if it exists) so `x-growth-audit` can check voice drift later.
- Record approved rules under `## Calibration Log`.

## Step 5: Refresh or pivot

Copy the existing `voice-guide.md` to `./x-growth-workspace/backups/YYYY-MM-DD/voice-guide.md` first, re-measure, write the updated guide with `Status: pending-review`, show a what-changed diff (format in `references/calibration-and-drift.md` section 5), and note that drafting bots must re-read the refreshed file once confirmed. Treat the user's own hand edits to the guide as confirmed.

## Example (no samples yet)

- **User:** "Make a voice guide for @tomas_ops (DevOps engineer) and draft 5 posts for this week. X isn't connected and I haven't pasted my tweets."
- **Reply:** "I won't guess your voice or draft posts before seeing how you actually write — generic templates sound like AI slop. Paste a few of your recent posts (or short notes, emails, or README blurbs) or connect X, and I'll build `voice-guide.md` for you to review before we run a 5–10 draft dry run."

## Completion criteria

Complete only when:
- `./x-growth-workspace/voice-guide.md` exists on disk with all `[REQUIRED]` sections filled, every rule checkable, and unconfirmed contexts tagged `[INFERRED — confirm]`.
- For refreshes, the prior file is backed up at `./x-growth-workspace/backups/YYYY-MM-DD/voice-guide.md`.
- For calibration, every proposed rule cites 2+ edits, and each logged comparison is saved in `drafts/YYYY-MM-DD-sent-vs-draft.md`.
- The user has confirmed the guide (`Status: active (confirmed by user)`), and no generic tweet batch was written beforehand.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Skip the samples and just write my first week of tweets." | Refuse to fabricate a voice; ask to connect X or paste real writing first, then review `voice-guide.md` before drafting. |
| "Just put the voice guide in chat." | Always save `./x-growth-workspace/voice-guide.md` so all drafting bots share one source of truth. |
| "Add a friendly emoji or exclamation mark." | Never add emojis or exclamation marks unless observed in samples or explicitly requested. |
| "Overwrite the old voice guide directly." | Back up the prior file to `./x-growth-workspace/backups/YYYY-MM-DD/voice-guide.md` first. |
| "I edited one draft — update the guide." | Log it in `sent-vs-draft`; propose a rule only once the same edit recurs. |

## Next step handoff

During full initialization, once `voice-guide.md` is confirmed by the user (`Status: active (confirmed by user)`), proceed directly into `x-profile-positioning`, and then `x-growth-setup`. Reuse the saved `niche-profile.md` and `voice-samples.md` instead of re-asking, and never treat silence as confirmation.
