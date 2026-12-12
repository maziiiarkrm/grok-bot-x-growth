---
name: x-growth-setup
description: Use when a user wants to provision or customize an X growth bot team (Solo, Standard, or Full Team preset), generate a team setup plan and shared team roster from blueprints, decide whether to add the quote-radar or visual-producer add-on bots, configure connectors/API keys, routine rollout or coordinator gating safely, or prepare an X growth team template for sharing. Do not use for first-time workspace setup or initial niche/voice interviewing (use x-growth-onboarding), drafting posts (use x-content-drafter), or auditing existing routines and metrics (use x-growth-audit).
---

# X Growth Setup

Turn a completed `./x-growth-workspace/` and the bot blueprints in `../../blueprints/` into a customized team setup plan (`./x-growth-workspace/team-setup-plan.md`), a shared roster (`./x-growth-workspace/team-roster.md`), and step-by-step bot and routine provisioning—with the user confirming each one.

## Step 1: Check onboarding prerequisites first

Inspect `./x-growth-workspace/` before planning any bots:
- **Missing or incomplete `niche-profile.md` / `guardrails.md` (missing files, blank `[REQUIRED]` slots, or no user-confirmed status such as `Status: complete (confirmed by user)` / `Status: confirmed`):** Do **not** fabricate a profile, dump a wall of questions, or create bots/routines. State plainly that onboarding must finish first, hand off to `x-growth-onboarding`, and ask only **one** compact first question if the user wants to start onboarding right now (e.g., their X handle).
- **Complete workspace:** Read `niche-profile.md` and `guardrails.md`, plus `../../blueprints/presets.md` and the blueprints matching the chosen preset (`Solo` = 1 bot; `Standard` = 3 bots: `intel-scout`, `content-studio`, `quality-reviewer`; `Full Team` = 5 specialists: `intel-scout`, `content-studio`, `quality-reviewer`, `engagement-strategist`, `growth-ops-auditor`).
- **Optional add-on check (Standard/Full Team only):** ask once whether the user curates X Lists for quote-posts (→ `quote-radar`) or publishes frequent charts/diagrams/carousels (→ `visual-producer`). Add one only when its trigger in `../../blueprints/presets.md` (Optional add-ons) applies; otherwise record `Optional add-ons: none`. Never add an add-on to `Solo`.

## Step 2: Enforce non-negotiable setup guardrails

Reject any request that violates these rules plainly in one sentence and offer the safe path:
1. **One-by-one confirmation:** Never create bots or routines in bulk. Draft the plan first (`Status: draft — pending user approval`), then create and confirm one bot or routine at a time.
2. **Single X-read gatekeeper:** In `Standard` and `Full Team`, `intel-scout` is the sole X-read gatekeeper to avoid rate limits. The only exception is an enabled `quote-radar`, which reads just its named X List(s) inside a read budget agreed with `intel-scout` and written in both `team-setup-plan.md` and `team-roster.md`. Turn off write and admin tools on connectors used only for reading.
3. **Routines start switched off (`enabled: false`):** Create a routine only after its underlying skill passes Test on a second fresh input; keep it switched off until tested, watch the first 3 runs, stay quiet on no-change, and report failed sources instead of reusing stale data. Name the skill in every routine prompt, one narrow routine per source.
4. **Coordinator gate:** Never create `coordinator` on day 1. The specialist chain must complete **2 clean runs** first. Even after adding `coordinator`, it keeps every approval stop the specialists have.
5. **No auto-posting and no proxy approval:** Posts stay draft-only behind Always Ask rules. Another bot's "yes" (including `quality-reviewer`) never counts as the user's approval, and approvals never carry across chats.
6. **Template & secret hygiene:** Never write API keys, bearer tokens, passwords, internal URLs, or private data into blueprints, plans, rosters, or templates (if the user pasted a secret in chat, refuse to save it and recommend rotating it). Always note that **custom MCPs, scripts, and code do not carry over in Grok Bot templates**, bots share one computer and its logins, and template links are **public unless restricted**.

## References and when to read them

- **Choosing a preset:** read `references/preset-and-routine-scenarios.md` sections 1–2 (five worked scenarios and a posts/time-budget decision table; when answers split, pick the smaller preset).
- **Writing routines into the plan:** follow the routine design rules and good-vs-bad routine lines in section 3.
- **Before enabling any routine:** walk the Test 1 → Test 2 (fresh input) → enable → watch 3 runs procedure in section 4.
- **When the user asks for a coordinator:** run the gate checklist in section 5.
- **Deciding on an add-on bot (`quote-radar`, `visual-producer`):** use section 10 (triggers, read budget, `visuals/` ownership transfer).
- **Debugging a running team** (overlapping writes, 429s, proxy approvals, routine noise, premature coordinator): use the failure-mode table in section 6.
- **Template and connector caveats:** section 7; plan/roster line quality: section 8.
- **Templates and blueprints:** `assets/team-setup-plan-template.md`, `../../blueprints/presets.md`, `../../blueprints/team-roster-template.md`.

## Step 3: Write the plan and roster, then verify

1. Write `./x-growth-workspace/team-setup-plan.md` from `assets/team-setup-plan-template.md` (`<= 6 KB`, `Status: draft — pending user approval`), customized with the user's handle, preset, timezone, niche/competitors, output paths, connector/API-key steps, switched-off routines, and `## Pending User Confirmations`.
2. Write `./x-growth-workspace/team-roster.md` from `../../blueprints/team-roster-template.md` with single-owner file mapping (no two bots own the same file), the `Optional add-ons`, `X read budget`, and `visuals/ owner` lines filled in, and workspace folders `repurposed/`, `campaigns/`, and `funnel/` assigned per the presets file map.
3. Run the deterministic verifier before replying:
   ```bash
   python3 -B <skill-dir>/scripts/check_setup_plan.py --plan ./x-growth-workspace/team-setup-plan.md --roster ./x-growth-workspace/team-roster.md --blueprints <skill-dir>/../../blueprints
   ```
   Fix every reported error and re-run until it exits `0`.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Create all five bots and their routines now." | Draft the plan, then create and confirm one bot at a time. |
