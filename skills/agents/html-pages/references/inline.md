# Inline

A visual inside a reply, shown with `html_render` above the text.

Use it when a bespoke visual reveals something hard to see in prose—such as a topology, bottleneck, ratio, state flow or tradeoff across options. Skip it for routine updates and straightforward checklists.

- **One visual, one point:** lead with the conclusion and let a single focused SVG carry the explanation.
- **Pick a fitting pattern:** draw inspiration from [examples.html](examples.html) (Orbital, Blueprint, Swiss Ratios, Branch Tree, Subway Map, Bauhaus, Risograph, Live Gauge, Storyboard, Spatial Zones) instead of defaulting to a card grid or stat strip.
- **Match T3's theme:** use `:root` host variables (`--card`, `--foreground`, `--muted-foreground`, `--border`, `--accent`, `--chart-1..6`, `--radius`, `--font-sans`, `--font-mono`) and leave `html`, `body` and the outer wrapper with no background color, outer card or border.
- **Height & responsiveness:** run `html_preview` in light and dark mode plus phone width first, then render at `contentHeight`.
- **Text after it:** only what the visual doesn't show, in one to three lines, plus next steps when work is done. Don't narrate the diagram.

For charts, follow a chart or dataviz skill if one is available.
