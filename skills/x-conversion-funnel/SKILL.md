---
name: x-conversion-funnel
description: Use when the user wants to turn X (Twitter) followers or post traffic into newsletter subscribers, waitlist signups, product trials, leads, or customers without spamming — bio CTA and pinned-post alignment, lead magnet or offer angles, reply plugs under their own high-performing posts, and warm DM follow-up templates. Also use for "how do I get people from X to my newsletter/product", "my posts get views but no signups", or "write a CTA for my bio". Do not use for a full bio and pillar repositioning (use x-profile-positioning) or general reply strategy without an offer (use x-engagement-playbook).
---

# X Conversion Funnel

Design a non-spammy path from X to something the user owns — **bio CTA → pinned post → reply plugs → warm DMs → destination** — as drafts the user posts and sends personally. No automation, no bait-and-switch, one honest offer.

## Inputs (read before designing)

- `./x-growth-workspace/niche-profile.md` (audience, pillars, goals), `voice-guide.md` (replies and DMs sections), `profile-positioning.md` (current bio, pinned post, pillars), `guardrails.md`.
- **From the user:** the offer (newsletter, waitlist, free tool, template, course, product trial), what someone gets and when, the destination URL, and any proof they can cite.
- No destination URL yet → use `[FILL: destination URL]`; never invent a link or a shortener.
- If `profile-positioning.md` is missing, recommend `x-profile-positioning` first; a CTA on top of an unclear bio converts poorly.

## Workflow

1. **Match offer to audience** with the offer-type table in `references/funnel-patterns-and-examples.md` section 1. One primary offer; a second only if it serves a clearly different audience segment.
2. **Bio CTA (≤ 160 chars total bio):** rewrite only the CTA clause so it fits the confirmed bio; compare to the good-vs-bad bios in section 2. Final bio changes go through `x-profile-positioning` with user confirmation.
3. **Pinned post:** a value-first post that previews the offer (sample insight, result, or free resource) with the link in a self-reply. Section 3 has patterns by niche.
4. **Reply-plug rules and drafts:** plug only under the user's own posts that are already performing, one plug per post, after the post has delivered value, never under other people's posts uninvited. Draft today's plugs in `funnel/YYYY-MM-DD-plugs.md` using section 4.
5. **Warm DM templates:** only for people who asked for the resource, replied with a question, or opted in. Each template states its trigger. Section 5 marks the line between warm and spam.
6. **Measurement:** name the one number to watch (profile-visit → signup, or link clicks per pinned view) and where the user reads it; never fabricate baselines.
7. **Save and verify:** write `./x-growth-workspace/funnel/conversion-funnel.md` from `assets/conversion-funnel-template.md` and, when plugs are drafted, `./x-growth-workspace/funnel/YYYY-MM-DD-plugs.md`. Then run:
   ```bash
   python3 -B <skill-dir>/scripts/check_funnel_assets.py --funnel ./x-growth-workspace/funnel/conversion-funnel.md --plugs ./x-growth-workspace/funnel/YYYY-MM-DD-plugs.md
   ```
   Omit `--plugs` if none were drafted. Fix every `[FAIL]` until it exits `0`.

## Ownership (multi-bot presets)

- `content-studio` owns `funnel/conversion-funnel.md` (offer, bio CTA, pinned post).
- `engagement-strategist` owns `funnel/YYYY-MM-DD-plugs.md` (reply plugs, warm DM drafts). In `Standard`, `content-studio` owns both; in `Solo`, the one bot does.
- `quality-reviewer` reviews plugs and pinned copy via `x-post-reviewer`; `growth-ops-auditor` reads `funnel/` for the weekly audit.

## Hard rules

- **Draft-only under Always Ask.** No auto-DMs, auto-replies, or scheduled plugs; the user posts and sends each one personally.
- **No bait-and-switch.** The post promises exactly what the link delivers; gated content is labelled as gated.
- **Plug ceiling:** at most one plug per post and no plugs on more than a third of the week's posts; never plug in replies to strangers' threads.
- **Real destination only.** One declared destination; no placeholders like `example.com` or `link-here` left in final copy.

## Edge cases

| Situation | Rule |
|---|---|
| No offer exists yet | Propose 2–3 offer options from section 1 and stop for the user's choice |
| Regulated niche (finance, health) | No outcome guarantees; disclaimers from `guardrails.md` in pinned copy |
| User already has a link-in-bio page | Destination is that page; still one primary CTA |
| Funnel exists and is being refreshed | Change one element at a time and note the date for the audit |

## Completion criteria

- `funnel/conversion-funnel.md` saved with offer and destination, a bio CTA that keeps the full bio ≤ 160 chars, a pinned post, plug rules, warm DM templates with triggers, measurement, and approval stops.
- `check_funnel_assets.py` exits `0` for every file written.
- The reply lists what the user must approve, any `[FILL: ...]`, and the handoff to `x-profile-positioning` for the bio change.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Auto-DM every new follower my newsletter link." | Refuse; draft a pinned post and a warm DM for people who ask. |
| "Reply to every viral post in my niche with my link." | Plugs only under the user's own performing posts; offer real replies via `x-engagement-playbook`. |
| "Say it's free, then ask for a card." | No bait-and-switch; state the real terms. |
| "Use a placeholder link for now and post it." | Keep `[FILL: destination URL]` and block posting until the real URL is in. |
| "Put the link in every post." | Link in self-replies, plug ceiling of one in three posts. |

## Example (reply plug)

- **Weak:** "Check out my newsletter!! 🔥 [link]" on a stranger's viral post.
- **Strong (under the user's own thread that is performing):** "If this was useful: I send one teardown like this every Sunday. 2,100 readers, no fluff. [destination URL]" — reader count comes from the user; only one plug, under their own post.
