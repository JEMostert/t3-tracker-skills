# Status

A board of several things in flight: PRs, review rounds, CI checks,
delegates or tasks.

- **Hero:** the one-line state ("2 of 3 ready, one waits on approval").
- **Route:** each item as a row of steps (built → reviewed → checks →
  approved → merged) with done ticks, a glowing current step and red badges
  for blockers.
- **Blockers:** one card per blocker with who or what can unblock it.

Build it from live data you just read (`gh`, PR tools, task status) and
show when it was read. Regenerate instead of editing by hand.
