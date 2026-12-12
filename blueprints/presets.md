# X Growth Bot Team Presets

Choose one preset based on posting volume and how many specialist roles you want to manage, then add an opt-in add-on only if its trigger applies. Every bot shares `./x-growth-workspace/`, runs draft-only under Always Ask, and receives a copy of `team-roster.md`.

## Preset comparison

| Preset | Bots | Composition | Best for |
|---|---|---|---|
| **Solo** | 1 | 1 generalist bot running all 13 workflow skills on demand | Getting started, <5 posts/week, minimal setup |
| **Standard** | 3 | `intel-scout` (sole X-read gatekeeper), `content-studio`, `quality-reviewer` | Daily creators wanting separation between reading, writing, and reviewing |
| **Full Team** | 5 (+1 optional) | `intel-scout`, `content-studio`, `quality-reviewer`, `engagement-strategist`, `growth-ops-auditor` + optional `coordinator` (**only after** 2 clean specialist-chain runs) | High-output accounts running daily intel, drafts, engagement, launches, and weekly audits |

## Skills per role

| Role | Skills |
|---|---|
| `intel-scout` | `x-niche-intel-scanner`, `x-account-teardown` |
| `content-studio` | `x-growth-onboarding`, `x-voice-guide`, `x-profile-positioning`, `x-content-drafter`, `x-visual-creator`, `x-content-repurposer`, `x-launch-campaign`, `x-conversion-funnel` (+ `x-engagement-playbook` in Standard) |
| `quality-reviewer` | `x-post-reviewer` (+ `x-growth-audit` in Standard) |
| `engagement-strategist` | `x-engagement-playbook`, `x-launch-campaign` (reply tree + ally kit), `x-conversion-funnel` (plugs + warm DMs) |
| `growth-ops-auditor` | `x-growth-audit` |
| `coordinator` | none (routing only) |
| `quote-radar` (add-on) | `x-niche-intel-scanner` (List mode), `x-engagement-playbook`, `x-voice-guide` |
| `visual-producer` (add-on) | `x-visual-creator` |
| Setup owner | `x-growth-setup` (run once by the user's main bot; `Solo` bot in Solo) |

## Optional add-ons (opt-in, never part of a default preset)

| Add-on | Add when | Requires | Write handoff |
|---|---|---|---|
| [`quote-radar`](./quote-radar.md) | User curates X Lists and wants a dedicated quote-post feed; posts 5+ times/week | Standard or Full Team; `intel-scout` ran cleanly twice; List read budget recorded in `team-setup-plan.md` and `team-roster.md` | Owns only `intel/YYYY-MM-DD-quote-radar.md` and `intel/quote-seen-ids.md`; never touches `intel-scout` files |
| [`visual-producer`](./visual-producer.md) | Frequent charts, diagrams, carousels, or launch demo visuals slow down `content-studio` | Standard or Full Team | Takes over `visuals/` from `content-studio`, which then writes `Visual needed:` requests inside its own files |

## Single-owner file map (no two bots own the same file)

| Workspace path | Solo owner | Standard owner | Full Team owner | With add-on |
|---|---|---|---|---|
| `niche-profile.md`, `guardrails.md`, `sector-pack.md`, `voice-samples.md`, `voice-guide.md`, `profile-positioning.md`, `backups/`, `drafts/YYYY-MM-DD-sent-vs-draft.md` | Solo bot | `content-studio` | `content-studio` | unchanged |
| `intel/YYYY-MM-DD-intel.md`, `intel/seen-ids.md`, `intel/hook-library.md`, `intel/YYYY-MM-DD-teardown.md` | Solo bot | `intel-scout` | `intel-scout` | unchanged |
| `intel/YYYY-MM-DD-quote-radar.md`, `intel/quote-seen-ids.md` | Solo bot (if used) | — | — | `quote-radar` |
| `drafts/YYYY-MM-DD-drafts.md`, `drafts/YYYY-MM-DD-calendar.md` | Solo bot | `content-studio` | `content-studio` | unchanged |
| `visuals/` | Solo bot | `content-studio` | `content-studio` | `visual-producer` |
| `repurposed/`, `campaigns/`, `funnel/conversion-funnel.md` | Solo bot | `content-studio` | `content-studio` | unchanged |
| `drafts/YYYY-MM-DD-review.md` | Solo bot | `quality-reviewer` | `quality-reviewer` | unchanged |
| `engagement/engagement-playbook.md`, `engagement/YYYY-MM-DD-replies.md`, `funnel/YYYY-MM-DD-plugs.md` | Solo bot | `content-studio` | `engagement-strategist` | unchanged |
| `audits/YYYY-MM-DD-weekly-audit.md`, `ops-log.md` | Solo bot | `quality-reviewer` | `growth-ops-auditor` | unchanged |
| `team-setup-plan.md`, `team-roster.md` | Setup owner (`x-growth-setup`) | Setup owner (`x-growth-setup`) | Setup owner (`x-growth-setup`) | unchanged |

## Pipeline at a glance (Full Team + add-ons)

`intel-scout` → `intel/` (daily intel, teardowns) → `content-studio` (drafts, `repurposed/`, `campaigns/`, `funnel/conversion-funnel.md`) and `engagement-strategist` (replies, `funnel/YYYY-MM-DD-plugs.md`) → `quality-reviewer` (`drafts/YYYY-MM-DD-review.md`) → user approves and posts → `growth-ops-auditor` (`audits/` with Evergreen winners) → back to `content-studio`'s `x-content-repurposer`. Add-ons slot in as `quote-radar` → `intel/YYYY-MM-DD-quote-radar.md` → `content-studio` / `quality-reviewer`, and `content-studio` `Visual needed:` requests → `visual-producer` → `visuals/`.

## Non-negotiable team rules
- **Single X-read gatekeeper:** In `Standard` and `Full Team`, only `intel-scout` runs X reads. The one exception is the opt-in `quote-radar`, which reads only its named X List(s) inside a budget agreed with `intel-scout` and recorded in `team-setup-plan.md` and `team-roster.md`. Every other bot reads `intel/` files or asks `intel-scout`.
- **Routines start switched off (`enabled: false`):** enable only after the skill passes Test on a second fresh input; watch 3 runs; quiet on no-change.
- **Permanent roles vs group chats:** Keep permanent bot roles for ongoing work; a time-boxed group chat can support a single launch, but the campaign file still lives in `campaigns/`.
- **Coordinator gate:** Do not create `coordinator` on day 1. Run the specialist chain cleanly twice first, then add `coordinator` keeping every approval stop the specialists have.
- **No proxy approval:** Another bot's "yes" never counts as the user's approval, and a "yes" in one chat does not carry across chats.
- **Template & sharing rules:** Custom MCPs, scripts, and code do **not** carry over in Grok Bot templates—re-connect connectors and API keys after importing. Bots share one computer and its logins. Scrub all keys, internal URLs, and private data before publishing; template links are public unless restricted.
