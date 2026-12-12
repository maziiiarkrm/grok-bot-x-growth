# Preset Scenarios, Routine Testing, and Multi-Bot Failure Modes

Read this when choosing a preset, writing routines into `team-setup-plan.md`, testing a routine before enabling it, deciding whether to add `coordinator`, or debugging a multi-bot setup.

## Contents
1. Preset selection scenarios
2. Preset decision table
3. Routine design rules
4. Routine-testing walkthrough
5. Coordinator gate checklist
6. Multi-agent failure modes
7. Grok Bot setup caveats
8. Plan and roster: good vs bad lines
9. Upgrade and downgrade paths
10. Opt-in add-ons: quote-radar and visual-producer

## 1. Preset selection scenarios

| Scenario (fictional) | Preset | Reasoning |
|---|---|---|
| Solo designer, 3 posts/week, 1 h/week, wants simple | **Solo** | One bot running skills on demand; nothing to coordinate |
| Indie SaaS founder posting daily, wants intel each morning and a reviewer pass | **Standard** | Separates reading (`intel-scout`), writing (`content-studio`), and reviewing (`quality-reviewer`) |
| Devtools startup account, daily posts + reply batches + weekly analytics | **Full Team** | Engagement and audits each have enough recurring work for a dedicated bot |
| Consultant who posts in bursts around launches | **Solo** + a time-boxed group chat for the launch | Permanent roles for ongoing work; group chat only for short campaigns |
| User asks for Full Team on day 1 with 30 min/week | **Solo** (recommend) | More bots than work creates overlap and idle routines; revisit after 2 weekly audits |

## 2. Preset decision table

| Question | Solo | Standard | Full Team |
|---|---|---|---|
| Posts per week | < 5 | 5–14 | 10+ plus daily replies |
| Weekly time budget | < 2 h | 2–5 h | 5 h+ |
| Wants daily intel routine | Optional | Yes | Yes |
| Wants dedicated reply batches | Rarely | Handled by `content-studio` | `engagement-strategist` |
| Wants weekly audit | Manual | `quality-reviewer` | `growth-ops-auditor` |

When answers split across columns, choose the smaller preset; scaling up later is cheap, cleaning overlap is not.

## 3. Routine design rules

- One narrow routine per source and job; name the skill in the prompt ("Run `x-niche-intel-scanner` on pillar queries ...").
- Starts `enabled: false`. Enable only after Test passes on a 2nd fresh input; watch the first 3 runs.
- Quiet on no-change; report failed sources instead of reusing stale data.
- Only `intel-scout` (or the Solo bot) schedules X reads; other bots read `intel/` files.
- Every output routine writes drafts only; nothing posts.

Good routine line:

```text
- morning-intel (intel-scout, runs x-niche-intel-scanner, trigger: weekdays 08:00 <TZ>, 2 pillar queries) — Status: switched off (enabled: false); enable after Test passes on a 2nd fresh input; watch 3 runs; quiet on no new posts; reports failed sources.
```

Bad routine line: "Scan X every 15 min for anything about AI and post the best one." (broad, high-frequency, auto-posts, no skill named).

## 4. Routine-testing walkthrough

1. **Test 1 (first input):** run the skill manually on today's real input; confirm it writes the right file with the right status.
2. **Fix** anything the verifier or the user flags.
3. **Test 2 (fresh input):** run again on a different day's input or a different pillar — not a re-run of Test 1. Check dedup (`seen-ids.md`), append behavior, and quiet-on-no-change.
4. **Enable** only after Test 2 passes and the user confirms that routine.
5. **Watch 3 runs:** check output, timing, and errors; pause on any 429 or wrong-file write.
6. **Record** the routine in `team-roster.md` and later in `ops-log.md`.

Test 2 failure examples: digest repeats yesterday's posts (dedup not committed) → fix the `--commit` step; routine messages "nothing new" every morning → make it quiet on no-change.

## 5. Coordinator gate checklist

Add `coordinator` only when all are true:
- [ ] The specialist chain (intel → draft → review, plus engagement/audit in Full Team) completed 2 clean runs end to end.
- [ ] No overlapping writes or proxy approvals occurred in those runs.
- [ ] The user explicitly asks for a coordinator.
- [ ] The coordinator's prompt keeps every specialist approval stop and never counts another bot's "yes" as approval.

