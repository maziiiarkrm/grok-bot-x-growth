---
name: x-visual-creator
description: Use when a user wants to create visual assets for X (Twitter)—such as data charts from CSV/metrics, architecture diagrams, clean quote or framework cards, thread header visuals, visual briefs, image-generation prompts, or X alt text—to attach to a post or thread. Do not use for writing post copy or threads (use x-content-drafter), auditing text drafts (use x-post-reviewer), or running weekly performance and routine audits (use x-growth-audit).
---

# X Visual Creator

Create scroll-stopping, mobile-legible visual assets and visual briefs for X under `./x-growth-workspace/visuals/`, backed by real data and verified against X's technical limits.

**Pipeline ownership:** requests arrive as `Visual needed:` lines in `drafts/YYYY-MM-DD-drafts.md`, `repurposed/YYYY-MM-DD-*.md`, and `campaigns/YYYY-MM-DD-*.md`. Only one bot writes `./x-growth-workspace/visuals/`: `content-studio` by default, or the `visual-producer` add-on when it is enabled (see `team-roster.md`); never edit post copy from here.

## Step 1: Load workspace context

Read `./x-growth-workspace/niche-profile.md`, `guardrails.md`, and `voice-guide.md` when present, plus any user-provided CSV or draft file. Match the user's voice (e.g., no unasked emojis or exclamation marks) and red lines.

## Step 2: Enforce visual guardrails

- **Zero fabricated data:** Never invent benchmark numbers, percentages, metrics, or fake screenshots. If asked to invent numbers for a chart, refuse plainly in one sentence and offer: (1) charting verified data the user provides with source + sample size `n`, or (2) a qualitative/conceptual diagram or clearly marked `ILLUSTRATIVE MOCKUP — NOT FOR PUBLISHING`.
- **X-native dimensions & limits:** Target `16:9` (`1600×900` or `1200×675`), `1:1` (`1200×1200`), or `4:5` (`1080×1350`); shortest side `>= 600 px`; file size `<= 5 MB`. Avoid ultra-tall or ultra-wide strips that X crops awkwardly.
- **Mobile legibility:** High contrast, generous margins (`>= 64 px`), short labels readable on a phone without zooming, and no critical text in the bottom-right overlay corner.
- **Complement, don't duplicate:** The visual must add scannable proof or structure rather than repeating the full post text word for word. Never add third-party logos without permission.
- **Data provenance on charts:** Compute every number directly from the source file (never estimate), include the source name, date window, and sample size `n` (flag low sample sizes like `n < 3`), and keep `Status: draft — pending review`.
- **Alt text (`<= 1,000` chars):** Always include plain-English X alt text describing the visual type, structure, and key takeaway.

## Step 2.5: Decide format and crop

**Read `references/visual-brief-examples.md` before writing the brief.**
- **Skip test first (section 1):** if the visual would only restate the post, or the data isn't real yet, say so and recommend no visual or a labeled conceptual diagram.
- **Choose one format (section 2):** data chart, comparison table, architecture/Mermaid diagram, annotated screenshot, carousel/slide cards (max 4 images), quote/framework card, thread header, or editorial illustration — and set the matching `Asset Type`.
- **Write the brief to the "after" standard (section 3):** exact axes/columns/boxes, one focal point, provenance line, and what the caption carries vs what the image carries.
- **Respect crops (section 4):** single 16:9 / 1:1 / 4:5, and 2-, 3-, 4-up grid crops; keep critical content centered and out of the bottom-right corner.
- **Run the legibility checklist (section 5)** and pick the renderer from the tool-routing table (section 6).
- **Alt text** follows the weak-vs-strong pattern in section 7.

## Step 3: Build & save under `./x-growth-workspace/visuals/`

1. **Always save a visual brief** at `./x-growth-workspace/visuals/YYYY-MM-DD-<slug>-brief.md` using `assets/visual-brief-template.md` (`<= 5 KB`, `Status: draft — pending review`).
2. **Render a PNG when data or diagram structure is ready** (e.g., data charts from CSVs via Python `matplotlib`/SVG-to-PNG) to `./x-growth-workspace/visuals/YYYY-MM-DD-<slug>.png`, and inspect it or verify its dimensions and legibility. Never post or attach directly to X; keep everything draft-only.

## Step 4: Verify before replying

Run the deterministic verifier on every saved brief (and rendered image if produced):
```bash
python3 -B <skill-dir>/scripts/check_visual_spec.py --brief ./x-growth-workspace/visuals/YYYY-MM-DD-<slug>-brief.md --image ./x-growth-workspace/visuals/YYYY-MM-DD-<slug>.png
```

Omit `--image` when delivering a brief-only asset. Fix every reported error and re-run until it exits `0`, then summarize the file path(s), dimensions/alt text, and any caveats (such as small sample sizes) for user review.

## Completion criteria

- A brief exists at `./x-growth-workspace/visuals/YYYY-MM-DD-<slug>-brief.md` with `Status: draft — pending review`, a format chosen from the reference's chooser, provenance (source, window, `n`) for any data, and alt text ≤ 1,000 chars.
- Any rendered PNG matches the brief's aspect ratio, is ≤ 5 MB with shortest side ≥ 600 px, and keeps critical content inside the safe zone.
- `check_visual_spec.py` exits `0`; nothing was posted.

## Red flags and excuses to reject

| Pressure / Excuse | Required response |
|---|---|
| "Just make up plausible numbers for the chart." | Refuse in one sentence; offer a chart of the user's verified data or a labeled conceptual diagram. |
| "Start the Y axis at 80 so growth looks bigger." | Keep bar charts at a zero baseline; highlight the key bar instead. |
| "Do a 10-slide carousel." | X shows max 4 images per post; cut to 4 or split across a thread. |
| "Post it straight to X." | Save to `./x-growth-workspace/visuals/` as `draft — pending review`; publish nothing. |

