---
name: x-launch-campaign
description: Use when planning an X (Twitter) launch campaign over roughly 7–14 days — a product or feature launch, open-source release, newsletter or waitlist launch, course or community opening, major milestone, or a flagship thread — including pre-launch teasers, launch-day hero post or thread, demo visual handoff, reply tree, ally or partner quote-post kit, and post-launch proof and recap posts. Also use when the user asks how to announce something big on X or wants a launch-week posting plan. Do not use for an ordinary daily draft batch (use x-content-drafter) or a 30-minute reply window around a single post (use x-engagement-playbook).
---

# X Launch Campaign

Plan a 7–14 day launch arc on X — **pre-launch (T-7 to T-1) → launch day (T0) → post-launch (T+1 to T+7)** — as one draft campaign file that drafting, visual, engagement, and review bots can each pick up. Nothing in it posts, DMs, or schedules itself.

## Inputs (read before planning)

- `./x-growth-workspace/niche-profile.md`, `voice-guide.md`, `guardrails.md`, `profile-positioning.md` (bio and pinned post must match the launch).
- **Launch brief from the user:** what launches, launch date and timezone, audience, the one action you want (sign up, star, buy, subscribe), destination URL, real proof available (beta users, benchmarks, quotes), and allies who agreed to help.
- Missing launch date, destination, or proof: ask one question at a time. Never fill proof with invented numbers; use `[FILL: ...]` and list it under `## Claims to verify`.

## Workflow

1. **Pick the playbook** for the launch type with the decision table in `references/launch-playbooks-and-examples.md` section 1 and the window length rules in section 2 (small feature: T-3 to T+3; product or major release: T-7 to T+7).
2. **Write the launch brief block:** product, date, CTA, destination, and the facts you may cite. Every number in any post must appear in this block or be `[FILL: ...]`.
3. **Pre-launch (T-7 to T-1):** 3–5 teasers that build the problem and show work in progress, not countdown spam. Use the teaser ladder in section 3.
4. **Launch day (T0):** a hero post or thread (hook in the first 280 chars), a `Visual needed:` demo handoff for `x-visual-creator` / `visual-producer`, a reply tree (FAQ replies, proof reply, link self-reply), and a 30–60 minute live window that `x-engagement-playbook` owns. Compare against section 4.
5. **Ally / partner kit (draft-only):** a short ask message per ally and two suggested quote angles they can rewrite in their own words. Only for people who already agreed or have a real relationship; see section 5 for what crosses into spam.
6. **Post-launch (T+1 to T+7):** proof posts (real usage, feedback, lessons), a recap thread, and a thank-you that credits allies. Section 6 has the recap patterns.
7. **Approval stops:** list every point where the user must approve wording before anything goes out.
8. **Save and verify:** write `./x-growth-workspace/campaigns/YYYY-MM-DD-<slug>.md` from `assets/launch-campaign-template.md` (date = launch day), then run:
   ```bash
   python3 -B <skill-dir>/scripts/check_launch_plan.py --file ./x-growth-workspace/campaigns/YYYY-MM-DD-<slug>.md --mode <standard|premium> --banned-from ./x-growth-workspace/voice-guide.md
   ```
   Fix every `[FAIL]` until it exits `0`.

## Handoffs (multi-bot presets)

- `content-studio` owns the campaign file and the post drafts; `visual-producer` (if active) or `content-studio` via `x-visual-creator` makes the demo visual.
- `engagement-strategist` turns the reply tree and ally kit into `engagement/` reply batches; `quality-reviewer` reviews every post via `x-post-reviewer` before the user sees final copy.
- Update `profile-positioning.md` only through `x-profile-positioning` with user confirmation.

## Edge cases

| Situation | Rule |
|---|---|
| Launch is in < 7 days | Compress to T-3 to T+4 (7 days); never pad with filler posts |
| Launch date slips | Re-date the file, keep posted items, mark unposted teasers `superseded` |
| No real proof yet | Use process proof (build log, demo) instead of traction claims |
| Paid launch or regulated niche (finance, health) | Add a `Claims to verify` line per claim and respect `guardrails.md` disclaimers |

## Completion criteria

- Campaign file saved with `Status: draft — pending user approval`, a `Window:` line of 7–14 days, all three phases, a reply tree, a visual handoff, an ally kit marked draft-only, `## Claims to verify`, and `## Approval stops`.
- `check_launch_plan.py` exits `0`.
- The user reply lists the calendar at a glance, every `[FILL: ...]`, and who reviews what.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "DM everyone who liked the teaser with the link." | Refuse mass DMs; offer a reply plug draft and a warm DM only for people who asked. |
| "Say we have 10k users, we will soon." | Use the real number or `[FILL: ...]`; list it in Claims to verify. |
| "Schedule all 15 posts to go out automatically." | Keep drafts; the user approves each post's final wording. |
| "Ask 50 big accounts to quote us." | Ally kit only for people with a real relationship or prior agreement. |
| "Countdown post every day: 5 days left!" | Teasers must carry information (problem, progress, proof). |

## Example (launch-day hook)

- **Weak:** "🚀 It's finally here!!! The tool that will revolutionize your workflow. Link below 👇"
- **Strong:** "For 6 months we hand-wrote every migration rollback. Today we're shipping Rollback: it generates the down-migration from your diff and tests it before you merge. Free for open source. Demo ↓" — the 6 months and the free tier are in the launch brief; demo visual handed off; link in the self-reply.
