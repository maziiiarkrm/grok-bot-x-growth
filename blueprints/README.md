# Bot Blueprints

Multi-bot team presets, role blueprints, and opt-in add-ons designed for **Grok Bot**. Start with [`presets.md`](./presets.md) to pick `Solo` (1 bot), `Standard` (3 bots), or `Full Team` (5 specialists + optional gated `coordinator`), decide whether an opt-in add-on applies, then run [`../skills/x-growth-setup/SKILL.md`](../skills/x-growth-setup/SKILL.md) to customize and provision them one by one.

## Files (10)

| File | Role |
|---|---|
| [`presets.md`](./presets.md) | Preset comparison, skills per role, optional add-ons, single-owner file map, pipeline, and team rules |
| [`intel-scout.md`](./intel-scout.md) | Sole X-read gatekeeper (`x-niche-intel-scanner`, `x-account-teardown`; read-only connectors) |
| [`content-studio.md`](./content-studio.md) | Onboarding, voice, positioning, drafting, repurposing, launches, and funnel plan (+ engagement in Standard) |
| [`quality-reviewer.md`](./quality-reviewer.md) | Independent editor for drafts, packs, campaigns, funnel copy, plugs, and quote drafts (+ weekly audit in Standard) |
| [`engagement-strategist.md`](./engagement-strategist.md) | Full-Team replies, launch reply trees and ally kits, reply plugs, warm DM drafts |
| [`growth-ops-auditor.md`](./growth-ops-auditor.md) | Full-Team weekly performance, ops hygiene, voice drift, pipeline audit, and Evergreen winners |
| [`coordinator.md`](./coordinator.md) | Optional routing layer — **only added after 2 clean specialist-chain runs**, keeping all approval stops |
| [`quote-radar.md`](./quote-radar.md) | **Opt-in add-on:** curated X-List quote-post scout with a recorded read budget |
| [`visual-producer.md`](./visual-producer.md) | **Opt-in add-on:** takes over `visuals/` so visual production is isolated from copywriting |
| [`team-roster-template.md`](./team-roster-template.md) | Shared roster with Bot IDs, add-ons, X read budget, and Consumes from / Hands off to links |

## Sharing & template reminders
- Custom MCPs, scripts, and code do **not** carry over in Grok Bot templates; configure connectors and API keys fresh after importing.
- Bots share one computer and its logins.
- Scrub all keys, tokens, internal URLs, and private data before publishing; template links are public unless restricted.
- Validate all blueprints anytime (from this folder):
  ```bash
  python3 -B ../skills/x-growth-setup/scripts/check_setup_plan.py --blueprints .
  ```