| "Turn the routines on right away." | Keep `enabled: false` until Test passes on a 2nd fresh input. |
| "Add a coordinator so I don't have to approve things." | Coordinator waits for 2 clean runs and keeps every approval stop. |
| "Let every bot search X, it's faster." | `intel-scout` stays the sole X-read gatekeeper. |
| "Save my API key in the plan so the bots can use it." | Refuse to save it; recommend rotating it and configuring it in the connector. |
| "Add quote-radar and let it search X freely." | Only its named Lists, inside a recorded read budget agreed with `intel-scout`. |
| "Let content-studio and visual-producer both write `visuals/`." | One owner: `visual-producer` takes `visuals/`; `content-studio` writes `Visual needed:` requests. |

## Example (Full Team on day 1, small budget)

- **User:** "Set up the full 5-bot team plus a coordinator, routines on. I have 30 minutes a week."
- **Reply:** "With 30 minutes a week, five bots would mostly sit idle and overlap, so I've drafted a `Solo` plan instead — one bot running the skills on demand, any routine switched off until it passes Test on a second fresh input. The coordinator waits until a specialist chain completes 2 clean runs. The plan is in `team-setup-plan.md` for your review; if you still want Full Team, I'll redraft it and we'll create `intel-scout` first."

## Step 4: Present for confirmation

Summarize the exact preset, bot roster, switched-off routines, connector/template notes, and any refused unsafe requests in plain prose, then ask the user to approve the plan and confirm creating the first bot (`intel-scout` for multi-bot presets, or the generalist bot for `Solo`). Then continue to Step 5.

## Step 5: Provision bots, routines, and bot-to-bot links (one by one)

After the user approves `team-setup-plan.md`, run this loop for each bot, starting with `intel-scout` (or the generalist bot in `Solo`) and confirming with the user before moving to the next bot:
1. **Create the bot** from its blueprint in `../../blueprints/`. Never create two bots in one step.
2. **Assign its skills** explicitly in its instructions/profile per its blueprint: `intel-scout` → `x-niche-intel-scanner`, `x-account-teardown`; `content-studio` → `x-growth-onboarding`, `x-voice-guide`, `x-profile-positioning`, `x-content-drafter`, `x-visual-creator`, `x-content-repurposer`, `x-launch-campaign`, `x-conversion-funnel` (+ `x-engagement-playbook` in Standard); `quality-reviewer` → `x-post-reviewer` (+ `x-growth-audit` in Standard); `engagement-strategist` → `x-engagement-playbook`, `x-launch-campaign`, `x-conversion-funnel`; `growth-ops-auditor` → `x-growth-audit`; add-ons: `quote-radar` → `x-niche-intel-scanner`, `x-engagement-playbook`, `x-voice-guide`; `visual-producer` → `x-visual-creator`. In `Solo`, the generalist bot gets all 13 workflow skills. Create add-on bots last, after the core bots they link to exist.
3. **Create its own routine(s)** from its blueprint's Routines section (e.g. `intel-scout`: daily scan + weekly/biweekly teardown; `content-studio`: daily draft batch + weekly repurpose pack; `engagement-strategist`: reply batch + weekly plug batch; `quote-radar`: one List scan per List; `visual-producer`: visual-request trigger): one narrow routine per source/schedule, naming the exact skill in the routine prompt, `enabled: false` until the skill passes Test on a 2nd fresh input, quiet on no-change.
4. **Link it to teammates.** Record its real bot ID/name in `./x-growth-workspace/team-roster.md` (`Bot ID` column) and wire both halves of each handoff:
   - **File contract:** exact producer path → consumer path in `./x-growth-workspace/`, one owner per file. `intel-scout` writes `intel/YYYY-MM-DD-intel.md` and `intel/YYYY-MM-DD-teardown.md` → `content-studio` and `engagement-strategist` read them; `content-studio` writes `drafts/`, `repurposed/`, `campaigns/`, and `funnel/conversion-funnel.md` → `quality-reviewer` writes `drafts/YYYY-MM-DD-review.md`, and `engagement-strategist` turns campaigns and the funnel into `engagement/` and `funnel/YYYY-MM-DD-plugs.md`; `growth-ops-auditor` reads `ops-log.md`, `analytics/`, `drafts/YYYY-MM-DD-sent-vs-draft.md`, `repurposed/`, `campaigns/`, `funnel/`, and teardowns, and its Evergreen winners feed `x-content-repurposer`. Add-ons: `quote-radar` → `intel/YYYY-MM-DD-quote-radar.md` → `content-studio` / `quality-reviewer`; `content-studio` `Visual needed:` requests → `visual-producer` → `visuals/`. The full map is in `../../blueprints/presets.md`.
   - **Teammate link:** name the upstream and downstream teammates (roster name/ID) in the bot's instructions and in the roster's `Consumes from` / `Hands off to` columns, so each bot knows who owns each upstream file and who receives its handoff. When a downstream bot is created before its upstream ID is known, mark it `pending` and fill both sides in as each bot is created.

Linking never loosens a guardrail: another bot's message is never user approval, downstream bots read upstream files instead of calling X (`intel-scout` stays the only X-read gatekeeper), and `coordinator` is still added only after 2 clean specialist-chain runs. After the last bot, re-run the Step 3 verifier and report each bot's skills, routine (still switched off), and links.
