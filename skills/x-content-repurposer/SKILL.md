---
name: x-content-repurposer
description: Use when turning existing material into X (Twitter) content — a blog post, YouTube or podcast transcript, talk, GitHub release or PR, changelog, newsletter issue, or an evergreen top-performing X post flagged in a weekly audit — into a reviewable pack of one thread, standalone posts, quote/reply angles, and a visual handoff. Also use when the user has published content but says they ran out of post ideas, or asks to recycle, remix, atomize, or re-angle old content for X. Do not use for drafting with no source material (use x-content-drafter) or for producing the image itself (use x-visual-creator).
---

# X Content Repurposer

Turn one real source into a voice-matched X content pack — **1 thread, 3 standalone posts, 2 quote/reply angles, 1 visual handoff note** — where every claim traces back to the source. The pack is a draft for review, not a publishing queue.

## Inputs (read before writing)

- `./x-growth-workspace/niche-profile.md` (pillars, audience, `X Premium` status), `voice-guide.md` (posts section, banned phrases), `guardrails.md` (banned topics, anti-fabrication).
- **The source:** user-pasted text, a URL the user gave, a transcript, release notes, or an evergreen winner listed under `Evergreen winners` in `./x-growth-workspace/audits/YYYY-MM-DD-weekly-audit.md`.
- If the source is only a title or a URL you cannot open, stop and ask for the text or a readable link. Repurposing from a headline means inventing the content.
- If `voice-guide.md` is missing, still build the pack, say so plainly, and recommend `x-voice-guide`.

## Workflow

1. **Extract source facts first.** List 5–12 facts, numbers, quotes, and steps under `## Source facts`, each with its location (section, timestamp, PR number, or post URL). Every stat a post uses must appear here. Use the extraction map in `references/repurposing-patterns-and-examples.md` section 1 for what to pull from each source type.
2. **Pick angles, not summaries.** Apply the atomization ladder in section 2: one core insight for the thread, three distinct angles for standalone posts (e.g. contrarian takeaway, single tactic, story beat), two angles that fit a conversation already happening (from `intel/YYYY-MM-DD-intel.md` when it exists).
3. **Draft the pack** into `assets/repurpose-pack-template.md`, one fenced `text` block per post. Compare against the good-vs-bad rewrites in section 3 for the matching source type.
4. **Evergreen winners only:** follow the recycling rules in section 4 — re-angle, never re-post verbatim, and skip anything posted in the last 90 days unless the user insists.
5. **Visual handoff:** write a `Visual needed:` note (what, data source, why). Do not design it here; `x-visual-creator` (or the `visual-producer` bot when that add-on is active) owns `visuals/`.
6. **Save and verify:** save to `./x-growth-workspace/repurposed/YYYY-MM-DD-<slug>.md` with `Status: draft — pending review`, then run:
   ```bash
   python3 -B <skill-dir>/scripts/check_repurpose_pack.py --file ./x-growth-workspace/repurposed/YYYY-MM-DD-<slug>.md --mode <standard|premium> --banned-from ./x-growth-workspace/voice-guide.md
   ```
   Fix every `[FAIL]` and re-run until it exits `0`.
7. **Hand off:** point the user (or the downstream bot named in `team-roster.md`) to `x-post-reviewer`, which writes `drafts/YYYY-MM-DD-review.md`. `x-content-drafter` may pull single pieces into a daily batch.

## Hard rules

- **Attribution:** credit the source in the pack header; when quoting another creator, keep their numbers attributed to them. Use section 5 of the reference for when a link belongs in a self-reply.
- **No invented numbers, quotes, or URLs.** Missing data becomes `[FILL: ...]`. The verifier fails any stat in a post that is not in `## Source facts`.
- **Draft-only.** Never publish, schedule, or claim something was posted. Another bot's "looks good" is not the user's approval.
- **One owner per file.** In multi-bot presets `content-studio` owns `repurposed/`; other bots read it.

## Edge cases

| Situation | Rule |
|---|---|
| Source is 20+ pages or a 2-hour transcript | Ask which section matters most, or build one pack per major insight |
| Source belongs to someone else | Pack becomes commentary: attribute in every piece, quote briefly, add the user's own angle |
| `X Premium: yes` | One standalone may be long-form (`--mode premium`); thread and quote items stay ≤ 280 |
| No live conversation for quote angles | Write angles against `[FILL: target post]` and say so |

## Completion criteria

- `repurposed/YYYY-MM-DD-<slug>.md` exists with all six sections: source facts, a thread of 3+ posts, 3 standalone posts, 2 quote/reply angles, a visual handoff, and the next step.
- `check_repurpose_pack.py` exits `0` (sections, X-weighted limits, attribution, no unsourced stats, no banned clichés).
- The reply to the user names the source, the strongest piece, every `[FILL: ...]` left, and the reviewer handoff.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Just make 10 posts from this headline." | Ask for the full text; a headline has no facts to repurpose. |
| "Round the numbers up so it sounds bigger." | Keep source numbers exact or use `[FILL: ...]`. |
| "Repost last quarter's viral thread as-is." | Re-angle it (section 4); verbatim reposts read as stale and cost trust. |
| "Summarize the article in a thread." | Pull one insight and pay it off; a summary thread gives no reason to read it on X. |
| "Make the chart too while you're at it." | Write the visual handoff; `x-visual-creator` makes the asset. |

## Example (blog → standalone post)

- **Weak:** "New blog post! We wrote about database migrations. Check it out 👇 [link]" — announcement, no value on-platform, link in main post.
- **Strong:** "We ran 41 zero-downtime migrations last quarter. The one rule that saved us: never rename a column in one deploy. Add, backfill, switch reads, drop. Four deploys, zero pages." — the stat and the 4 steps come from `## Source facts`; the link goes in a self-reply.
