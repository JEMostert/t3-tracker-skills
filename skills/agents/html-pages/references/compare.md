# Compare

Side-by-side screenshots of every visible difference between two versions,
usually `master` (left) and a branch (right).

1. **Set up two environments** on the two commits with the same data and
   user. Note anything you switch, such as module settings, and restore it.
2. **Walk every screen the change touches**, per scenario (for example each
   setting on and off, plus one all-defaults control where nothing should
   differ). Capture both sides at the same size in your own browser tabs.
3. **Crop, zoom and outline** each difference with
   [mark_screenshot.py](../scripts/mark_screenshot.py): crop to the region,
   scale so text reads easily, draw a red outline and an optional short
   red label.
4. **Build the page:** one section per scenario, one card per difference
   with a caption ("Source: … / Branch: …") and the two images side by
   side, stacking on narrow screens. Clicking an image opens it full size.
5. **List gaps:** screens you couldn't capture and why.

Images go in `shots/` next to the page; remove superseded shots when you
regenerate.
