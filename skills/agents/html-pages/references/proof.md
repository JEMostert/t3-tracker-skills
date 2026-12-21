# Proof

A page that shows a change works, claim by claim, for a reviewer or the
user before merge.

Sections:

1. **Hero:** what was proven, on which commit, with stat cards for checks
   passed, failed and skipped.
2. **Claims:** one card per claim from the issue or plan. Each card has a
   pass, fail or skipped badge, the evidence (screenshot, test name and
   result, command output excerpt) and one line on how it was checked.
3. **Not covered:** what wasn't proven and why, in red or amber cards.
   Never hide a gap.
4. **Setup:** commit, environment, test data, and anything changed to run
   the checks and restored afterwards.

Screenshots: crop to the relevant region, scale up, and outline the
evidence with [mark_screenshot.py](../scripts/mark_screenshot.py). Store
them in `shots/` next to the page.
