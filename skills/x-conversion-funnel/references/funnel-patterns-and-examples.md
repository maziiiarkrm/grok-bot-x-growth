# Funnel Patterns and Worked Examples

Read this when choosing an offer, writing the bio CTA, pinned post, reply plugs, or warm DMs. All handles, products, and numbers are fictional.

## Contents
1. Offer-type decision table
2. Bio CTA: good vs bad
3. Pinned post patterns by niche
4. Reply plugs: rules and examples
5. Warm DMs vs spam
6. Measurement without fabrication
7. Failure modes
8. Worked funnels across niches
9. Plug file format

## 1. Offer-type decision table

| Audience wants… | Best offer | Destination | Watch out for |
|---|---|---|---|
| Ongoing insight (investors, researchers) | Weekly newsletter | Newsletter signup page | Promising frequency you won't keep |
| A shortcut (developers, marketers) | Free template, checklist, or tool | Download / tool page | Gating a tool behind a long form |
| Early access (founders' audience) | Waitlist | Waitlist page | Waitlists with no date or update plan |
| Transformation (fitness, career) | Free starter plan → paid program | Landing page | Overpromising outcomes; health/finance claims |
| Help with a problem (B2B) | Free audit or demo | Booking page | Calling a sales call a "free resource" |

One primary offer at a time. Two competing CTAs in the bio halve both.

## 2. Bio CTA: good vs bad

The whole bio stays ≤ 160 characters. Only the CTA clause is new; the rest comes from `profile-positioning.md`.

- Bad (indie hacker): "Founder | Builder | Dreamer 🚀 | DM me for collabs | Check my links!!" — no offer, three CTAs.
- Good: "Building tiny SaaS in public. Weekly teardown of what made (and lost) money → newsletter below." — what, cadence, CTA.
- Bad (fitness coach): "Transform your body in 30 days GUARANTEED. Link in bio." — guaranteed outcome, health claim.
- Good: "Coach for desk workers with bad backs. Free 14-day mobility plan ↓" — audience, offer, CTA.
- Bad (data engineer): "Data stuff. Opinions my own." — no offer.
- Good: "Data engineer. I share the SQL patterns that cut our warehouse bill. Free cheat sheet ↓"

## 3. Pinned post patterns by niche

| Niche | Pattern | Example opener |
|---|---|---|
| Developer tools | Mini-tutorial + resource | "The 5 Postgres indexes I add to every new project (cheat sheet in the reply):" |
| Investing / finance | Sample of the research | "Last quarter's 3 most useful charts from my weekly letter. Not advice, just the data:" |
| Creator economy | Results story | "I priced my first sponsorship too low. Here's the rate card I use now (free template ↓)" |
| SaaS founder | Build-in-public arc | "Month 6 of building in public: what's working, what isn't, and how to follow along:" |
| Fitness / health | Starter routine | "If you sit 8 hours a day, start with these 4 moves. Full 14-day plan free below." |

Rules: deliver value in the post itself; link in a self-reply; refresh when the offer changes; pinned copy passes `x-post-reviewer`.

## 4. Reply plugs: rules and examples

**When a plug is allowed:** under the user's own post, after it has clearly helped (replies, bookmarks), one plug per post, at most one in three posts per week.

- Bad (under a stranger's viral thread): "Great thread! I wrote about this too, check my newsletter 👉 [link]" — hijacking.
- Bad (under own post, immediately, every day): plug before anyone replied, on every post.
- Good (under own performing thread): "Since a few people asked: the full checklist is in this week's issue. [destination URL]"
- Good (answering a reply asking for more): "Yes, I put the whole migration plan in a free doc: [destination URL]"

Each plug in `funnel/YYYY-MM-DD-plugs.md` lists `Target:` (the user's own post URL or `[FILL: own post URL]`), the reason it qualifies, and the draft in a `text` block.

## 5. Warm DMs vs spam

| Warm (allowed as a draft the user sends) | Spam (refuse) |
|---|---|
| Someone replied "send me the template" | DMing every new follower |
| Someone asked a question the resource answers | Auto-DMs on follow or like |
| A past customer asked for updates | Cold pitch to people who never engaged |
| Following up once on a promised resource | Following up 3 times on no reply |

Good warm DM: "Hey Priya, here's the cheat sheet you asked about: [destination URL]. The index on page 2 is the one that fixed our slow dashboard. Happy to answer questions." — personal, one link, one follow-up at most.

## 6. Measurement without fabrication

- Pick one ratio the user can actually read: profile visits → signups (analytics export + newsletter dashboard) or pinned-post link clicks.
- Baseline comes from the user's data or stays `[FILL: baseline]`.
- Review after 2 weeks in `x-growth-audit`; change one funnel element at a time so the result is attributable.

## 7. Failure modes

| Failure | Symptom | Fix |
|---|---|---|
| CTA overload | Bio with 3 asks | One offer, one CTA |
| Link everywhere | Every post carries a link, reach drops | Self-reply links, plug ceiling |
| Bait-and-switch | "Free" leads to a paywall | State real terms in the post |
| Automation creep | Auto-DM tools suggested | Refuse; warm DMs only, user-sent |
| Placeholder leaks | "example.com" in final copy | `[FILL: destination URL]` until real |
| Unprovable proof | "Join 10,000 readers" with no source | User-confirmed numbers only |

## 8. Worked funnels across niches

**AI tools reviewer → newsletter.**
- Bio CTA: "I test AI tools on real work so you don't have to. Weekly verdicts ↓"
- Pinned: a full verdict post on one tool (pros, cons, who it's for), link in self-reply.
- Plugs: only under their own review threads that drew questions; warm DM when someone asks "what do you use for X?".

**B2B SaaS founder → waitlist.**
- Bio CTA: "Building the invoice reconciler I wished I had. Waitlist below."
- Pinned: build-in-public post with a screenshot and the honest launch window.
- Measurement: profile visits → waitlist signups, read from the waitlist tool's dashboard.

**Fitness coach → free plan → paid program.**
- Bio CTA: "Back pain fixes for desk workers. Free 14-day plan ↓"
- Pinned: 4 moves in the post itself; plan link in self-reply; the paid program is named on the plan page, not hidden.
- Guardrail: no medical claims; "consult a professional" line from `guardrails.md`.

## 9. Plug file format

Each entry in `funnel/YYYY-MM-DD-plugs.md`:

- **Target:** the user's own post URL (or `[FILL: own post URL]`)
- **Why it qualifies:** e.g. "38 replies, 3 people asked for the checklist" (numbers from the user's analytics only)
- **Draft:** one `text` block, ≤ 280 weighted chars, one link to the declared destination

The file header carries `Status: draft — pending review`. The user posts each plug personally; nothing is scheduled.
