# Visual Briefs, Crops, and Tool Routing — Worked Examples

Read this before writing any visual brief or rendering an image: it holds format choice, before/after briefs per format, X crop safe zones, mobile legibility rules, tool routing, and when to skip a visual.

## Contents
1. Should this post have a visual?
2. Format chooser
3. Before/after briefs by format
4. X crop and aspect-ratio safe zones
5. Mobile legibility checklist
6. Tool routing
7. Alt text: weak vs strong
8. Failure modes and recovery

## 1. Should this post have a visual?

Add one only if it does a job the text can't. Skip when:
- The post is a one-line opinion or joke (an image dilutes it).
- The visual would just restate the post's words on a background.
- The data isn't real yet (wait, or use a conceptual diagram labeled as such).
- It's a reply in someone else's thread, unless a screenshot of your own artifact answers the question.

| Post job | Visual that helps | Visual that hurts |
|---|---|---|
| Prove a result | Chart or screenshot of the real metric | Stock image of "growth" |
| Explain a system | Architecture/flow diagram | Paragraph of text in an image |
| Compare options | 2–4 column table | Two logos side by side |
| Teach steps | Carousel/slide cards or numbered diagram | One dense infographic |
| Make a claim memorable | Clean quote/framework card | Meme template unrelated to the claim |

## 2. Format chooser

| Format | Use when | Default aspect | Asset Type in brief |
|---|---|---|---|
| Data chart | ≥ 3 real data points over time or across groups | 16:9 | Data Chart |
| Comparison table | 2–4 options × 3–6 attributes | 4:5 or 1:1 | Framework Card |
| Architecture / Mermaid diagram | Components + data flow, ≤ 8 boxes | 16:9 | Architecture Diagram |
| Annotated screenshot | Real UI/terminal/log proof | 16:9 or 4:5 | Framework Card (note "annotated screenshot") |
| Carousel / slide cards | 3–4 steps (X shows max 4 images per post) | 1:1 or 4:5 each | Framework Card |
| Quote / framework card | One sentence or 3-part framework | 1:1 | Framework Card |
| Thread header | Opening image for a long thread | 16:9 | Thread Header |
| Editorial illustration | Concept with no data, mood matters | 16:9 | Image Prompt |

## 3. Before/after briefs by format

### Data chart (fictional indie SaaS, weekly signups)
- Before: "Make a cool chart showing our growth, make it look impressive."
- After: "Bar chart, 16:9 1600×900. X axis: weeks W1–W8 from `analytics/YYYY-MM-DD-metrics.csv`; Y axis: signups starting at 0. Highlight W6 (pricing page change) in the accent color; others muted grey. Title: 'Signups per week, 8 weeks'. Footer: 'Source: product DB export, n=8 weeks'. No gridline clutter, labels ≥ 28 px."
- Why: axis from zero prevents exaggeration; one highlighted bar carries the story; provenance is on the image.

### Comparison table (developer tools)
- Before: "Table comparing us vs competitors, make us win."
- After: "4:5 1080×1350, 3 columns (Approach A / B / C — no competitor names per `guardrails.md`) × 5 rows (setup time, offline support, pricing model, lock-in, best for). Cells are words, not checkmarks only. Title states the decision: 'Which sync approach fits a 3-person team?'"
- Why: neutral column names honor guardrails; a "best for" row is honest and more shareable than a rigged win.

### Architecture diagram (fintech)
- Before: "Diagram of our whole system."
- After: "16:9, left-to-right flow, 6 boxes: Bank feed → Ingest worker → Matching engine → Exceptions queue → Review UI → Ledger export. One red dashed arrow marks where mismatches were caught. Render from Mermaid `flowchart LR`; font ≥ 24 px; no internal hostnames."
- Why: one story (where errors get caught), ≤ 8 boxes, scrubbed of private infra.

### Annotated screenshot (design)
- Before: "Screenshot of the new onboarding."
- After: "4:5 crop of the real onboarding screen; 3 numbered callouts (1 removed field, 2 progress bar, 3 single CTA). Blur any user emails. Caption carries the numbers; image carries the 'where'."

