# Calibration, Diffs, and Refresh

Read this after a guide exists: during the 5–10 draft dry run, when logging week-1 draft-vs-sent edits, and before any refresh. The goal is a guide that converges on how the user actually edits, through small approved diffs.

## Contents
1. Dry-run protocol
2. Classifying an edit
3. The "twice = rule" threshold
4. Worked example — sent-vs-draft log and proposed diff
5. Refresh and pivot workflow
6. Failure modes and recovery

## 1. Dry-run protocol

1. Pick 5–10 real topics from the pillars in `niche-profile.md` (mix at least 2 pillars and 2 formats).
2. Draft each strictly from the current guide. Label each draft with the rules it exercises (e.g., "tests: opener rule, max sentence length").
3. Ask the user to edit directly and give a one-line reason per edit ("too salesy", "I'd never say 'folks'").
4. Classify each edit (section 2). Collect; don't apply yet.
5. Propose rule changes only for patterns that meet the threshold (section 3). Wait for a yes.
6. On yes: back up, update `voice-guide.md`, and add the rule under `## Calibration Log` → `Dry-run rules learned` with the date.

## 2. Classifying an edit

| Edit type | Example (draft → user edit) | Guide action |
|---|---|---|
| Mechanics | "Excited to share!" → "Shipped:" | Tighten punctuation / opener rule |
| Vocabulary | "leverage" → "use" | Add to `Words, clichés, and habits to avoid` |
| Stance | "This might help some teams" → "This fixes cold starts" | Adjust hedging rule (only where the user has proof) |
| Structure | 3-line list → single sentence | Adjust `Structure & openings` |
| Fact correction | "2 years" → "18 months" | No voice rule; it was a content error. Flag the drafter for fabrication risk |
| Topic / strategy | Deletes a whole angle | No voice rule; note it for the owner of `niche-profile.md` or `guardrails.md` |
| One-off taste | Swaps a synonym once | Log only |

Only the first four types become voice rules. Fact and topic edits go to the right owner instead of polluting the guide.

## 3. The "twice = rule" threshold

- Same edit type, same direction, in 2+ different drafts → propose a standing rule.
- Same edit once → log it in the day's `sent-vs-draft` file; do not propose.
- Edit contradicts an existing confirmed rule twice → propose replacing that rule (quote old and new side by side).
- The proposal is a diff; the user's yes is the commit. Nothing is auto-applied.

## 4. Worked example — sent-vs-draft log and proposed diff

Context: fictional indie SaaS founder (`@ops_kofi`, invoicing tool), week 1. The user posted edited versions of three drafts.

Save to `./x-growth-workspace/drafts/YYYY-MM-DD-sent-vs-draft.md` (append if the file exists):

```text
# Sent vs Draft — YYYY-MM-DD

## Pair 1 — Draft 3 (drafts/YYYY-MM-DD-drafts.md)
- Draft: "Big news: invoices now auto-remind clients after 7 days. Game-changer for cash flow."
- Sent:  "Invoices now nudge clients after 7 days. Late payments were 31% of my support tickets [user-provided]."
- Edits: removed hype opener ("Big news:"); removed "game-changer"; added a user-supplied proof number.
- Types: mechanics (opener), vocabulary, structure (proof after claim)

## Pair 2 — Draft 5
- Draft: "Have you ever wondered why freelancers get paid late?"
- Sent:  "Freelancers get paid late because the invoice asks nicely once and then goes silent."
- Edits: question opener → declarative cause.
- Types: mechanics (opener)

## Pair 3 — Draft 6
- Draft: "Super grateful for the feedback, folks!"
- Sent:  "Thanks for the feedback. Two fixes ship Friday."
- Edits: removed "Super", "folks", "!"; added a concrete next step.
- Types: vocabulary, mechanics

## Recurring patterns (2+ pairs)
- Question/hype openers replaced by declarative statements (Pairs 1, 2)
- Hype vocabulary removed: game-changer, super, folks (Pairs 1, 3)

## Proposed voice-guide.md diff (awaiting user yes)
- Structure & openings: + "Open with a declarative claim or result. No question or 'Big news' openers."
- Words, clichés, and habits to avoid: + game-changer, super, folks
- Closings / CTAs: + "When thanking, add one concrete next step."
```

Why this works: each pair cites its source draft, each pattern cites at least two pairs, the number the user added is marked user-provided (a drafter must never invent it), and the diff is quoted but not applied. `x-growth-audit` can later count these patterns for drift.

## 5. Refresh and pivot workflow

| Trigger | Action |
|---|---|
| "Refresh voice", `Last refreshed` > 30 days, or the audit flags drift | Back up to `./x-growth-workspace/backups/YYYY-MM-DD/voice-guide.md`, re-measure with recent samples, write `Status: pending-review` |
| Niche pivot (new audience, same person) | Keep mechanics; re-check vocabulary and proof style against new samples; ask before dropping old signature patterns |
| New context (starts doing DMs or replies at volume) | Add samples; clear `[INFERRED — confirm]` only after the user confirms that context |
| User hand-edited `voice-guide.md` directly | Treat their edits as confirmed; never "fix" them back |

What-changed summary format (show only the diff):

```text
Voice guide refreshed (backup: backups/YYYY-MM-DD/voice-guide.md)
+ Added: "No question openers" (from 2 sent-vs-draft pairs)
~ Changed: max sentence length 22 → 18 words (recent median dropped)
- Removed: "Hot take:" label (0/15 recent posts)
Status: pending-review. Drafting bots re-read voice-guide.md once you confirm.
```

## 6. Failure modes and recovery

| If you see | Do this | Instead of |
|---|---|---|
| Guide grows past ~60 lines of rules after calibration | Merge overlapping rules; propose deleting rules no draft exercised in 30 days | Appending forever |
| A rule from a single edit got added | Move it back to the log and restore the backed-up line | Keeping a sample-of-one rule |
| The user's edits contradict each other across days | Ask which version is the default and whether context (post vs reply) explains it | Picking one silently |
| Fact corrections logged as voice drift | Reclassify as content errors; tell the drafter to use `[FILL: ...]` | Adding "be accurate" to the guide |
| No sent versions available (user posts from a phone) | Ask the user to paste the final text of 3 posts once a week | Assuming drafts went out unchanged |
