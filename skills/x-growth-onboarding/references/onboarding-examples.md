# Onboarding Decision Tree and Worked Examples

Read this when the account type is unusual (brand-new, established, company/founder, privacy-conscious, pivoting), when an answer is too vague to save, or before writing the final `niche-profile.md` summary.

## Contents
1. Account-type decision tree
2. Question adaptations per branch
3. Good vs bad `niche-profile.md`
4. Good vs bad `guardrails.md` lines
5. Sector-pack mapping examples
6. Turning vague answers into saveable ones
7. Confirmation summary anatomy
8. Failure modes and recovery

## 1. Account-type decision tree

| Signal in the first answers | Branch | What changes |
|---|---|---|
| 0–200 followers, few or no posts | **Brand-new** | Stage `new`; voice from non-X writing; pillars narrow (3); goal is first 1,000 relevant followers, not reach. Weight cadence toward replies. |
| 1k+ followers, posting history | **Established** | One-time read of profile + ~20 posts (if X connected) pre-fills stage, bio, and samples. Ask what is *not* working instead of what they do. |
| Handle is a product or company | **Company / brand** | Positioning is the product's job-to-be-done; voice is "we"; add disclosure and approval-chain lines to `guardrails.md`; ask who signs off. |
| Founder posting for their company | **Founder** | Positioning is the person (builder lens); company is proof, not the whole feed. Pillars mix craft + company + industry. |
| "Don't read my account" / no X connector by choice | **Privacy-conscious** | Skip the X read entirely; ask for pasted samples or none; record `Sample posts file: none yet`; never nag to connect. |
| "I'm changing what I post about" | **Pivot** | Back up existing files first; keep handle, timezone, language; re-ask positioning, audience, pillars; flag downstream files to refresh. |
| Two niches in one sentence | **Mixed niche** | Primary + secondary sector pack; ask which one wins when they conflict. |

## 2. Question adaptations per branch

| Topic | Brand-new phrasing | Established phrasing |
|---|---|---|
| Niche | "What do you build or do, in one line, and what should a stranger remember you for?" | "Your recent posts cover A, B, C. Which one do you want to be known for in a year?" |
| Audience | "Who is the one person you'd most like to follow you?" | "Who follows you now vs who you want following you?" |
| Pillars | "Pick 3 topics you could post about weekly for 6 months." | "Which 3–5 topics drove your best replies or follows?" |
| Cadence | "How many minutes a week, honestly?" | "What cadence have you kept for the last month?" |

Company accounts add one question: "Who approves posts before they go out, and is anything legally off-limits?"

## 3. Good vs bad `niche-profile.md`

Bad (generic, unenforceable — every downstream bot will draft filler):

```text
- What I do / build: Tech and business
- What I want to be known for: Being a thought leader
- Primary audience: Everyone interested in tech
- Primary X goal: Grow
- Content pillars: 1. AI 2. Startups 3. Productivity 4. Motivation 5. Tips 6. News 7. Life
```

Why it fails: no noun a drafter can anchor to, audience is unfilterable, goal is unmeasurable, 7 pillars means no pillar.

Good (fictional fintech founder `@ledgerline_ana`, payments infra):

```text
- Status: complete (confirmed by user)
- Account stage: growing (~1.4k)   X Premium: no   Language: English   Timezone: America/Toronto
- Sector pack: finance-investing + saas-founders
- What I do / build: API that reconciles Stripe and bank payouts for small finance teams
- What I want to be known for: Practical payment-ops fixes for teams without a controller
- Unique angle: Ex-accountant who now writes code — explains money movement in plain steps
- Primary audience: Founders and first finance hires at 10–80 person SaaS companies
- Primary X goal: Demo requests from qualified teams (track via link in bio)
- Pillars: 1. Reconciliation failures and fixes  2. Payout timing explained  3. Building the product in public
- Weekly time budget: 2.5 h   Preferred formats: short posts, threads, replies
```

Why it works: audience has a size and role, goal has a measurable action, pillars are specific enough to reject off-topic drafts, and the unique angle gives the voice and profile skills a hook.