### Carousel / slide cards (education)
- Before: "10-slide carousel about writing design docs."
- After: "4 cards at 1:1 (X max 4 images): 1 title + promise, 2–3 one step each with a mini example, 4 template outline. Same layout grid on every card; step number top-left at ≥ 64 px."

### Quote / framework card (solo consulting)
- Before: "Put my tweet on an image."
- After: "1:1, one line: 'Price the outcome, not the hours.' plus a 3-row mini framework underneath (Outcome → Metric → Price anchor). Handle small at bottom-left, not bottom-right."

### Editorial illustration (biotech explainer)
- Before: "AI image of science stuff."
- After: "Image prompt: flat 2-color illustration of a pipette robot pausing over a 96-well plate, one well highlighted; generous negative space top for a 5-word title; no text rendered by the model; no lab logos. Marked conceptual, not a real instrument photo."

## 4. X crop and aspect-ratio safe zones

| Layout | What the timeline shows (approx.) | Safe-zone rule |
|---|---|---|
| Single image 16:9 | Shown nearly in full | Keep key content within the central 90% |
| Single image 1:1 / 4:5 | Shown taller on mobile; may be cropped on some web views | Keep title in the middle 80% vertically |
| 2 images | Side by side, each cropped toward a tall rectangle | Center each image's key content; avoid text near left/right edges |
| 3 images | One tall left, two stacked right | Put the hero on image 1; images 2–3 need content centered |
| 4 images | 2×2 grid, each cropped toward 16:9-ish | Treat each as a thumbnail; one big label per image |

Crops change with clients and over time; when a crop matters, center critical content and tell the user to check the preview before posting. Never place critical text in the bottom-right overlay corner or within 64 px of any edge.

## 5. Mobile legibility checklist

- [ ] Title readable at phone width without zooming (roughly ≥ 40 px on a 1600-wide canvas)
- [ ] Body labels ≥ 24 px; ≤ 12 words per label
- [ ] ≤ 2 accent colors; contrast strong enough to read in dark and light mode
- [ ] One focal point; everything else muted
- [ ] Chart axes labeled with units; Y axis starts at 0 for bar charts
- [ ] Source line + date window + `n` on every data visual
- [ ] No logos you lack permission for; no private data, emails, or internal URLs

## 6. Tool routing

| Need | Tool | Note |
|---|---|---|
| Chart from CSV | Python `matplotlib` → PNG | Compute values from the file in code; print them for the brief |
| Flow / architecture | Mermaid → SVG → PNG (or matplotlib boxes) | Keep ≤ 8 nodes |
| Table / card / carousel | HTML or SVG template → PNG, or matplotlib text layout | Same grid across cards |
| Annotated screenshot | User-supplied screenshot + drawn callouts | Never fabricate a UI screenshot |
| Illustration | Image-generation prompt | Ask the model for no text; add text in a layout step |

Always verify dimensions and file size after rendering, then run `check_visual_spec.py`.

## 7. Alt text: weak vs strong

- Weak: "Chart."
- Strong: "Bar chart of weekly signups over 8 weeks. Weeks 1–5 stay between 40 and 55; week 6, after a pricing page change, jumps to 92 and stays above 80 through week 8. Source: product database export."

Alt text states type, structure, and takeaway, uses only real numbers, and stays ≤ 1,000 characters.

## 8. Failure modes and recovery

| If you see | Do this | Instead of |
|---|---|---|
| User asks to "make the numbers look better" | Offer honest framing (zero baseline, highlight one bar, add context) | Truncating the axis or inventing data |
| 6+ boxes and crossing arrows | Split into two diagrams or cut to the one flow the post is about | Shrinking the font |
| Carousel planned at 8+ slides | Cut to 4 or move steps into a thread with one image per post | Ignoring X's 4-image limit |
| Text-heavy card repeats the post | Keep only the framework or the number on the image | Duplicating copy |
| Low sample (`n < 3`) | Flag it on the image and in the brief, or wait for more data | Presenting a trend |
