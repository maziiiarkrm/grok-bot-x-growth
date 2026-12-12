# grok-bot-x-growth

A general-purpose **X (Twitter) growth skill bundle and multi-bot architecture** built primarily for **Grok Bot** and packaged in the open Agent Skills format (`SKILL.md` + `references/` + `assets/` + `scripts/`).

Built by X: [@Maziiiarkrm](https://x.com/Maziiiarkrm)

Every skill works standalone or together over one shared folder (`./x-growth-workspace/`), with strict human-in-the-loop guardrails: **draft-only posting under Always Ask**, zero fabricated metrics or URLs, single-owner file writes, and routines that start switched off until tested.

## How the pipeline works

```mermaid
flowchart LR
    subgraph Setup["1. Foundation"]
        OB["Onboarding<br/>niche-profile + guardrails"]
        VP["Voice Guide &<br/>Profile Positioning"]
        TS["Team Setup<br/>Solo / Standard / Full"]
        OB --> VP --> TS
    end

    subgraph Loop["2. Daily & Weekly Growth Loop"]
        IS["Intel Scout<br/>trends + teardowns"]
        QR["Quote Radar<br/>(optional X-List add-on)"]
        CS["Content Studio<br/>drafts, repurpose,<br/>launches, funnel"]
        VIS["Visual Producer<br/>(optional add-on)"]
        REV["Quality Reviewer<br/>voice, claims, limits"]
        HUM{{"Human Approval<br/>(Always Ask)"}}
        ENG["Engagement Strategist<br/>replies, plugs, DMs"]
        AUD["Growth Ops Auditor<br/>weekly metrics + ops"]

        IS --> CS
        QR -.-> CS
        CS <--> VIS
        CS --> REV
        QR -.-> REV
        REV --> HUM
        HUM -->|Manual post| ENG
        ENG --> AUD
    end

    TS --> IS
    AUD -->|Evergreen winners| CS
    AUD -->|Edit diffs| VP
```

## What ships in this bundle

| Folder | Contents | Details |
|---|---|---|
| [`skills/`](./skills/README.md) | **14 skills** (13 workflow skills + `x-growth-setup`), each a lean `SKILL.md` plus `references/` (15 files of worked good-vs-bad examples, decision tables, and failure-mode playbooks) and **12 deterministic Python verifiers** | Onboarding, voice guide, profile positioning, niche intel scanning, account teardowns, content drafting, repurposing, launch campaigns, conversion funnel, quality review, engagement playbook, visual creation, weekly audit, and team setup |
| [`blueprints/`](./blueprints/README.md) | **10 files**: 6 core role blueprints + 2 opt-in add-ons (`quote-radar`, `visual-producer`) + `presets.md` + `team-roster-template.md` | Solo (1 bot), Standard (3 bots), and Full Team (5 specialists + gated optional Coordinator), plus add-ons only when their trigger applies |
| [`references/sector-packs/`](./references/sector-packs/README.md) | **8 built-in sector packs** | Ready-made niche playbooks for crypto, AI/tech, software dev, finance/investing, SaaS founders, creator economy, fitness/health, and marketing/growth (plus custom pack fallback) |
| [`examples/sample-workspace/`](./examples/sample-workspace/README.md) | **8 files** showcasing **X: [@Maziiiarkrm](https://x.com/Maziiiarkrm)** plus its README | A finished workspace (profile, guardrails, voice guide, intel brief, drafts, review, metrics CSV, weekly audit) built on @Maziiiarkrm's real positioning, whose drafts, review, CSV, and audit pass the bundle's own verifiers; the sample posts, intel, and numbers are illustrative example outputs, not live @Maziiiarkrm data |

## Step 0: Install in Grok Bot

1. **Get the bundle:** clone this repository (`grok-bot-x-growth`) or unzip `grok-bot-x-growth.zip`.
2. **Put it where Grok Bot can read it:** upload or copy the whole folder into your Grok Bot workspace, or ask Grok Bot to install each folder under `skills/` into your shared skill library.
3. **Keep the layout intact:** `blueprints/` and `references/sector-packs/` must stay beside `skills/`, because `x-growth-onboarding` and `x-growth-setup` read them.
4. **Connect your X connector when you are ready** to scan or read X. Drafting, voice, and profile work do not need it.
5. **Paste the Quick Start prompt below.** Want to see the output first? Browse [`examples/sample-workspace/`](./examples/sample-workspace/README.md).

## Quick Start

Paste this one prompt into Grok Bot (with this bundle installed) to run the whole initialization. It pauses for your confirmation at every milestone and never bulk-creates anything:

```text
Initialize my X growth system from scratch using the grok-bot-x-growth skills.

1. Run x-growth-onboarding (one question at a time) to create ./x-growth-workspace/ with niche-profile.md, guardrails.md, and sector-pack.md. Don't repeat questions I've already answered.
2. After I confirm onboarding, chain straight into x-voice-guide (voice-guide.md), then x-profile-positioning (profile-positioning.md). Wait for my confirmation after each.
3. Then chain into x-growth-setup: recommend a preset (Solo, Standard, or Full Team), ask whether either opt-in add-on fits me (quote-radar for curated X-List quote-posts, visual-producer for frequent charts/diagrams), draft team-setup-plan.md and team-roster.md with the workspace folders intel/, drafts/, repurposed/, campaigns/, funnel/, engagement/, visuals/, and audits/ each assigned to exactly one bot, run check_setup_plan.py, and wait for me to approve the plan.
4. Once I approve, provision the team one bot at a time (core bots first, add-ons last), confirming each step with me before the next:
   a. Create the bot (intel-scout first in multi-bot presets, or the generalist bot in Solo).
   b. Wire its exact skills from its blueprint into its instructions/profile (e.g. intel-scout: x-niche-intel-scanner + x-account-teardown; content-studio: drafting, x-content-repurposer, x-launch-campaign, x-conversion-funnel; engagement-strategist: x-engagement-playbook + launch reply/ally kit + reply plugs).
   c. Create its own routine(s) from its blueprint (e.g. daily intel scan, weekly teardown to intel/YYYY-MM-DD-teardown.md, daily draft batch, weekly repurpose pack from audit Evergreen winners, reply and plug batches): one narrow routine per source/schedule, naming its skill in the prompt, enabled: false until the skill passes Test on a 2nd fresh input, quiet on no-change.
   d. Link it to teammates: record its real bot ID/name in team-roster.md, wire the exact producer -> consumer file paths in ./x-growth-workspace/ (single-owner writes), and put the upstream/downstream teammate names in its instructions so downstream bots read upstream outputs instead of re-reading X.
Keep every guardrail: draft-only posting under Always Ask, no proxy approval (another bot's "yes" never approves anything), intel-scout as the only X-read gatekeeper (quote-radar, if added, reads only its Lists inside a budget recorded in the plan and roster), no auto-DMs, no coordinator until 2 clean specialist runs, and no secrets saved anywhere.
```

**What happens, in order:** onboarding interview (~4–5 min) → voice guide → profile positioning → team plan + roster with optional add-on check (you approve) → per bot: create, assign skills, create switched-off routines, link to teammates. Short triggers such as "Set up my X growth system" start the same chain, because each initialization skill hands off to the next once you confirm its output.

### Manual path (6 steps)

Prefer to run skills one at a time? Use these steps instead:

1. **Initialize your workspace:** Start with [`x-growth-onboarding`](./skills/x-growth-onboarding/SKILL.md). In a ~4–5 minute one-question-at-a-time interview, it creates `./x-growth-workspace/niche-profile.md`, `guardrails.md`, and `sector-pack.md`.
2. **Lock in voice & profile:** Run [`x-voice-guide`](./skills/x-voice-guide/SKILL.md) to build `voice-guide.md` (split by posts, replies, and DMs) and [`x-profile-positioning`](./skills/x-profile-positioning/SKILL.md) for your bio, pinned post, and pillars.
3. **Run the daily loop:**
   - Scan opportunities with [`x-niche-intel-scanner`](./skills/x-niche-intel-scanner/SKILL.md) -> `intel/YYYY-MM-DD-intel.md`
   - Draft posts/threads/quotes with [`x-content-drafter`](./skills/x-content-drafter/SKILL.md) -> `drafts/YYYY-MM-DD-drafts.md`
   - Audit and fix every draft with [`x-post-reviewer`](./skills/x-post-reviewer/SKILL.md) -> `drafts/YYYY-MM-DD-review.md`
   - Run daily replies & launch windows with [`x-engagement-playbook`](./skills/x-engagement-playbook/SKILL.md) -> `engagement/`
   - Create X-ready charts, diagrams, visual briefs, and alt text with [`x-visual-creator`](./skills/x-visual-creator/SKILL.md) -> `visuals/`
4. **Run the growth stages (as needed):**
   - Tear down 3–10 peer accounts with [`x-account-teardown`](./skills/x-account-teardown/SKILL.md) -> `intel/YYYY-MM-DD-teardown.md`
   - Turn blogs, transcripts, releases, newsletters, or evergreen winners into a content pack with [`x-content-repurposer`](./skills/x-content-repurposer/SKILL.md) -> `repurposed/YYYY-MM-DD-<slug>.md`
   - Plan a 7–14 day launch with [`x-launch-campaign`](./skills/x-launch-campaign/SKILL.md) -> `campaigns/YYYY-MM-DD-<slug>.md`
   - Build a non-spammy bio CTA, pinned post, reply plugs, and warm DMs with [`x-conversion-funnel`](./skills/x-conversion-funnel/SKILL.md) -> `funnel/conversion-funnel.md`, `funnel/YYYY-MM-DD-plugs.md`
5. **Review weekly:** Run [`x-growth-audit`](./skills/x-growth-audit/SKILL.md) on your exported X analytics CSV, `ops-log.md`, `voice-guide.md`, and the pipeline folders -> `audits/YYYY-MM-DD-weekly-audit.md` (its Evergreen winners feed `x-content-repurposer`).
6. **Scale to a bot team (optional):** Run [`x-growth-setup`](./skills/x-growth-setup/SKILL.md) to turn your workspace and [`blueprints/`](./blueprints/README.md) into a Solo, Standard, or Full Team plan (plus the opt-in [`quote-radar`](./blueprints/quote-radar.md) or [`visual-producer`](./blueprints/visual-producer.md) add-ons when they fit), then provision each bot one by one: create it, assign its skills, create its own switched-off routines, and link it to the teammates whose outputs it consumes.

## Shared workspace contract (`./x-growth-workspace/`)

```text
x-growth-workspace/
├── niche-profile.md
├── guardrails.md
├── sector-pack.md
├── voice-samples.md
├── voice-guide.md
├── profile-positioning.md
├── team-setup-plan.md
├── team-roster.md
├── ops-log.md
├── intel/
│   ├── seen-ids.md
│   ├── hook-library.md
│   ├── YYYY-MM-DD-intel.md
│   ├── YYYY-MM-DD-teardown.md
│   ├── YYYY-MM-DD-quote-radar.md   (quote-radar add-on)
│   └── quote-seen-ids.md           (quote-radar add-on)
├── drafts/
│   ├── YYYY-MM-DD-drafts.md
│   ├── YYYY-MM-DD-review.md
│   ├── YYYY-MM-DD-calendar.md
│   └── YYYY-MM-DD-sent-vs-draft.md
├── repurposed/
│   └── YYYY-MM-DD-<slug>.md
├── campaigns/
│   └── YYYY-MM-DD-<slug>.md
├── funnel/
│   ├── conversion-funnel.md
│   └── YYYY-MM-DD-plugs.md
├── visuals/                        (visual-producer owns it when enabled)
│   ├── YYYY-MM-DD-slug.png
│   └── YYYY-MM-DD-slug-brief.md
├── engagement/
│   ├── engagement-playbook.md
│   └── YYYY-MM-DD-replies.md
├── analytics/
│   └── YYYY-MM-DD-metrics.csv
├── audits/
│   └── YYYY-MM-DD-weekly-audit.md
└── backups/
    └── YYYY-MM-DD/
```

Who writes each path in each preset is defined once in the single-owner file map in [`blueprints/presets.md`](./blueprints/presets.md).

## Non-negotiable guardrails
- **Human-in-the-loop only:** All posts, replies, plugs, and DMs stay drafts behind Always Ask rules. No auto-DMs or automated posting. Another bot's "yes" never counts as user approval, and approvals never carry across chats.
- **Single X-read gatekeeper:** In multi-bot presets, only `intel-scout` runs X reads; the opt-in `quote-radar` reads only its named Lists inside a budget recorded in `team-setup-plan.md` and `team-roster.md`. Write/admin tools stay disabled on read-only connectors.
- **Single-owner writes:** No two bots write the same file; `visuals/` moves to `visual-producer` only when that add-on is enabled.
- **Routines start switched off (`enabled: false`):** Enable a routine only after its skill passes Test on a second fresh input, watch the first 3 runs, stay quiet on no-change, and report failed sources instead of reusing stale data.
- **Coordinator gate:** Never add `coordinator` on day 1; run the specialist chain cleanly twice first, and keep every specialist approval stop intact.
- **Template & secret hygiene:** Custom MCPs, scripts, and code do **not** carry over in Grok Bot templates—reconnect connectors and API keys after importing. Bots share one computer and its logins. Never embed secrets, tokens, or private URLs in blueprints or workspace files; template links are public unless restricted.

## Deterministic verification scripts

Twelve skills ship with a zero-dependency Python 3 verifier (or dedup helper, for `x-niche-intel-scanner`). Run them as `python3 -B <skill-dir>/scripts/<script>.py` (`-B` avoids `__pycache__`):
- `skills/x-profile-positioning/scripts/check_profile_limits.py`
- `skills/x-niche-intel-scanner/scripts/dedup_seen_ids.py`
- `skills/x-account-teardown/scripts/check_teardown.py`
- `skills/x-content-drafter/scripts/check_post_limits.py`
- `skills/x-content-repurposer/scripts/check_repurpose_pack.py`
- `skills/x-launch-campaign/scripts/check_launch_plan.py`
- `skills/x-conversion-funnel/scripts/check_funnel_assets.py`
- `skills/x-post-reviewer/scripts/audit_drafts.py`
- `skills/x-engagement-playbook/scripts/check_engagement_batch.py`
- `skills/x-growth-audit/scripts/analyze_x_metrics.py`
- `skills/x-visual-creator/scripts/check_visual_spec.py`
- `skills/x-growth-setup/scripts/check_setup_plan.py`

## License

Released under the [MIT License](./LICENSE).

Built by X: [@Maziiiarkrm](https://x.com/Maziiiarkrm)
