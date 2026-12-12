# Repurposing Patterns and Worked Examples

Read this while extracting facts, choosing angles, or checking a pack before saving. All examples are fictional.

## Contents
1. Source-type extraction map
2. The atomization ladder (one source → seven pieces)
3. Worked examples: good vs bad, by source type
4. Evergreen recycling rules
5. Attribution, links, and fact rules
6. Failure modes
7. Handoff checklist
8. Weekly repurposing rhythm

## 1. Source-type extraction map

| Source | Pull these facts | Usually becomes | Watch out for |
|---|---|---|---|
| Blog post / essay | Thesis, the 1–3 numbers, the step list, the counterintuitive line | Thread (steps), contrarian standalone | Intro fluff; the real insight is often in paragraph 6 |
| Video / podcast transcript | Timestamps of the sharpest 2–3 claims, a story beat, a guest quote | Quote card handoff, story post, reply angle | Speaker attribution; spoken numbers misheard by transcription |
| Talk / slides | The one diagram, the before/after, the closing ask | Visual handoff + thread | Slides without speaker notes lose the "why" |
| GitHub release / PR | What changed, why, a benchmark if the PR includes one, a breaking change | Build-in-public post, short thread, reply under related issue chatter | Internal jargon; benchmarks without method |
| Newsletter issue | The main argument, any original data, reader question | Long-form post (Premium) or thread | Paywalled facts the user may not want public |
| Evergreen X post (from audit) | Why it won (format, hook, pillar), the replies it drew | Re-angled sequel, follow-up thread, FAQ reply | Re-posting verbatim; outdated numbers |

## 2. The atomization ladder (one source → seven pieces)

1. **Core insight → thread (3–7 posts).** Post 1 names the payoff; post 2 starts paying it off.
2. **Contrarian takeaway → standalone A.** "Most people do X. The source shows Y."
3. **Single tactic → standalone B.** One step, concrete enough to try today.
4. **Story or before/after → standalone C.** A moment, a mistake, a result.
5. **Mechanism → quote angle 1.** Attach to a live conversation that misses the "why".
6. **One fact → reply angle 2.** Answers a question people are already asking.
7. **Visual → handoff note.** The thing that is clearer as a chart, diagram, or card.

If two pieces share an angle, drop one. Seven variations of one sentence is spam, not repurposing.

## 3. Worked examples: good vs bad, by source type

**Blog → thread (devtools).** Source: a post on cutting CI time from 22 to 9 minutes.
- Bad 1/N: "We wrote a blog post about CI. Here's a summary 🧵" — promises a summary, no hook.
- Good 1/N: "Our CI went from 22 minutes to 9. No new hardware. Three changes, in order of impact:" — both numbers are in Source facts; 2/N delivers change #1.

**Podcast → standalone (fitness coaching).** Source: episode where a coach explains why clients quit in week 3.
- Bad: "Great episode on motivation! Consistency is key 💪" — generic, no source fact.
- Good: "Clients rarely quit in week 1. They quit in week 3, when the novelty is gone and results aren't visible yet. So we schedule the first progress photo for day 18." — "week 3" and "day 18" come from the 14:20 timestamp.

**GitHub release → build-in-public (open-source maintainer).** Source: v2.0 notes, cold start down from 1.8s to 0.4s.
- Bad: "v2.0 is out and it's a game-changer! Massive performance gains 🚀" — banned cliché, vague claim.
- Good: "v2.0 is out. Cold start went from 1.8s to 0.4s, mostly from lazy-loading the plugin registry. Breaking change: config files move to TOML. Migration guide in the reply." — numbers and breaking change from the notes; link in self-reply.

**Newsletter → long-form post (personal finance, X Premium).** Source: issue on emergency-fund sizing.
- Bad: a 2,000-character wall that restates the newsletter intro and ends with "subscribe!".
- Good: a first 280 characters that stand alone ("The 3–6 months rule is the wrong frame for freelancers. Size it by your longest dry spell instead."), then the method, then a soft CTA in a self-reply.

**Evergreen X post → sequel (creator economy).** Source: an audit-flagged thread on pricing a first sponsorship.
- Bad: reposting the same thread with "ICYMI".
- Good: "6 months ago I posted how I priced my first sponsorship. The replies taught me what I got wrong:" — a new angle built from the replies.

**Quote angle (B2B SaaS).** Live post: "Churn is a product problem."
- Bad quote: "100% agree!" — adds nothing.
- Good quote: "Partly. In our churn interviews, the top reason was a missed onboarding step, not a missing feature. A fix for that belongs in onboarding, not the roadmap." — fact from the source's survey section.

## 4. Evergreen recycling rules

| Situation | Rule |
|---|---|
| Winner posted < 90 days ago | Skip, or write a reply-style follow-up only |
| Winner 90+ days old, facts still true | Re-angle: new hook, new example, same core insight |
| Winner's numbers are outdated | Ask for current numbers or turn it into a "then vs now" with `[FILL: ...]` |
| Winner was a thread | Make one standalone from its strongest post plus a new thread from its replies |
| Winner was a hot take tied to news | Usually not evergreen; recycle only the underlying principle |

Evergreen candidates come from `audits/YYYY-MM-DD-weekly-audit.md` (`Evergreen winners` list), written by `x-growth-audit`. Do not pick winners by guessing from memory.

## 5. Attribution, links, and fact rules

- Header always names the source. A post that relies on someone else's idea credits them in the post or self-reply.
- Links to the source go in a self-reply by default (the main post keeps reach); say so in the pack.
- Every stat in a post appears verbatim in `## Source facts`; otherwise `[FILL: ...]`. The script enforces this.
- Paywalled or private source material: ask before turning it into public posts.
- Transcripts: confirm numbers that sound off ("fifteen" vs "fifty") against the original before using them.

## 6. Failure modes

| Failure | Symptom | Fix |
|---|---|---|
| Summary syndrome | Thread reads like an abstract | Re-pick one insight; cut everything not serving it |
| Angle collapse | 3 standalones say the same thing | Use ladder rungs 2–4 strictly |
| Fact drift | "~40%" becomes "nearly half" becomes "most" | Copy numbers from Source facts exactly |
| Link-first posts | Main post is "New post: [link]" | Value on-platform, link in self-reply |
| Stale evergreen | Old numbers reposted as current | Section 4 rules |
| Visual creep | Drafter designs the chart inline | One `Visual needed:` note; hand off |

## 7. Handoff checklist

- [ ] `Status: draft — pending review` in the header.
- [ ] `check_repurpose_pack.py` exits `0`.
- [ ] `[FILL: ...]` items listed in the user reply.
- [ ] Reviewer named: `x-post-reviewer` (or `quality-reviewer` bot in multi-bot presets).
- [ ] Visual handoff names its owner (`x-visual-creator` / `visual-producer`).

## 8. Weekly repurposing rhythm

| Day | Input | Output |
|---|---|---|
| After the weekly audit | Evergreen winners list | 1 re-angled pack (if a winner qualifies under section 4) |
| When the user publishes long-form | The new blog/video/newsletter | 1 pack within 48h while it is fresh |
| Mid-week | Repurposed pieces not yet used | Pull 1–2 into `x-content-drafter`'s daily batch |

One pack per source; spread its pieces over 1–2 weeks rather than posting all seven in a day.
