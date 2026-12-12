# Bio, Pinned Post, and Banner — Worked Examples

Read this before drafting or auditing any bio, pinned post, display name, or banner brief. Every example is fictional and general-purpose; replace bracketed proof with the user's real facts only.

## Contents
1. The 3-second test
2. Bio anatomy and formulas
3. Before/after profile overhauls (5 niches)
4. Bio failure modes
5. Pinned-post archetypes
6. Banner and link brief
7. Edge cases and decision table
8. Failure modes and recovery

## 1. The 3-second test

A visitor arriving from a reply should answer three questions without scrolling:
1. **Who is this for?** (audience noun: "backend engineers", "first finance hires")
2. **What will I get?** (topic + outcome: "Postgres fixes that survive prod")
3. **Why believe it?** (one real proof: shipped thing, role, number, years — only if true)

If any answer needs the pinned post to resolve, the bio is not done.

## 2. Bio anatomy and formulas

Order of value in 160 characters: audience/topic → outcome → proof → optional personality line. Mobile shows the full bio, but people read the first line.

| Formula | Shape | When to use |
|---|---|---|
| Builder | "Building <thing> for <who>. Posting <what you learn>. <proof>." | Founders, indie devs with a product |
| Analyst | "<Topic> explained with <method>. <cadence or format>. <credential>." | Researchers, market/data analysts |
| Educator | "I teach <who> to <outcome>. <proof of teaching>. <format>." | Course creators, devrel, consultants |
| Practitioner | "<Role> at <type of company>. Writing about <2 pillars>." | Employees who can't name the employer |

Rules: name a concrete noun in the first 6 words; no more than one "|" or "·" separator chain; zero emojis/exclamations unless `voice-guide.md` allows them; no hashtags (they read as spam and waste characters).

## 3. Before/after profile overhauls (5 niches)

### A. Indie SaaS builder
- Before: "Founder | Builder | Dreamer 🚀 | Building the future of work | DMs open"
- After: "Building a scheduling API for clinics. Posting what breaks at 2,000 bookings/day. Solo, bootstrapped, [CONFIRM: MRR or 'pre-revenue']."
- Why: "future of work" names no buyer; the after names product, buyer, and a specific scale the user stated.

### B. Data analyst
- Before: "Data nerd. Opinions my own. Coffee + charts."
- After: "Payments data explained with charts you can check. One teardown a week. Former risk analyst at a card issuer."
- Why: "opinions my own" wastes 16 characters; the after promises a format and cadence a visitor can verify on the timeline.

### C. Developer-tools founder
- Before: "CEO @Company. Ex-BigCo. Investor. Speaker. Husband."
- After: "Making CI logs readable. CEO of [Company]. Posting failure patterns from 40k builds a day [CONFIRM]."
- Why: titles are status, not value; the after leads with the problem solved.

### D. Design educator
- Before: "Helping designers level up their careers through mentorship and community"
- After: "I teach product designers to write design docs engineers read. 300+ docs reviewed [CONFIRM]. Templates in pinned."
- Why: "level up" is a cliché with no outcome; the after names a skill gap and a proof.

### E. Solo consultant (confidential clients)
- Before: "Strategy consultant. Helping B2B companies grow."
- After: "B2B pricing for SaaS between $1M and $20M ARR. 30+ pricing changes shipped with clients [CONFIRM]. Notes on what moved win rates."
- Why: confidentiality is respected by stating ranges and counts instead of client names.

Every `[CONFIRM]` stays until the user supplies the real fact; never fill it with a plausible number.

## 4. Bio failure modes

| Failure | Example | Fix |
|---|---|---|
| Buzzword salad | "Visionary · Disruptor · Web3 · AI · Growth" | Pick one audience noun and one outcome |
| Vague authority | "Expert in all things cloud" | Replace with a verifiable fact or remove the claim |
| Identity list | "Dad. Runner. Engineer. Gamer." | Move personal lines to the end, keep max one |
| Truncation by count | Bio is 171 chars; X rejects it | Run `check_profile_limits.py`; cut separators and adjectives first |
| Pinned post duplicates bio | Pin repeats "I build X for Y" | Pin should prove, not restate |
| Link mismatch | Bio promises a newsletter; link goes to a personal homepage | Link to exactly what the bio promises |
| Fake social proof | "Followed by top founders" | Remove; it can't be verified and reads as insecure |

## 5. Pinned-post archetypes

| Archetype | Best for | Shape | Example opening (fictional) |
|---|---|---|---|
| Proof-of-work | Builders with shipped artifacts | Result → what you built → link in self-reply | "I rebuilt our deploy pipeline in 3 weeks. Builds went from [FILL] to [FILL]. What changed:" |
| Contrarian thesis | Analysts, opinionated practitioners | Claim → 3 reasons → what you'll post | "Most churn dashboards measure the wrong week. Here's the one I'd track instead:" |
| Resource hub | Educators, devrel | "Start here" list of 3–5 best posts/threads | "New here? My most useful posts on design docs, in order:" |
| Journey | Build-in-public founders, career switchers | Where you started → where you are → what's next | "Month 7 of building a clinic scheduling API solo. Where it stands:" |

Pick by available proof: shipped artifacts → proof-of-work; strong view, little proof yet → contrarian thesis (opinion clearly labeled); 10+ strong posts → resource hub; early stage with honest updates → journey. Brand-new accounts with nothing shipped default to journey or a clearly labeled thesis.

Pinned-post rules: hook lands in the first line; links go in a self-reply when reach matters; refresh when a better proof exists or the pin is >90 days old and stale.

## 6. Banner and link brief

- Banner (1500×500): one line of large text restating the outcome or a simple visual of the work (dashboard, diagram, product). Keep text in the central area; the avatar covers the lower-left on mobile and edges crop on different screens.
- Avatar: clear face for people, simple mark for companies; high contrast at small size.
- Link: one destination matching the bio's promise (product, newsletter, portfolio, "start here" page). Add UTM only if the user tracks it.
- Hand finished visual work to `x-visual-creator` if the user wants the banner produced.

## 7. Edge cases and decision table

| Situation | Rule |
|---|---|
| Zero metrics, brand-new | Proof = what they are building or learning now; ask 2–3 questions; `Confidence: low (seed)` |
| X Premium | Pinned post may exceed 280 weighted chars (use `--premium`), but the first 280 still carry the hook |
| Can't name employer | Use "at a <type> company" and keep `guardrails.md` privacy lines |
| Pivot | Back up `profile-positioning.md`; keep proof that transfers; list old pillars to retire |
| Company account | Display name = brand; bio leads with the customer problem; founder name optional |
| Two audiences | Choose the one tied to the primary goal in `niche-profile.md`; serve the other via pillars |

## 8. Failure modes and recovery

| If you see | Do this | Instead of |
|---|---|---|
| The bio needs the word "and" three times | Cut to one audience and one outcome | Squeezing all pillars into it |
| `check_profile_limits.py` fails by a few characters | Remove separators, "I'm", adjectives, then shorten nouns | Switching to abbreviations no one recognizes |
| User insists on an unverifiable claim | Keep it as `[CONFIRM]` and explain why it stays blocked | Saving it as fact |
| Pinned post is a link-only post | Rewrite with a hook and move the link to a self-reply | Keeping a bare link |
| Old positioning still in `niche-profile.md` | Remind the user to update it so other bots stop drafting for the old niche | Editing it silently from this skill |
