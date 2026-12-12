---
name: x-growth-onboarding
description: Use when a user wants to set up, start, or initialize an X (Twitter) growth system, onboard a new X account, build their niche profile and guardrails, or reset their X growth configuration — even if they ask to skip straight to daily posting or routines.
---

# X Growth Onboarding

Run a focused ~4–5 minute onboarding interview (one compact question per turn) that produces three durable files in `./x-growth-workspace/` (or a user-specified folder): `niche-profile.md`, `guardrails.md`, and `sector-pack.md`.

## First check: existing files or reset

Check `./x-growth-workspace/` (or the user's chosen folder) before asking anything:
- **Complete (`Status: complete (confirmed by user)` in `niche-profile.md`, plus `guardrails.md` and `sector-pack.md`):** Do not re-interview. Confirm the existing setup, restate draft-only posting and routines-off if automation was requested, and hand off to the requested workflow or routine setup.
- **Incomplete (files exist without `Status: complete (confirmed by user)`):** Resume from the first blank `[REQUIRED]` slot instead of starting over or skipping ahead.
- **Reset requested:** Ask the user to confirm before overwriting, copy existing files to `./x-growth-workspace/backups/YYYY-MM-DD/`, then start fresh.

## Core rules

- **One compact question per turn.** Never send a numbered list of questions or a starter growth plan before finishing onboarding. Pre-fill anything the user already shared and ask only the next missing topic.
- **Save on turn 1 and after every answer.** Create or update `niche-profile.md` immediately so progress is never lost if the chat pauses.
- **Draft-only posting under Always Ask.** Never agree to auto-post or auto-reply without approval, even under time pressure. State this in one sentence, offer fast draft batches, and keep any routine switched off until it passes on a second fresh input.
- **Never guess language, timezone, or voice.** Leave `Language` and `Timezone` blank/`unknown` until the user states them — even in fast-track mode. Do not add emojis or exclamation marks unless the user uses them.
- **Use X read access when connected; otherwise ask.** This onboarding read is a one-time profile read, allowed for whichever bot runs onboarding; recurring bulk X scans in a `Standard` or `Full Team` preset go through `intel-scout`. If X read access is available and the user gave a handle, read their profile and ~20 recent posts to pre-fill stage, bio, and voice samples (`voice-samples.md`). If not connected, ask them to connect X or paste samples (fewer than 20 or none is fine).

## Required files

Create these in `./x-growth-workspace/` using the templates in `assets/`:
1. `niche-profile.md` (from `assets/niche-profile-template.md`)
2. `guardrails.md` (from `assets/guardrails-template.md`)
3. `sector-pack.md` — match the user's niche against `../../references/sector-packs/` (`crypto`, `ai-tech`, `software-dev`, `finance-investing`, `saas-founders`, `creator-economy`, `fitness-health`, `marketing-growth`). For mixed niches, copy the primary pack and append the secondary pack's key rules. If none fits cleanly (or a pack file is missing), generate `sector-pack.md` from `assets/custom-sector-pack-template.md` (mark `[PROVISIONAL]` if a built-in pack was missing).

## Branch by account type

Before topic 2, place the account in one branch and adapt the questions. **Read `references/onboarding-examples.md`** (sections 1–2) when the account is brand-new, established, a company/brand, a founder account, privacy-conscious, pivoting, or mixed-niche.
- **Brand-new (0–200 followers):** voice comes from non-X writing; keep pillars to 3; cadence weights replies.
- **Established:** use the one-time read to pre-fill, then ask what is *not* working.
- **Company / brand:** add the approver and disclosure lines to `guardrails.md`.
- **Privacy-conscious:** skip the X read entirely and proceed with pasted samples or `none yet`.
- **Pivot:** back up first, keep handle/language/timezone, re-ask positioning, audience, and pillars.

When an answer is too vague to save (audience "everyone", goal "grow", 6+ pillars), use the one-question follow-ups in `references/onboarding-examples.md` section 6. Before writing `niche-profile.md` and `guardrails.md` lines, compare against the good-vs-bad examples in sections 3–4; map the sector pack with section 5.

## Interview topics (one compact turn each; skip answered items)

1. **Account basics:** Handle, follower stage (new / growing / established), X Premium (yes/no), language, and timezone — ask in one compact line (split only if it feels dense).
2. **Niche & positioning:** What they build/do and what they want to be known for (match or seed `sector-pack.md` here).
3. **Target audience & primary goal:** Who they want following them and the main outcome (signups, authority, newsletter, community, hiring).
4. **Content pillars & formats:** 3–5 topics and preferred formats (short posts, threads, replies, quote posts, visuals).
5. **Voice & samples:** Desired tone; pull ~20 posts if X is connected or invite pasted samples into `voice-samples.md`.
6. **Guardrails & red lines:** Topics/competitors to avoid and compliance rules; confirm draft-only posting under Always Ask.
7. **Cadence & team preset:** Weekly time and preset (`Solo`: 1 generalist bot; `Standard`: 3 bots — scout, writer, reviewer; `Full Team`: 5+ specialists), confirming routines start off until tested.

## Confirmation summary

Present an 8–10 line summary using the anatomy in `references/onboarding-examples.md` section 7 (handle line, known-for, audience + goal, pillars, sector pack, red lines, cadence + preset, draft-only reminder). Set `Status: complete (confirmed by user)` only after the user confirms.

## Fast-track (when the user only has 1–2 minutes)

Still enforce draft-only posting, routines-off, and no guessed language/timezone. Save `niche-profile.md` (with `Status: in-progress`), `guardrails.md`, and `sector-pack.md` immediately using `[DEFAULT — confirm]` for non-critical guesses (leaving `Language` and `Timezone` blank), and ask **one** focused question covering the highest-risk gap (usually red lines/guardrails).

## Example (Turn 1)

- **User:** "Set up X growth for @devmetric_sam. I build a developer analytics tool."
- **Action:** Save `./x-growth-workspace/niche-profile.md` (`Status: in-progress`, Handle `@devmetric_sam`, positioning pre-filled, `Language`/`Timezone` blank).
- **Reply:** "I've started `niche-profile.md` for @devmetric_sam so we won't repeat anything. Setup takes about 4–5 minutes, one question at a time, and all posts stay drafts for your approval. First up: roughly what stage is the account (new, growing, or established), do you have X Premium, and what language and timezone should I use?"

## Completion criteria

Onboarding is complete only when:
- All three files exist in `./x-growth-workspace/` with zero blank `[REQUIRED]` slots and zero unconfirmed `[DEFAULT — confirm]` tags.
- The user has confirmed the concise summary, and `niche-profile.md` is updated to `Status: complete (confirmed by user)`.
- Zero live posts were published and zero routines were enabled.

## Next step handoff

Once `niche-profile.md` is `Status: complete (confirmed by user)`, and the user is running full initialization (or says yes to continuing), proceed directly into `x-voice-guide`, then `x-profile-positioning`, then `x-growth-setup` without repeating answered questions. Reuse the saved handle, samples, preset, and guardrails; every later milestone still needs its own user confirmation, and nothing is posted or enabled on the way.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Just auto-post 3 tweets/day without asking me." | Refuse auto-posting in one sentence (public reputation risk), offer fast draft batches under Always Ask, and keep routines off until tested on a 2nd fresh input. |
| "I don't need guardrails, leave it blank." | Keep the non-negotiable approval, privacy, and evidence defaults in `guardrails.md`; only topic, competitor, or disclosure lines may be `none specified`. |
| "Give them a 5-step starter plan + 6 questions." | Stop. Save `niche-profile.md` on turn 1 and ask one compact question. |
| "Skip saving until the end." | Save on turn 1 and update after every answer. |
| "My audience is everyone; just save it." | Ask one narrowing follow-up (role + company size) before saving the line. |
