# Launch Playbooks and Worked Examples

Read this when choosing a launch shape, writing teasers, the hero post, the ally kit, or recap posts. All examples are fictional.

## Contents
1. Launch-type decision table
2. Window length and cadence
3. Pre-launch teaser ladder
4. Launch day: hero, reply tree, live window
5. Ally / partner kit: allowed vs spam
6. Post-launch proof and recap
7. Failure modes
8. Worked mini-campaigns across niches
9. Launch-day timeline checklist

## 1. Launch-type decision table

| Launch type | Hero format | Best proof | CTA | Common trap |
|---|---|---|---|---|
| SaaS product / feature | Thread with demo visual | Beta user quote, before/after metric | Sign up / try | Feature list instead of problem → outcome |
| Open-source release | Short post + GIF, technical thread later | Benchmark with method, migration path | Star / try / contribute | "We're on Product Hunt!" begging |
| Newsletter / waitlist | Long-form post (Premium) or thread with a sample insight | Sample issue excerpt, reader count only if real | Subscribe | Gate everything; give one full insight free |
| Course / community opening | Story thread (why you built it) | Student/beta outcome with permission | Join | Fake scarcity ("3 seats left") |
| Milestone (funding, 1k users, v1.0) | Story post with a lesson | The milestone itself, verified | Follow along | Bragging with no lesson |
| Flagship thread | Thread, 7–12 posts | Original data or worked example | Follow / bookmark | Generic "ultimate guide" framing |

## 2. Window length and cadence

| Size | Window | Pre-launch posts | Post-launch posts |
|---|---|---|---|
| Small feature / flagship thread | T-3 to T+4 (7 days) | 2–3 | 2 |
| Product / major release | T-7 to T+7 (14 days) | 3–5 | 3–4 |
| Newsletter / waitlist | T-5 to T+5 (10 days) | 3 | 2–3 |

Keep normal pillar posts running at a lower rate; an account that only talks about its launch for two weeks loses the people who followed it for something else. Never plan more than 2 launch posts per day.

## 3. Pre-launch teaser ladder

1. **Problem post (T-7 to T-5):** name the pain with a specific moment. Good: "Every Friday I lose an hour reconciling Stripe payouts with invoices." Bad: "Something big is coming 👀".
2. **Work-in-progress (T-4 to T-3):** screenshot handoff, a decision you made, a tradeoff. Good: "We cut the dashboard. Reconciliation runs in your inbox instead. Here's why:".
3. **Proof preview (T-2):** one real beta result or quote with permission. Use only facts in the launch brief.
4. **Date + ask (T-1):** "Shipping tomorrow 9:00 CET. If you reconcile payouts by hand, I'd love your eyes on it." No countdown graphics with nothing to say.

## 4. Launch day: hero, reply tree, live window

**Hero post — good vs bad (open-source CLI).**
- Bad: "Introducing fastlint v1.0 🚀🚀 The game-changing linter you've been waiting for! Link below."
- Good: "fastlint v1.0 is out. It lints a 200k-line monorepo in 3.1s (eslint: 41s on the same repo, method in the README). Zero config for TS projects. GIF ↓" — numbers from the launch brief; method referenced; link in self-reply.

**Hero thread — good structure (B2B SaaS).** 1/ problem + outcome; 2/ demo visual; 3/ how it works in 3 steps; 4/ who it's for and who it isn't; 5/ beta proof; 6/ CTA + link in self-reply.

**Reply tree (prepare before T0):**
- Self-reply with link and one line of context.
- 3–5 FAQ replies drafted for the questions you expect (pricing, privacy, "how is this different from X?").
- One proof reply (screenshot of real feedback, with permission).
- Live window T0 to T0+60: reply to every genuine comment in the first hour; `x-engagement-playbook` owns the reply drafts.

## 5. Ally / partner kit: allowed vs spam

| Allowed (draft-only, user sends personally) | Spam (refuse) |
|---|---|
| Asking 3–8 people who already offered help | Cold-DMing 50 large accounts for quote posts |
| Giving 2 suggested angles they rewrite | Sending identical copy for allies to paste |
| Early access 48h before launch | Trading reposts in an engagement pod |
| Thanking allies by name in the recap | Tagging accounts who never agreed |

Good ally ask: "Hey Sam, launching the reconciliation tool Tuesday 9:00 CET. If it's useful for your audience, a quote post with your honest take would mean a lot. No pressure either way. Early access link: [FILL: invite link]."

## 6. Post-launch proof and recap

- **Proof posts (T+1 to T+5):** real usage ("first 48 hours: [FILL: signups] signups, top request was CSV export"), a user's words with permission, a bug you fixed live.
- **Lessons post:** one thing that worked, one that didn't. Honest posts here often outperform the launch post.
- **Recap thread (T+7):** what shipped, numbers (verified only), what's next, thanks to allies by handle.
- Bad recap: "Launch was a massive success! Thank you all 🙏" — no information.
- Good recap: "Launch week recap: [FILL: signups] signups, 3 bugs fixed in under 24h, and the feature everyone asked for wasn't on our roadmap. Here's what we're building next:".

## 7. Failure modes

| Failure | Symptom | Fix |
|---|---|---|
| Countdown spam | Teasers carry no information | Ladder rungs 1–4 |
| Invented traction | "Thousands of users" with no source | Launch-brief facts or `[FILL: ...]` + Claims to verify |
| Link-in-hero | Hero reach drops | Link in self-reply |
| Automation creep | "Auto-DM likers the link" | Refuse; warm DMs only to people who asked |
| Launch tunnel vision | 2 weeks of only launch posts | Keep pillar posts, ≤ 2 launch posts/day |
| Bio mismatch | Profile doesn't mention the launch | Hand to `x-profile-positioning` for a confirmed update |

## 8. Worked mini-campaigns across niches

**Newsletter launch (personal finance, T-5 to T+5).**
- T-5 problem post: "Most budgeting advice assumes a steady paycheck. Freelancers don't have one."
- T-2 sample insight: one full method from issue #1, free, no gate.
- T0 long-form post (Premium) with the method + subscribe link in self-reply.
- T+3 reader question answered publicly; T+5 recap with the real subscriber count or `[FILL: subscribers]`.

**Open-source release (developer tools, T-3 to T+4).**
- T-3 WIP GIF handoff; T-1 "shipping tomorrow, here's the migration path".
- T0 short hero + GIF; technical thread at T0+3h for people who want depth.
- T+2 "3 issues reported, 3 fixed" proof post; T+4 contributor thank-you.

**Course opening (fitness coaching, T-7 to T+7).**
- Teasers show a real client's progress (with permission) and the coaching method, not the price.
- Launch thread tells why the course exists; no fake scarcity; enrollment close date stated honestly.
- Post-launch: lessons from the first cohort week, FAQ replies drafted for `engagement-strategist`.

## 9. Launch-day timeline checklist

| Time | Action | Owner |
|---|---|---|
| T0 − 24h | Hero, reply tree, and visual approved by the user | user + `content-studio` |
| T0 − 1h | Bio and pinned post updated (confirmed via `x-profile-positioning`) | user |
| T0 | User posts the hero, then the link self-reply | user |
| T0 → T0+60m | Reply to every genuine comment from the drafted tree | `engagement-strategist` drafts, user sends |
| T0 + 4h | One proof reply or quote of real feedback | user |
| T0 + 24h | Log what happened in the campaign file for the recap | `content-studio` |