## 6. Multi-agent failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Two bots overwrite each other's drafts | Shared write ownership | Re-map per `blueprints/presets.md` single-owner table |
| HTTP 429 from X | More than one bot reading X, or broad high-frequency queries | Route reads through `intel-scout`; narrow queries; lower frequency |
| Drafts posted without the user seeing them | Auto-post routine or proxy approval | Restore Always Ask; remove the post step |
| Reviewer "approves" and content-studio treats it as final | Proxy approval | Review status stays `ready — pending user approval` |
| Routine noise every morning | Not quiet on no-change | Make it exit silently when nothing is new |
| Coordinator added day 1, chain unstable | Gate skipped | Remove or pause it until 2 clean runs |
| Stale intel used for drafts | Failed source silently reused | Report failure; draft from user notes instead |

## 7. Grok Bot setup caveats

- Custom MCPs, scripts, and code do not carry over in Grok Bot templates; reconnect connectors and re-add API keys after importing.
- Bots share one computer and its logins; keep connector scopes minimal and turn off write/admin tools on read-only connectors.
- Template links are public unless restricted; scrub keys, internal URLs, and private data first.
- A pasted secret in chat: refuse to save it anywhere and recommend rotating it.

## 8. Plan and roster: good vs bad lines

| Bad | Good |
|---|---|
| "content-studio — does content" | "`content-studio` — x-content-drafter, x-voice-guide, x-profile-positioning, x-visual-creator / Sole writes: `drafts/YYYY-MM-DD-drafts.md`, `drafts/YYYY-MM-DD-calendar.md`, `voice-guide.md`, `visuals/` / Approval stop: Always Ask" |
| "All bots can read X" | "Sole X-Read Gatekeeper: intel-scout" |
| "Routines: daily intel (on)" | "morning-intel — switched off (`enabled: false`) until Test passes on a 2nd fresh input" |


## 9. Upgrade and downgrade paths

| Move | When | Steps |
|---|---|---|
| Solo → Standard | Posting daily for 2+ weeks and intel/review steps get skipped | Create `intel-scout` first, move `intel/` ownership to it, then `quality-reviewer`; update `team-roster.md` |
| Standard → Full Team | Reply batches or audits are consistently late | Add `engagement-strategist` or `growth-ops-auditor` one at a time; move `engagement/` or `audits/` ownership |
| Any → smaller | Weekly audit shows idle bots or overlap | Pause routines first, merge roles back as skills, update the roster |

## 10. Opt-in add-ons: quote-radar and visual-producer

| Scenario (fictional) | Decision | Reasoning |
|---|---|---|
| Crypto analyst, Full Team, curates a 40-account "on-chain researchers" List, quote-posts daily | Add `quote-radar` | Dedicated List feed; `intel-scout` keeps broad scans; budget e.g. 1 List × 2 reads/day recorded in plan and roster |
| SaaS founder, Standard, no curated List, 6 posts/week | No add-on | `intel-scout`'s brief already lists quote opportunities |
| Data-viz creator, Full Team, 4 charts/week + carousels | Add `visual-producer` | Visual work slows `content-studio`; `visuals/` ownership transfers |
| Solo user wants both add-ons | Decline | Add-ons need Standard or Full Team; Solo runs `x-visual-creator` itself |
| Launch week needs a demo GIF, otherwise rare visuals | No add-on | `content-studio` runs `x-visual-creator` for the campaign |

**Good vs bad plan lines.**
- Bad: "quote-radar: scans X for good posts." — no List, no budget, overlaps `intel-scout`.
- Good: "quote-radar: reads List 'devtools-founders' only, max 2 reads/day agreed with intel-scout; writes `intel/YYYY-MM-DD-quote-radar.md`; routine `enabled: false` until Test passes on a 2nd fresh input."
- Bad: "visual-producer and content-studio share visuals/." — two writers.
- Good: "visual-producer owns `visuals/`; content-studio writes `Visual needed:` requests in drafts, repurpose packs, and campaigns."

Provision add-ons last, after the core bots they link to exist, and re-run `check_setup_plan.py` so the ownership check covers them.
