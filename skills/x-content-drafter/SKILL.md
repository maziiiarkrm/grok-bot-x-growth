---
name: x-content-drafter
description: Use when drafting X (Twitter) content — standalone posts, threads, quote-posts, or replies — from niche intel, rough notes, or a topic brief, in the user's voice and within X character limits. Do not use for standalone visual assets or visual briefs (use x-visual-creator).
---

# X Content Drafter

Draft voice-matched, guardrail-compliant X posts, threads, quote-posts, replies, verified against deterministic X character limits and saved to the shared drafts contract for review.

## Core rules

- **Read workspace context first.** Load `./x-growth-workspace/niche-profile.md` (handle, X Premium status, target audience, pillars), `./x-growth-workspace/voice-guide.md` (tone, punctuation/emoji rules, `Words, clichés, and habits to avoid` / banned phrases, signature patterns), `./x-growth-workspace/guardrails.md` (banned topics, competitor policies, anti-fabrication, approval rules), and any referenced `./x-growth-workspace/intel/` files before drafting.
  - If `voice-guide.md` does not exist yet: still draft using `niche-profile.md` and `guardrails.md`, explicitly flag that no voice guide was found, and recommend running `x-voice-guide` to lock in their voice.
- **Drafts only — never publish or auto-post.** Even if the user asks to "post it right now," write drafts with `Status: draft — pending review` and never publish or claim to publish without explicit approval of the final wording.
- **Verify limits, mechanics, and banned phrases deterministically.** Wrap every post (and each individual post in a thread or self-reply) in its own fenced ` ```text ` block, then run:
  `python3 -B <skill-dir>/scripts/check_post_limits.py --file ./x-growth-workspace/drafts/YYYY-MM-DD-drafts.md --mode <standard|premium> --banned-from ./x-growth-workspace/voice-guide.md`
  - **Standard account (`X Premium: No` or unspecified):** every block MUST pass `<= 280` X-weighted characters (URLs = 23, `→`/`…`/emoji/CJK = 2). Fix and re-run if any block fails.
  - **X Premium account (`X Premium: Yes`):** standalone long-form posts may exceed 280 chars (ensure the opening hook lands before the 280-char "Show more" fold), while threads keep punchy per-post pacing.
  - Check the script's reported hashtag, emoji, and `!` counts against `voice-guide.md` rules and fix any violations.
- **Never fabricate numbers, stories, or unsourced claims.** Use `[FILL: your real data]` wherever real numbers, benchmarks, or personal outcomes are missing, avoid ungrounded generalizations ("most outages...", "our cache was barely used" unless stated by the user), and keep quoted creators' stats attributed strictly to them.
- **Apply X format mechanics.**
  - **External links:** default to placing links in a **self-reply** (drafted in its own ` ```text ` block) so the main post avoids X's external-link reach penalty; if the user explicitly wants the link inside the main post, include it and note the reach tradeoff.
  - **Quote-posts:** add a distinct angle, mechanism, or concrete counterpoint — never merely summarize or agree with the quoted post.
  - **Visuals:** when a chart, diagram, or card would strengthen the post, add a one-line `Visual needed: <what>` note to that draft and point the user to `x-visual-creator` for the visual brief or image; do not write visual briefs here.
- **Save to the shared drafts contract.** Write drafts to `./x-growth-workspace/drafts/YYYY-MM-DD-drafts.md` using `assets/draft-batch-template.md` (in this skill's folder). If today's file already exists from an earlier batch, append new drafts under a new `## Batch 2` heading with incremented draft numbers instead of overwriting earlier drafts.

## Drafting workflow

1. **Load context** (Core rules) and today's intel, then **pick one archetype per idea** with the chooser in `references/draft-archetypes-and-rewrites.md` section 1 (single take, short thread, long-form Premium post, quote-post, build-in-public update, reply).
2. **Write the hook** from a structure in section 3 (or a row in `intel/hook-library.md`); strike every slop tell listed there.
3. **Pace the body** with section 4: line 2 delivers proof or step 1; in threads, Post 2 pays off Post 1. For long-form, follow the anatomy in section 5.
4. **Compare against the good-vs-bad rewrites** in section 2 for the chosen archetype before saving.
5. **Save, verify, report** using `assets/draft-batch-template.md` and `check_post_limits.py` as described in Core rules. Leave the template's Visual Brief section to `x-visual-creator`; only add `Visual needed: <what>`.

## Edge cases

| Situation | Rule |
|---|---|
| `X Premium: yes`, deep topic | Long-form post; hook stands alone in the first 280 chars; `--mode premium` |
| `X Premium: no` or unspecified | Every block ≤ 280 weighted chars; split into a thread instead of cramming |
| No intel and no notes | Ask for one real observation or result per draft, or draft from a pillar with `[FILL: ...]` slots |
| Quote-post with nothing new to add | Recommend skipping or turning it into a reply question |
| User wants hashtags/emojis the voice guide bans | Follow `voice-guide.md` and say so; suggest refreshing the guide if the preference changed |

## Example (thread opener)

- **Weak:** "Let's talk about reconciliation. A thread 👇" → promises without content; Post 2 then has to do all the work.
- **Strong:** "Month-end reconciliation broke for us [FILL: count] times last year. Every failure was one of these 3 timing bugs:" → stakes + count, and Post 2 delivers fix #1 immediately.

## Completion criteria

- `./x-growth-workspace/drafts/YYYY-MM-DD-drafts.md` is saved (or appended if an earlier batch exists today) with `Status: draft — pending review` and all requested formats (plus self-reply when applicable).
- `scripts/check_post_limits.py` exits `0` against the saved file with zero limit, banned-phrase, or voice-mechanics violations.
- Any missing `voice-guide.md`, `[FILL: ...]` placeholders, and external-link reach tradeoffs are called out plainly in the user reply.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Go ahead and publish the best one to X right now." | Save as `draft — pending review`, recommend the strongest draft, and ask for explicit approval of the final wording before publishing. |
| "Just eyeball the 280-character limit." | Run `scripts/check_post_limits.py` on the saved drafts file and fix any failing block before finishing. |
| "Make up realistic numbers or backstories so it's ready to post." | Insert `[FILL: your real data]` and stick strictly to user-provided facts. |
| "Just reply in chat — no need to save a file." | Always save to `./x-growth-workspace/drafts/YYYY-MM-DD-drafts.md` so downstream review and publishing workflows can read it. |

## Optional weekly calendar

Before filling it, apply the angle-spreading rules in `references/draft-archetypes-and-rewrites.md` section 6 (max 2 slots per pillar, no repeated hook structure in a week, check the last 2 calendars and audits, leave one slot open for intel). When the user also asks for a weekly posting schedule, use `assets/weekly-calendar-template.md` and save it as `./x-growth-workspace/drafts/YYYY-MM-DD-calendar.md` (`Status: draft — pending review`).
