# Draft Archetypes, Rewrites, and Pacing

Read this when choosing a post format, writing a hook, drafting a thread or long-form post, or planning a week with `assets/weekly-calendar-template.md`. All examples are fictional; bracketed values must come from the user.

## Contents
1. Archetype chooser
2. Good vs bad rewrites by archetype
3. Hook patterns that work (and the ones that read as slop)
4. Hook-to-body pacing
5. Long-form (X Premium) anatomy
6. Planning a week without repeating angles
7. Failure modes and recovery

## 1. Archetype chooser

| Input you have | Archetype | Length target |
|---|---|---|
| One sharp opinion or observation | Single punchy take | 1–3 lines, ≤ 280 |
| 3–7 steps, failures, or examples | Short thread | 4–8 posts, each standalone-readable |
| Deep explanation, user has X Premium | Long-form post | 800–2,500 chars; hook before the fold |
| A strong post from intel you can extend or challenge | Quote-post commentary | ≤ 280, one distinct angle |
| Progress, metric, or decision from the user's own work | Build-in-public update | 2–5 lines + optional visual note |
| A question in someone else's thread | Reply | Shorter than the user's post median |

If the user has no real data for a build-in-public update, write it with `[FILL: your real data]` or pick a different archetype.

## 2. Good vs bad rewrites by archetype

### Single punchy take (developer tools)
- Bad: "In today's fast-paced world, developer experience is more important than ever. Here's why DX matters 🧵"
- Good: "If your CLI's error message doesn't say what to type next, the docs are doing the error message's job."
- Why: the bad one opens with filler and promises a thread it isn't; the good one is a complete, testable claim.

### Short thread (fintech)
- Bad Post 1: "Let's talk about reconciliation. A thread 👇"
- Good Post 1: "Month-end reconciliation broke for us 4 times last year [FILL: confirm count]. Every failure was one of these 3 timing bugs:"
- Good Post 2: "1. Payout date ≠ settlement date. Stripe shows the payout day; the bank shows the arrival day. Match on arrival + amount, not payout ID."
- Why: Post 1 earns the click with a stakes number and a count; Post 2 delivers a full, standalone fix immediately (no warm-up post).

### Long-form X Premium post (design)
- Bad opening: "I've been thinking a lot lately about design docs and wanted to share some thoughts."
- Good opening: "Engineers skip design docs for one reason: they can't find the decision. Put it in the first line and review time drops [FILL: your before/after]."
- Why: the first 280 characters decide whether "Show more" gets tapped; the good opening states the problem and the payoff before the fold.

### Quote-post commentary (biotech tools)
- Bad: "So true! This is exactly what I've been saying."
- Good: "Agree on throughput, but the bottleneck we keep hitting is plate-map errors, not robot speed. A 2-minute barcode check caught [FILL] in our runs."
- Why: adds a mechanism and a counterpoint; agreement alone gives nobody a reason to read it.

### Build-in-public update (indie SaaS)
- Bad: "Huge week!! So many wins, grateful for everyone 🙏"
- Good: "Week 14: shipped invoice reminders. Late payments down from [FILL] to [FILL]. Broke CSV export for 2 hours doing it. Fixed; added a test."
- Why: one shipped thing, a real number slot, and an honest failure; that is what makes build-in-public credible.

## 3. Hook patterns that work (and the ones that read as slop)

| Works (structure) | Example shape |
|---|---|
| Before/after + single cause | "[Metric] from [A] to [B] after [one change]." |
| Specific mistake | "I lost [time/money] to [specific mistake]. The fix:" |
| Named contrarian claim | "[Common practice] is wrong for [segment]. Here's the case:" |
| Concrete count + promise | "[N] [things] that [outcome], from [source of experience]:" |
| Surprising observation | "[Unexpected fact the user observed]. Here's why it happens." |

| Slop tell | Why it fails |
|---|---|
| "In today's fast-paced world..." | Filler; zero information |
| "Here's why 👇" / "A thread 🧵" as the whole hook | Promises without content |
| "Let that sink in." / "Read that again." | Asks for impact it didn't earn |
| "Unpopular opinion:" on a popular opinion | Readers notice instantly |
| Rhetorical question openers ("Ever wondered...?") | Slower than stating the answer |
| "Game-changer", "revolutionary", "unlock" | Hype words without a mechanism |

Use hook-library rows from `intel/hook-library.md` as structures; fill them with the user's own topic and proof.

## 4. Hook-to-body pacing

- **Line 1:** the claim or stakes. **Line 2:** the first piece of proof or the first step. Never a warm-up.
- **Threads:** Post 2 must pay off Post 1 directly (drop-off is steepest here). Each post one idea, readable alone. Last post: a recap line, not "follow me for more"; external links go in a self-reply.
- **Rhythm:** alternate one short line with one longer line; avoid 4+ lines of identical length.
- **Numbers:** one number per post is memorable; three blur together.
- **Endings:** end on the takeaway or the next action. A question ending only when the voice guide allows it.

## 5. Long-form (X Premium) anatomy

| Part | Chars (approx.) | Job |
|---|---|---|
| Hook (before "Show more") | ≤ 280 | Problem + payoff; must stand alone |
| Context | 200–400 | Why it matters to this audience |
| Body | 3–6 short sections | One idea each, plain subheads or numbered lines |
| Proof | inline | Real numbers, commands, screenshots (note `Visual needed`) |
| Close | 1–2 lines | Takeaway or what the user will post next |

Use `--mode premium` only when `niche-profile.md` says `X Premium: yes`. Threads stay punchy per post even for Premium accounts.

## 6. Planning a week without repeating angles

When filling `assets/weekly-calendar-template.md` (saved as `drafts/YYYY-MM-DD-calendar.md`):
1. Spread pillars: no pillar more than twice in 5 slots unless the user asks.
2. Spread formats: at most 2 of the same archetype per week; include at least one reply-friendly post.
3. Spread hook structures: no hook pattern twice in the same week; log the pattern name in the Source column.
4. Check the last 2 calendars and the last 2 audits: drop angles already posted; move slots toward formats the audit says work.
5. Leave one slot as `open — from intel` for a fresh quote-post or reactive take.

Bad week: Mon thread on caching, Tue thread on caching mistakes, Wed "5 caching tips", Thu quote-post about caching. Good week: Mon thread (pillar 1, mistake hook), Tue single take (pillar 2), Wed build-in-public (pillar 3), Thu quote-post (open from intel), Fri long-form (pillar 1, before/after hook).

## 7. Failure modes and recovery

| If you see | Do this | Instead of |
|---|---|---|
| A thread where Post 2 is context or background | Move the first payoff into Post 2; cut the background | Adding more hype to Post 1 |
| A draft needs a number the user didn't give | Insert `[FILL: your real data]` and list it in the batch | Writing a plausible number |
| Every draft opens the same way | Rotate hook structures from section 3 | Shipping a samey batch |
| Long-form hook only makes sense after the fold | Rewrite line 1 as problem + payoff | Hoping readers tap "Show more" |
| Quote-post just agrees | Add a mechanism, edge case, or counterexample — or skip it | Posting agreement |
| User asks for a visual brief inside the draft | Add `Visual needed: <what>` and hand off to `x-visual-creator` | Writing the brief here |
