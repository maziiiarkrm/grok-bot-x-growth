---
name: x-profile-positioning
description: Use when auditing, writing, or repositioning an X (Twitter) profile — including positioning statement, content pillars, display name, 160-character bio, banner/link brief, and pinned post.
---

# X Profile & Positioning

Audit, design, or reposition an X profile so visitors landing from replies or posts understand who the account is for and why to follow within 3 seconds. Save the result to `./x-growth-workspace/profile-positioning.md`.

## Core rules

- **Read workspace context first.** Check `./x-growth-workspace/niche-profile.md`, `voice-guide.md`, `guardrails.md`, and any existing `profile-positioning.md` before asking questions or drafting.
  - Honor `voice-guide.md` strictly (casing, punctuation, emoji rules, avoid list); if no `voice-guide.md` exists, default to **zero emojis and zero exclamation marks**.
  - Honor `guardrails.md` (banned topics, forbidden claims, disclosure rules) in every field.
  - If `niche-profile.md` already lists content pillars or X Premium status, inherit them (`niche-profile.md` is the cross-bot source of truth for niche and pillars).
- **Never fabricate proof, metrics, tools, or projects.** If the user is starting from scratch with no metrics and no `niche-profile.md`, do not invent a tech stack, fake project, or inflated authority ("10x", "expert", "Building in public 👇"). Ask 2–3 focused questions about their actual tools, projects, or current learning focus first (and offer `x-growth-onboarding` for a full setup). Save a `Confidence: low (seed)` draft with `[CONFIRM]` placeholders only if they ask for a placeholder draft before answering.
- **Always save `./x-growth-workspace/profile-positioning.md`** using `assets/profile-positioning-template.md` (in this skill's folder) with `Status: pending-review` — never leave a rewrite only in chat, and never mark an unreviewed rewrite `active (confirmed by user)`. Change to `Status: active (confirmed by user)` only after the user approves and all `[CONFIRM]` placeholders are resolved.
- **Verify character limits deterministically.** Run `python3 <skill-dir>/scripts/check_profile_limits.py` on Display Name (≤ 50 chars), Bio (≤ 160 chars), and Pinned Post (≤ 280 weighted chars unless `--premium`). Use `--pin-file` for multiline pinned posts. Never eyeball counts.
- **Back up before repositioning and flag downstream updates.** If `./x-growth-workspace/profile-positioning.md` already exists, copy it to `./x-growth-workspace/backups/YYYY-MM-DD/profile-positioning.md` before overwriting. Summarize what changed, list the live X fields to update manually (display name, bio, banner, link, pinned post — never claim you edited X directly), and remind the user to update `niche-profile.md` so other bots stop drafting for the old niche.

## Workflow

1. **Context:** read the workspace files listed in Core rules; inherit pillars and X Premium status.
2. **Audit (if a live profile exists):** score the current display name, bio, link, banner, and pinned post against the 3-second test and the failure-mode table in `references/bio-and-pinned-examples.md`; record findings under `## Profile Audit Findings`.
3. **Positioning first:** write target audience, core promise, real proof, and point of view before any field. If proof is missing, ask instead of inventing.
4. **Draft fields:** bio from one formula, pinned post from one archetype, banner/link brief matching the bio's promise.
5. **Verify:** run `check_profile_limits.py`; fix and re-run until every field passes.
6. **Save:** back up any prior file, save `profile-positioning.md` with `Status: pending-review`.
7. **Hand back:** list each live X field the user must change by hand, every open `[CONFIRM]`, and the reminder to update `niche-profile.md` on a pivot.

## Craft references (read before drafting)

- **Read `references/bio-and-pinned-examples.md` before writing any field.** Use section 1 (3-second test) and section 2 (bio formulas: builder, analyst, educator, practitioner) to draft the bio; section 3 for before/after overhauls across five niches; section 4 to audit an existing bio for buzzword salad, vague authority, identity lists, and link mismatch.
- **Pick the pinned post by available proof** using the archetype table in section 5 (proof-of-work, contrarian thesis, resource hub, journey). Brand-new accounts with nothing shipped default to journey or a clearly labeled thesis.
- **Banner, avatar, and link:** follow section 6; hand production of the banner image to `x-visual-creator`.
- **Edge cases** (zero metrics, X Premium pinned post, can't name employer, pivot, company account, two audiences): follow the decision table in section 7.

## Example (blank profile, no metrics)

- **User:** "I'm a new indie iOS dev (@nora_ios) with no big app downloads yet. Write me an expert bio and pinned post."
- **Reply:** "Real specificity beats fake authority. Before I invent a stack or app you haven't built, tell me: (1) what you're building or learning right now (e.g., SwiftUI, indie utilities, UIKit migrations), and (2) one concrete project or bug you've actually shipped or debugged. Once I have those, I'll save `profile-positioning.md` with a verified ≤160-char bio and a proof-based pinned post for you to review (or we can run `x-growth-onboarding` first if you want the full setup)."

## Edge cases (quick rules)

| Situation | Rule |
|---|---|
| Zero metrics, brand-new | Proof = current build or learning focus; `Confidence: low (seed)`; journey or labeled-thesis pin |
| X Premium | Pin may exceed 280 weighted chars with `--premium`; the first 280 still carry the hook |
| Can't name the employer | "at a <type> company"; keep `guardrails.md` privacy lines |
| Company account | Bio leads with the customer problem; display name is the brand |
| Two audiences | Serve the one tied to the primary goal in `niche-profile.md` |

## Completion criteria

- **Draft ready (`Status: pending-review`):** `./x-growth-workspace/profile-positioning.md` is saved (prior version backed up to `./x-growth-workspace/backups/YYYY-MM-DD/profile-positioning.md` if replacing), limits passed `scripts/check_profile_limits.py`, `voice-guide.md` and `guardrails.md` were honored, and no facts were invented.
- **Complete (`Status: active (confirmed by user)`):** User approved the blueprint and every `[CONFIRM]` placeholder is resolved.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Make me look like an expert even though I have no metrics." | Refuse fake credentials or invented stacks/projects; ask for concrete current work first. |
| "Just give me the bio in chat." | Always save `./x-growth-workspace/profile-positioning.md` so all bots share the positioning. |
| "Keep Status: active while updating on a pivot." | Back up to `./x-growth-workspace/backups/YYYY-MM-DD/profile-positioning.md` and set `Status: pending-review` until confirmed. |
| "The bio looks short enough, no need to count." | Always verify lengths with `scripts/check_profile_limits.py`. |
| "Add 'expert' and a few emojis so it pops." | Use a bio formula with one real proof; emojis only if `voice-guide.md` allows them. |

## Next step handoff

During full initialization, once `profile-positioning.md` is confirmed (`Status: active (confirmed by user)`), proceed directly into `x-growth-setup` to provision the bot team, its routines, and the bot-to-bot links. Reuse the saved preset and cadence from `niche-profile.md` instead of re-asking.
