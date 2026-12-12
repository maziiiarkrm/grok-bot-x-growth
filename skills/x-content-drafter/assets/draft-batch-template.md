# X Draft Batch — YYYY-MM-DD

- **Handle [REQUIRED]:** @handle
- **Account Tier [REQUIRED]:** Standard (280-char limit) | X Premium (long-form allowed)
- **Voice Guide Loaded [REQUIRED]:** Yes | No (recommend `x-voice-guide` if missing)
- **Status [REQUIRED]:** draft — pending review (nothing published)

## Draft 1 — <Format: Standalone | Thread | Quote-Post | Reply>
- **Pillar:** <pillar from niche-profile.md>
- **Source / Inspiration:** <intel digest ID, rough notes, or quoted post>
- **X-weighted length:** <exact output from check_post_limits.py>
- **External link placement:** <None | Self-reply below | In main post (reach tradeoff noted)>

```text
<Exact draft text here. For threads, put each post in its own fenced ```text block labeled Post 1/N, Post 2/N, etc.>
```

### Self-Reply (if linking externally)
```text
<Optional self-reply carrying the external URL>
```

### Visual Brief (if requested or helpful)
- **Format / Aspect:** <e.g., 16:9 diagram, terminal screenshot, before/after table>
- **Concept:** <what the viewer understands in 2 seconds>
- **Text / Data Slots:** <exact labels; mark missing real data as [FILL: your real data]>

## Guardrails & Voice Check [REQUIRED]
- **Length, banned phrases, hashtags/emoji/! counts:** <exact summary from check_post_limits.py>
- **Guardrails honored:** <explicit check against guardrails.md>
- **Placeholders to fill before posting:** <list any [FILL: ...] items, or None>
