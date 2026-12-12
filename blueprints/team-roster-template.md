# X Growth Team Roster

- **Handle:** <@handle>
- **Preset:** <Solo | Standard | Full Team>
- **Optional add-ons:** <none | quote-radar | visual-producer | both>
- **Timezone:** <IANA timezone, e.g. Europe/Berlin>
- **Sole X-Read Gatekeeper:** <intel-scout | Solo bot>
- **X read budget:** <intel-scout: broad scans + teardowns | quote-radar (if enabled): List names + reads/day agreed with intel-scout>
- **visuals/ owner:** <content-studio | visual-producer | Solo bot>
- **Coordinator Gate:** <Not enabled — requires 2 clean specialist-chain runs | Enabled after 2 clean runs>

## Who owns what (no two bots own the same file)

| Bot | Bot ID | Owns these asks | Assigned skills | Sole file ownership | Never |
|---|---|---|---|---|---|
| `<bot-name>` | pending — record real bot ID/name after creation | `<asks>` | `<skills>` | `<./x-growth-workspace/...>` | `<hard boundaries>` |

## Upstream / Downstream Links (file contract + teammate link)

| Bot | Consumes from (teammate → file) | Hands off to (teammate → file) | Routine(s) (skill, `enabled: false` until tested) |
|---|---|---|---|
| `<bot-name>` | `<upstream-bot → ./x-growth-workspace/path>` or none | `<downstream-bot → ./x-growth-workspace/path>` or none | `<routine-name>` (`<skill-name>`) |

Typical chain (Full Team):
- `intel-scout` writes `intel/YYYY-MM-DD-intel.md` and `intel/YYYY-MM-DD-teardown.md` → `content-studio`, `engagement-strategist`, and `growth-ops-auditor` read them.
- `content-studio` writes `drafts/YYYY-MM-DD-drafts.md`, `repurposed/YYYY-MM-DD-<slug>.md`, `campaigns/YYYY-MM-DD-<slug>.md`, and `funnel/conversion-funnel.md` → `quality-reviewer` reviews them into `drafts/YYYY-MM-DD-review.md`; `engagement-strategist` reads campaigns and the funnel.
- `engagement-strategist` writes `engagement/` and `funnel/YYYY-MM-DD-plugs.md` → `quality-reviewer`.
- `growth-ops-auditor` reads `ops-log.md`, `analytics/`, `drafts/YYYY-MM-DD-sent-vs-draft.md`, `repurposed/`, `campaigns/`, `funnel/`, and teardowns → writes `audits/YYYY-MM-DD-weekly-audit.md` with Evergreen winners → `content-studio` (`x-content-repurposer`).
- Add-ons: `quote-radar` writes `intel/YYYY-MM-DD-quote-radar.md` → `content-studio` / `quality-reviewer`; `visual-producer` reads `Visual needed:` requests and writes `visuals/` → `content-studio` and `quality-reviewer`.
- In `Solo`, the one bot owns every file and no links are needed.

## Shared team rules
- **Draft-only under Always Ask:** zero auto-posting, auto-replying, or auto-DMing.
- **No proxy approval:** another bot's "yes" never counts as user approval; approvals never carry across chats.
- **Single X-read gatekeeper:** only the gatekeeper runs X reads; `quote-radar` (if enabled) reads only its Lists inside the recorded budget; all other bots read `intel/` files or ask the gatekeeper.
- **Permanent roles vs group chats:** use permanent bots for recurring work; use a temporary group chat only for short campaigns.
- **Teammate links:** each bot's instructions name its upstream and downstream teammates (by roster name/ID) and the exact files they hand off; downstream bots read upstream files instead of re-reading X, and a handoff message never counts as approval.
- **Routines:** start switched off (`enabled: false`), test on a second fresh input before enabling, watch for 3 runs, stay quiet on no-change, and report failed sources instead of reusing stale data.
