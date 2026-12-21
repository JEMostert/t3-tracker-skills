# Style

Visuals should feel crafted for the specific idea—never like a recycled webpage template. Lead with the picture, match the host theme cleanly, and keep text brief and anchored to what the reader is looking at.

## Visual-first, not boilerplate

- **Pick the right shape for the idea:** open [examples.html](examples.html) for 10 theme-aligned visual patterns (**Orbital**, **Blueprint**, **Swiss Ratios**, **Branch Tree**, **Subway Map**, **Bauhaus**, **Risograph**, **Live Gauge**, **Storyboard**, **Spatial Zones**). Adapt or combine shapes freely instead of forcing every answer into the same layout.
- **Bespoke inline SVGs first:** draw the actual mechanism, topology, ratio, timeline, gauge or spatial layout directly in inline SVG rather than defaulting to generic card grids, boilerplate stat strips or prose webpages.
- **No rigid visual clichés:** avoid grid-paper backgrounds, mandatory gradient headlines, emoji-prefixed headings, fixed four-stat rows, and heavy drop shadows. Let typography, spacing, clean borders and SVG composition carry the hierarchy.

## Theme matching (mandatory)

- **Inline visuals (`html_render`) and embedded artifacts** MUST use T3 Code's host CSS variables on `:root` with zero hardcoded off-brand background or card colors:
  - Surfaces & borders: `--background`, `--card`, `--muted`, `--secondary`, `--border`, `--ring`
  - Text & accents: `--foreground`, `--muted-foreground`, `--primary`, `--accent`, `--destructive`, `--warning`, `--success`, `--info`
  - Series & SVG palette: `--chart-1` through `--chart-6`
  - Shape & typography: `--radius`, `--font-sans`, `--font-mono`
  - Leave `html`, `body` and the outer wrapper without a page background color, outer card, border or extra side padding so inline visuals sit natively on the thread canvas.
- **Standalone HTML files** MUST default to **system light/dark** using `<meta name="color-scheme" content="light dark">`, `color-scheme: light dark`, and `@media (prefers-color-scheme: dark)`. Never force dark mode. Define neutral light/dark fallback tokens via `var(--card, var(--fb-card))` (as in [assets/page.html](../assets/page.html) and [examples.html](examples.html)) so the same document adapts seamlessly both standalone in a browser and embedded inside T3 Code.

## Anti-word-vomit

- **Short, plain human-readable notes** anchored straight to the visual: a crisp conclusion headline, concise labels inside the SVG, and at most a few one-line callouts or a single plain-language caption (~15 words).
- Explain in everyday words; skip jargon and internal code names unless the reader uses them.
- Keep density calm: roughly 3–7 focal elements per visual. If a note needs two sentences, tighten it or let the diagram show it instead.

## Calm explanatory motion

- Animate only what clarifies meaning: a flow signal traveling a wire, a slow planetary orbit, a gliding token along a route, a gentle analog needle sweep, or a live state transition.
- Loop calmly (about 2–4 seconds for pulses/flows; slower for rotations).
- **Instant full-contrast first paint:** never hide initial content behind `opacity: 0` entry animations or scroll-reveal traps.
- Always disable motion cleanly under `@media (prefers-reduced-motion: reduce)`.

## Responsive & self-contained layout

- Fluid widths and zero horizontal scroll at phone width (`~390px`); multi-column splits and note rows collapse cleanly to one column on narrow viewports.
- Inline visuals give charts fixed pixel heights and never set `vh` or `height: 100%` on `html` or `body`.
- Keep every page self-contained with inline CSS, SVG and JS (zero external scripts, fonts or CDN links). Local screenshots sit next to the page with relative paths.
