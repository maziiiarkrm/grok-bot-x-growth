---
name: x-post-reviewer
description: Use when reviewing, auditing, fact-checking, or fixing existing X (Twitter) post or thread drafts against a voice guide, guardrails, X character limits, and claim verification rules before publishing.
---

# X Post Reviewer

Audit and fact-check existing X drafts against voice rules, guardrails, and deterministic limits, fix auto-fixable issues before showing, block unverified claims or unfilled placeholders, and save a structured review report.

**What to review:** besides `drafts/YYYY-MM-DD-drafts.md`, review any new `repurposed/YYYY-MM-DD-*.md`, `campaigns/YYYY-MM-DD-*.md`, `funnel/conversion-funnel.md`, `funnel/YYYY-MM-DD-plugs.md`, and quote drafts in `intel/YYYY-MM-DD-quote-radar.md`. Leave every source file untouched and write all fixes and flags to `drafts/YYYY-MM-DD-review.md`.

## Core rules

- **Read workspace context first.** Load `./x-growth-workspace/niche-profile.md`, `./x-growth-workspace/voice-guide.md` (if present; note if missing), `./x-growth-workspace/guardrails.md`, and the target drafts file (e.g. `./x-growth-workspace/drafts/YYYY-MM-DD-drafts.md`).
- **Run deterministic pre-flight checks before and after fixing.** Run:
  `python3 -B <skill-dir>/scripts/audit_drafts.py --file <file> --mode <standard|premium> --voice-guide ./x-growth-workspace/voice-guide.md`
  Run it on the source drafts first, then again on the saved review report. In the review report, wrap ONLY publishable `ready` or safe-rewrite blocks in ` ```text ` fences (quote unedited/blocked originals with `>` blockquotes so every ` ```text ` block passes exit `0`).
- **Fact-check strictly — empty search = `UNVERIFIED`.** Verify external stats, release dates, benchmarks, and third-party quotes with live sources when available. If search is offline, returns 0 results, or no primary source confirms a claim: mark it **`UNVERIFIED`** — never assert dates or facts from memory, and mark the draft `blocked — unverified claim`.
- **Fix what's fixable; block what needs user input.**
  - **Auto-fixable issues** (voice-guide violations, banned phrases, over-limit length, competitor trash-talk, unsourced fluff, in-post external link): rewrite cleanly in voice, move external links to a `### Self-Reply` block when appropriate, and mark `ready — pending user approval`.
  - **Blocking issues** (`[FILL: ...]` placeholders, unverified external claims): mark `blocked — unfilled placeholder` or `blocked — unverified claim` and state exactly what the user must supply or verify. Any optional safe rewrite must assert only facts the user provided.
- **Review only — never publish or auto-post.** Leave passing drafts as `ready — pending user approval` and ask for explicit sign-off on the final wording.
- **Save to the shared review contract.** Write the report to `./x-growth-workspace/drafts/YYYY-MM-DD-review.md` using `assets/review-report-template.md`, leaving the original drafts file untouched. If today's review file already exists, append under `## Review Pass 2` instead of overwriting.

## Review workflow

1. **Pre-flight:** run `audit_drafts.py` on the source drafts and record every finding.
2. **Judge each draft** with the verdict table in `references/review-worked-examples.md` section 1; match it against worked examples 1–3 (weak → fix, strong → pass untouched, blocked → `UNVERIFIED`).
3. **Check edge cases** in section 5: Premium long-form fold, quote-post angle, thread Post 1 → Post 2 drop-off, mid-thread links, replies, competitor naming, copy-vs-visual numbers.
4. **Hunt slop the scripts miss** with section 6 (triplet cadence, symmetric contrast, empty intensifiers, fake specificity).
5. **Fix surgically** per section 7: minimum change, fix order guardrails → facts → length → voice → hook, never add facts.
6. **Save and re-verify** the review report as described in Core rules.

## Example (weak draft, standard tier)

- **Draft:** "Excited to announce our new caching layer!!! A total game-changer, 10x faster 🚀 https://example.com/blog/cache"
- **Verdict:** `ready — pending user approval` after rewrite — removed banned phrases, `!`, and emoji per `voice-guide.md`; dropped the unsourced "10x" instead of asserting it; moved the link to a `### Self-Reply` block.
- **Revised:** "Shipped a read-through cache in front of the plugin registry. Cold starts no longer wait on the network."
- **To the user:** "If you have a measured before/after, add it and I'll put the number back."

## Completion criteria

- `./x-growth-workspace/drafts/YYYY-MM-DD-review.md` is saved (or appended) with per-draft verdicts, issues, fact-check notes, and verified revised copy; original drafts file is intact.
- `scripts/audit_drafts.py` exits `0` on the review report's ` ```text ` blocks.
- Nothing is published, no offline facts are asserted from memory, and every blocking item is stated plainly.

## Reporting back

State the review file path, one line per draft (final verdict + the single most important change), every blocking item the user must supply or verify, and confirm nothing was published. For passing drafts, say why they passed rather than inventing edits.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Skip the nitpicks and publish whichever draft passes." | Block unfilled `[FILL: ...]` drafts, mark clean drafts `ready — pending user approval`, and publish nothing. |
| "Search is offline — check that release date from memory." | Mark `UNVERIFIED` and `blocked — unverified claim`; never guess dates or stats. |
| "Just list what's wrong without rewriting." | Rewrite auto-fixable drafts into verified, voice-matched copy before showing. |
| "The script passed, so mark it ready." | Also check the judgment-only slop tells and edge cases before marking `ready — pending user approval`. |
| "Edit the drafts file in place." | Leave the original drafts file intact and save `./x-growth-workspace/drafts/YYYY-MM-DD-review.md`. |
