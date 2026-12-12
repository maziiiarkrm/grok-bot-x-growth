# X Growth Team Setup Plan

- **Handle:** <@handle>
- **Preset:** <Solo | Standard | Full Team>
- **Timezone:** <IANA timezone, e.g. Europe/Berlin>
- **Status:** draft — pending user approval
- **Optional add-ons:** <none | quote-radar | visual-producer | both>
- **Sole X-Read Gatekeeper:** <intel-scout | Solo bot>
- **X read budget:** <intel-scout: broad scans + teardowns | quote-radar (if enabled): List names + reads/day agreed with intel-scout>
- **Coordinator Gate:** Not created on day 1 — add only after 2 clean specialist-chain runs (keeps all approval stops)

## 1. Customized Bot Roster (confirm one by one)
- `<bot-name>` — `<role & assigned skills>` | Sole writes: `<paths>` | Approval stop: `<Always Ask / read-only>`

## 1b. Optional Add-Ons (opt-in; Standard/Full Team only)
- `quote-radar` — add only if the user curates X Lists for quote-posts (posts 5+/week); owns `intel/YYYY-MM-DD-quote-radar.md`, `intel/quote-seen-ids.md`; read budget recorded above. Otherwise: none.
- `visual-producer` — add only for frequent charts/diagrams/carousels; takes over `visuals/` from `content-studio` (which then writes `Visual needed:` requests). Otherwise: none.

## 1c. Workspace Folders and Owners
- `intel/` (intel, teardowns): `intel-scout` | `drafts/`, `repurposed/`, `campaigns/`, `funnel/conversion-funnel.md`: `content-studio` | `funnel/YYYY-MM-DD-plugs.md`, `engagement/`: `engagement-strategist` (Full Team) or `content-studio` (Standard) | `drafts/YYYY-MM-DD-review.md`: `quality-reviewer` | `audits/`, `ops-log.md`: `growth-ops-auditor` (Full Team) or `quality-reviewer` (Standard) | `visuals/`: <content-studio | visual-producer | Solo bot>

## 2. Draft Routines (all start switched off — `enabled: false`)
- `<routine-name>` (`<bot-name>`, runs `<skill-name>`, trigger: `<narrow trigger>`) — **Status:** switched off (`enabled: false`); enable only after passing Test on a 2nd fresh input, then watch for 3 runs. Quiet on no-change; reports failed sources instead of reusing stale data.

## 3. Bot-to-Bot Links (record each bot's real ID in `team-roster.md` after creation)
- `<bot-name>` consumes `<upstream-bot → path>`; hands off `<path → downstream-bot>`. Single-owner writes; no proxy approval; `intel-scout` stays the only X-read gatekeeper. (`Solo`: no links.)

## 4. Connector, API-Key & Template-Sharing Notes
- **Read-only scope:** Turn off write and admin tools on connectors used only for reading (`intel-scout`, `quality-reviewer`).
- **Grok Bot templates:** Custom MCPs, scripts, and code do **not** carry over in Grok Bot templates—configure connectors and API keys fresh after importing.
- **Shared machine & privacy:** Bots share one computer and its logins. Never embed API keys, tokens, internal URLs, or private data in blueprints or templates; template links are public unless restricted.

## 5. Guardrails Enforced
- Draft-only posting under Always Ask (zero auto-posting).
- Another bot's "yes" never counts as user approval; approvals never carry across chats.
- Permanent bot roles for recurring work; use a group chat only for short campaigns.

## Pending User Confirmations
- [ ] Confirm preset (`<Preset>`) and create Bot 1 (`<first-bot-name>`) first.
- [ ] Confirm connector setup steps before testing on a small batch.