## 4. Good vs bad `guardrails.md` lines

| Bad | Good |
|---|---|
| "Be careful with competitors." | "Competitors / people not to name: AcmePay, LedgerCo — compare categories, never name them." |
| "No bad topics." | "Topics / claims to avoid: tax advice, predictions of interest rates, client revenue numbers." |
| "Follow the law." | "Disclosure / legal rules: disclose own product in every comparison post; no investment advice." |
| (blank) | "none specified" — only allowed on topic, competitor, or disclosure lines |

The approval, privacy, and evidence blocks from `assets/guardrails-template.md` always stay intact.

## 5. Sector-pack mapping examples

| User says | Pack choice | Reason |
|---|---|---|
| "I write about Postgres performance and on-call" | `software-dev` | Clean single fit |
| "Indie SaaS, $4k MRR, sharing the journey" | `saas-founders` | Build-in-public + metrics culture |
| "Payments API for SaaS finance teams" | `finance-investing` + `saas-founders` | Accuracy rules from finance, format norms from founders; ask which wins on conflict |
| "LLM evals tooling" | `ai-tech` + `software-dev` | Hype-resistant audience; benchmarks need sources |
| "Brand and UI design for startups" | `creator-economy` or custom | Portfolio-driven; choose custom if visuals and client work dominate |
| "Lab automation consulting for biotech" | custom (`assets/custom-sector-pack-template.md`) | No built-in pack; regulatory and accuracy risks need their own lines |
| "Solo consultant on B2B pricing" | `marketing-growth` + custom secondary rules | Growth formats fit; client confidentiality needs custom lines |

Mixed-niche rule: copy the primary pack, append the secondary pack's guardrails and formats, and record `primary + secondary` in `niche-profile.md`.

## 6. Turning vague answers into saveable ones

| Vague answer | Follow-up (one question) | Saved as |
|---|---|---|
| "My audience is everyone." | "If only 1,000 people could follow you, what job do they have?" | A role + company-size line |
| "I want to grow." | "What should a new follower do — sign up, subscribe, hire you, or just read?" | One measurable goal |
| Lists 7 pillars | "Which 3 could you post about weekly for 6 months without running dry?" | 3–5 pillars, rest dropped |
| "Whatever tone works." | "Paste one thing you wrote that sounds like you." | Sample in `voice-samples.md` |
| "No time." | "Is 30 minutes a week realistic?" then offer fast-track | Budget + `Status: in-progress` |

## 7. Confirmation summary anatomy

Keep it to 8–10 lines the user can approve in one read:

```text
Here's your setup — reply "confirm" or correct any line:
- @handle · stage · X Premium yes/no · language · timezone
- Known for: <one line>
- Audience: <role + size>   Goal: <measurable action>
- Pillars: <3–5>
- Sector pack: <pack or primary + secondary or custom>
- Red lines: <top 2–3 from guardrails.md>
- Cadence: <budget> · preset: <Solo / Standard / Full Team>
- Posting stays draft-only; routines stay off until tested on a 2nd fresh input.
```

Only after "confirm": set `Status: complete (confirmed by user)`.

## 8. Failure modes and recovery

| If you see | Do this | Instead of |
|---|---|---|
| You asked two topics in one turn and got half an answer | Save the half, ask the missing half next | Re-asking both |
| User pastes a long bio covering 4 topics | Pre-fill all 4, confirm in one line, skip ahead | Asking each topic again |
| Privacy-conscious user declines X read | Proceed without it; voice step uses pasted writing or `none yet` | Pushing to connect X |
| Company account but the user isn't the approver | Add "approver: <role>" to `guardrails.md` and note drafts need that sign-off | Treating the user's yes as final for legal claims |
| The user's niche has no pack and they're in a hurry | Save a `[PROVISIONAL]` custom pack with 2 required lines filled | Forcing a poor built-in fit |
| Language or timezone guessed from the handle or bio | Clear it to `unknown` and ask | Keeping the guess |
