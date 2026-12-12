# Voice Extraction — Worked Examples

Read this when building a new `voice-guide.md` (from samples or from a cold-start interview) or when a draft guide feels generic. Every rule you write must be checkable against a draft by a reviewer who has never met the user.

## Contents
1. Branch router
2. The fingerprint: what to measure
3. Worked example A — five real posts (developer tools)
4. Worked example B — cold-start interview (biotech researcher, zero posts)
5. Good vs bad voice rules
6. Inferring Replies and DMs without samples
7. Failure modes and recovery

## 1. Branch router

| Situation on disk / in chat | Branch | Confidence ceiling | First output |
|---|---|---|---|
| 15+ X posts in `voice-samples.md` or via X read | Extract from posts (Example A) | `high` | Draft guide, `Status: pending-review` |
| 5–14 posts, or posts + emails/notes | Extract from posts, fill gaps from mixed writing | `medium — calibrate via dry run` | Draft guide + dry-run offer |
| 2–4 posts, user wants a seed now | Cold-start interview + the few posts (Example B) | `low (seed)` | Seed guide, no drafts until confirmed |
| 0 posts, no X access, no pasted writing | Ask for writing first; interview only if they truly have none | `low (seed)` | Ask, then seed |
| Guide exists, user edits drafts | Diff calibration | unchanged | See `references/calibration-and-drift.md` |
| Guide exists, user says "refresh" or pivots | Backup + re-extract | recomputed | See `references/calibration-and-drift.md` |

## 2. The fingerprint: what to measure

Measure each dimension across all samples and write the rule as a number or a closed list. Count, don't vibe.

| Dimension | How to measure | Rule format | Example rule |
|---|---|---|---|
| Opening move | Classify the first sentence of each post | Ranked list with counts | "Opens with a concrete observation (6/9) or a number (2/9). Never opens with a question." |
| Sentence length | Words per sentence, median and max | Median + ceiling | "Median 9 words, max 22. One idea per sentence." |
| Casing | Sentence case vs lowercase vs Title Case | Closed choice | "Sentence case. Product names keep official casing." |
| Line breaks | Breaks per post | Range | "1–3 line breaks per post; no single-word lines." |
| Punctuation | Count `!`, `?`, em dashes, ellipses, colons | Per-mark rule | "0 exclamation marks in 20 posts → none. Colons used for setups (5/20)." |
| Emoji / hashtags | Count per post | Numeric cap | "0 emojis, 0 hashtags observed → none." |
| Stance | Hedged vs declarative claims | Ratio + example verbs | "Declarative; hedges only on forecasts ('probably', 'my bet')." |
| Proof style | What backs claims: numbers, code, screenshots, stories | Ranked list | "Backs claims with a command, a diff, or a log line." |
| Vocabulary | Recurring words, jargon level, words never used | Use / avoid lists | "Uses 'ship', 'flaky', 'p95'. Never 'leverage', 'game-changer'." |
| Closings | Last line of each post | Ranked list | "Ends on the takeaway, not a CTA (8/9). No 'thoughts?'" |

Record counts in the guide where they matter (`Signature patterns observed`). A reviewer can enforce "max 22 words per sentence"; nobody can enforce "punchy".

## 3. Worked example A — five real posts (developer tools)

Raw samples (fictional user `@lena_builds`, CLI tooling niche):

```text
1. Spent two hours on a flaky test. It was a timezone. It is always a timezone.
2. Shipped --dry-run for the migrate command. Prints the SQL, touches nothing. Should have been v1.
3. Hot take: most CLIs don't need a config file. Flags + env vars cover 90% of my use. Config is for teams.
4. p95 on cold start went from 1.8s to 420ms. One change: lazy-load the plugin registry.
5. If your error message doesn't say what to type next, it's not done.
```

Extraction notes (what the agent works out first; not copied into the guide):
- Openings: observation (1, 2, 4), opinion label "Hot take:" (3), conditional rule (5). 0 questions.
- Sentence length: median 7 words, max 14. Fragments allowed ("Should have been v1.").
- Punctuation: 0 `!`, 0 emojis, 0 hashtags, colon after a label (1/5), periods everywhere.
- Proof: a flag name, a latency number, a concrete cause. Numbers are the user's own.
- Post 3: "90% of my use" is a personal estimate, scoped to "my". Keep that scoping habit.

Resulting `## Core Voice & Mechanics` (excerpt):

