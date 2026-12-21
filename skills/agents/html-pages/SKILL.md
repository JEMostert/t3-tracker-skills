---
name: html-pages
description: Use when a visual would clarify a complex relationship, tradeoff, trend or workflow, or when asked for a diagram, HTML page, visual proof, comparison page or status board.
---

# HTML pages

Identify the question the visual answers. Use plain text for routine updates, simple lists and short explanations. A multi-part request alone is no reason to render a page. For a visual reply, lead with the conclusion and keep essential limitations in chat.

Default to **creative, visual-first artifacts**—bespoke inline SVGs, calm explanatory motion, and short plain notes anchored directly to the picture. Never default to generic webpages, boilerplate card grids, grid-paper backgrounds, gradient titles or forced dark mode.

## Lead with visual patterns

Browse the 10-pattern gallery in [references/examples.html](references/examples.html) (**Orbital**, **Blueprint**, **Swiss Ratios**, **Branch Tree**, **Subway Map**, **Bauhaus**, **Risograph**, **Live Gauge**, **Storyboard**, **Spatial Zones**) and pick or adapt whichever visual shape best clarifies the subject.

## Pick the format

| Type | Use for | Read |
| --- | --- | --- |
| Inline | Visual inside a reply: diagram, flow, comparison, gauge or small map | [inline](references/inline.md) |
| Explainer | How-it-works or plan page with bespoke SVG or live interactive demo | [explainer](references/explainer.md) |
| Proof | Evidence a change works: claims, checks, screenshots | [proof](references/proof.md) |
| Compare | Before and after (`master` vs branch) with zoomed, outlined screenshots | [compare](references/compare.md) |
| Status | Board of PRs, reviews, checks or tasks | [status](references/status.md) |

Every visual follows [style](references/style.md). Standalone pages start from the system light/dark shell in [assets/page.html](assets/page.html).

## Steps

1. **Choose the visual shape and format:** pick a fitting pattern from [examples.html](references/examples.html) and read [style](references/style.md) plus the format reference above.
2. **Match the theme always:** inline visuals (`html_render`) and embedded artifacts MUST use the host's CSS theme variables (`--background`, `--card`, `--foreground`, `--muted-foreground`, `--border`, `--accent`, `--chart-1..6`, `--radius`, `--font-sans`, `--font-mono`) with zero off-brand background or card colors. Standalone pages default to system light/dark (`<meta name="color-scheme" content="light dark">` + `@media (prefers-color-scheme: dark)`).
3. **Use real content only:** what you read, ran or measured. Mark estimates explicitly. Title with the conclusion, not the topic, and keep prose short and anchored to the visual.
4. **Build it:** keep CSS, SVG and JS self-contained inline. Wrap calm explanatory motion in `@media (prefers-reduced-motion: reduce)` and render at full contrast immediately (no initial `opacity: 0` fade trap). Run proof and compare screenshots through [scripts/mark_screenshot.py](scripts/mark_screenshot.py).
5. **Check it:** in T3, run `html_preview` in both **light** and **dark** appearance and at phone width (`~390px`); fix console errors, contrast and overflow. Because `html_preview` loads local images only from absolute paths, preview screenshot pages via a temporary copy with absolute image paths while keeping relative paths in the saved page.
6. **Show it:** inline uses `html_render` at the preview's `contentHeight`. Standalone pages give the file path and show the key visual inline with `html_render`. Use the T3 browser only for requested browser work.

## Where the reader is

`html_render` shows only in your own thread. For `t3_thread_send` or delegate reports, put a Markdown table or small diagram directly in the message. For an image to post elsewhere, write a `.png` and give its path.

Keep plain text for one-fact answers, yes/no replies, or when the user asks for text. Delegate and reviewer reports keep their required evidence format.
