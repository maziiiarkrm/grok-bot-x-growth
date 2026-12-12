# Sample Workspace (X: @Maziiiarkrm showcase)

> **ILLUSTRATIVE EXAMPLE DATA.** This showcase uses the real account **X: [@Maziiiarkrm](https://x.com/Maziiiarkrm)** and its real public positioning (a crypto-native software developer with 10+ years of software engineering experience who builds with AI). The sample posts, intel items, source handles, `https://x.com/example/...` URLs, and weekly CSV numbers below are **illustrative example data**, generated to demonstrate the plugin's exact file formats and verifier scripts. They are **NOT live historical posts, metrics, or analytics from @Maziiiarkrm**, and the `@fictional_source_1` to `@fictional_source_3` handles are made up.

This is a finished `./x-growth-workspace/` showing how the plugin's skills would set up and run the @Maziiiarkrm account: crypto intelligence and markets, AI tools and agents, AI-assisted software engineering and builds, and crypto culture. Open it to see in about 30 seconds what the plugin's skills produce, instead of reading templates.

## What to read, in order
| File | Produced by | What to look at |
|---|---|---|
| [`niche-profile.md`](./niche-profile.md) | `x-growth-onboarding` | @Maziiiarkrm positioning, two audiences, and 4 pillars |
| [`guardrails.md`](./guardrails.md) | `x-growth-onboarding` | Draft-only Always Ask, no financial advice, evidence rules |
| [`voice-guide.md`](./voice-guide.md) | `x-voice-guide` | Measurable rules; separate Posts, Replies, DMs; X Premium long-form rule |
| [`intel/2026-12-01-intel.md`](./intel/2026-12-01-intel.md) | `x-niche-intel-scanner` | 3 teardowns, each with an original angle |
| [`drafts/2026-12-01-drafts.md`](./drafts/2026-12-01-drafts.md) | `x-content-drafter` | Standalone, 4-post thread, quote-post |
| [`drafts/2026-12-01-review.md`](./drafts/2026-12-01-review.md) | `x-post-reviewer` | 2 clean passes, 1 surgical fix |
| [`analytics/2026-12-07-metrics.csv`](./analytics/2026-12-07-metrics.csv) | exported X analytics | 10 rows in the required schema (illustrative numbers) |
| [`audits/2026-12-07-weekly-audit.md`](./audits/2026-12-07-weekly-audit.md) | `x-growth-audit` | Numbers from the CSV, 2 Evergreen winners |

## Run the verifiers against these files
From the bundle root (the folder that contains `skills/`):
```bash
E=examples/sample-workspace
python3 -B skills/x-content-drafter/scripts/check_post_limits.py --file $E/drafts/2026-12-01-drafts.md --mode premium --banned-from $E/voice-guide.md
python3 -B skills/x-post-reviewer/scripts/audit_drafts.py --file $E/drafts/2026-12-01-drafts.md --mode premium --voice-guide $E/voice-guide.md
python3 -B skills/x-post-reviewer/scripts/audit_drafts.py --file $E/drafts/2026-12-01-review.md --mode premium --voice-guide $E/voice-guide.md
python3 -B skills/x-growth-audit/scripts/analyze_x_metrics.py --csv $E/analytics/2026-12-07-metrics.csv --voice $E/voice-guide.md --today 2026-12-07
python3 -B skills/x-growth-audit/scripts/analyze_x_metrics.py --audit $E/audits/2026-12-07-weekly-audit.md
```
Each command exits `0`. `--mode premium` matches the account's X Premium tier; the same checks also pass with `--mode standard`. Your own workspace uses the same file names under `./x-growth-workspace/`.