```text
- Tone & stance: Dry, declarative, slightly wry. Opinions labeled ("Hot take:") or stated as rules.
- Casing & sentence length: Sentence case. Median 7 words, max ~15. Fragments allowed.
- Punctuation: No exclamation marks. Periods end almost every line. Colon only after a label.
- Emojis: None. Hashtags: none.
- Signature patterns observed: Problem → cause → wry closer ("It is always a timezone."); before/after numbers with one named change; one-line rules about craft.
- Words, clichés, and habits to avoid: game-changer, excited to announce, thread 🧵, here's why, let that sink in, rhetorical questions as openers.
```

Why this works: every line is countable, the avoid list comes from contrast with the samples (none of these appear), and the signature patterns are structures a drafter can reuse on new topics. Five posts caps this at `medium — calibrate via dry run`.

## 4. Worked example B — cold-start interview (biotech researcher, zero posts)

Situation: user runs a lab-automation consultancy, has never posted, pastes two client emails and a conference abstract. Ask one question per turn and quote their answer back as evidence.

| # | Question | What it unlocks |
|---|---|---|
| 1 | "Paste one paragraph you wrote that you're proud of — any context." | Real cadence and vocabulary |
| 2 | "Pick one: 'Here's what we found' or 'We found something odd'. Which sounds like you?" | Declarative vs narrative opening |
| 3 | "Would you ever write 'this is wrong' about a published method, or 'this may not generalize'?" | Stance and hedging |
| 4 | "Emojis or exclamation marks in professional writing: never, rarely, or often?" | Mechanics default |
| 5 | "Name two writers whose tone you'd borrow, and one you'd never sound like." | Contrast anchors (tone only, never copy text) |

Seed guide header for this case:

```text
- Confidence: low (seed)
- Samples used: 2 client emails + 1 abstract (./x-growth-workspace/voice-samples.md) + interview answers YYYY-MM-DD
- Context: Replies [INFERRED — confirm]
- Context: DMs [INFERRED — confirm]
```

Rules derived from the emails (example): "Leads with the result, then the caveat in the next sentence"; "Uses 'we' for lab work, 'I' for opinions"; "Hedges on biology ('in our hands'), never on process". Mark every rule that came only from the interview, not from writing, with `[INFERRED — confirm]`.

## 5. Good vs bad voice rules

| Bad rule (unenforceable) | Why it fails | Good rule (enforceable) |
|---|---|---|
| "Authentic, engaging, and relatable." | Every account claims this; changes nothing in a draft | "First person singular; one concrete detail (number, tool, file, place) per post." |
| "Conversational tone." | A reviewer can't fail a draft on it | "Contractions always (it's, don't). No sentence over 20 words." |
| "Use emojis sparingly." | Invents a habit not in the samples | "0 emojis in 18 samples → none unless the user adds one." |
| "End with a question to boost engagement." | Generic growth advice, not voice | "Ends on the takeaway line; questions only in replies (3/4 reply samples)." |
| "Be bold and contrarian." | Licenses fake hot takes | "Labels opinions explicitly ('My take:'); disagreement names the specific claim." |
| "Professional but fun." | Contradictory, no threshold | "No jokes in posts about client results; one wry closer allowed on build updates." |

Test for any rule: could two reviewers disagree on whether a draft breaks it? If yes, rewrite it as a count, a closed list, or a named structure.

## 6. Inferring Replies and DMs without samples

| Context | Default inference (always tagged `[INFERRED — confirm]`) |
|---|---|
| Replies | Shorter than posts (about half the post median), same mechanics, adds one nuance or question, no self-promotion links |
| DMs | Warmer than replies, references the specific public exchange, one question, no pitch or link in the first message |

Never upgrade an inferred context to confirmed because the Posts context was confirmed. Clear the tag only for contexts the user explicitly approved.

## 7. Failure modes and recovery

| If you see | Do this | Instead of |
|---|---|---|
| Guide reads like a brand deck (adjectives, no counts) | Re-measure with the table in section 2 and rewrite each line as a count or list | Adding more adjectives |
| Avoid list holds only stock AI clichés | Add the user's own near-misses plus clichés absent from the samples | Copying a stock banned list unchanged |
| Samples mix the user's posts with reposts or ghostwritten copy | Ask which items are theirs; drop the rest from `voice-samples.md` | Averaging two voices |
| A rule is based on one sample | Mark it "observed 1/N — confirm" or drop it | Treating it as a signature |
| User says "make me sound more viral" | Keep extracted mechanics; propose hook structures in drafts, not a new voice | Rewriting the guide toward generic hype |
| Samples contain client names or private data | Keep them out of the example lines in `voice-guide.md` | Quoting them as "example patterns" |
