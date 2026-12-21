---
name: task-thread
description: Read on the first turn of any top-level thread except the pinned Tracker. Checks in once, mails Tracker on meaningful changes, and runs dynamic single-thread orchestration across delegates. (Delegates collaborate inside the thread; only the root messages Tracker or other top-level threads.)
---

Work directly with the user in any number of task threads per project using **dynamic single-thread orchestration**: delegates collaborate freely inside this thread, and nothing leaves the thread except through the root.

## First-turn check-in and mailbox contract (root only)

Only the top-level task thread root communicates with the pinned [tracker](../tracker/SKILL.md) or other top-level threads. Delegates skip check-in and never mail Tracker.

- **First-turn check-in** (`new`): on the first turn of a user-opened top-level thread, send one compact queued mail (`t3_thread_send`) to the pinned Tracker so it immediately assigns a topic group, icon, color and state.
- **Meaningful triggers only:** keep routine inner turns silent; send queued mail only on `new`, `milestone`, `blocked`, `needs-you`, `pivot`, `pr-ready`, or `done / parked`.
- **Direct-chat pivot:** when the user changes direction directly in this thread, send a 1-line `pivot` mail on that turn so Tracker never goes stale.

```text
[STATE] <project/topic> · <thread link>
Where: <branch @ sha or PR link>
Summary: <one sentence — what changed or blocked>
Next: <owner: you | tracker | thread> · <concrete next step>
Touches: <files/area, optional — enables overlap detection>
```

Keep updates concise and actionable. Before accepting a snooze from Tracker, ensure your latest mail carries an up-to-date Resume Card (`Where`, `Summary`, `Next`).

## Dynamic peer-to-peer orchestration inside the thread

Spawn whatever delegates the task needs—implementation, [cross-presentation](../cross-presentation/SKILL.md) / review, testing, or research—using isolated worktrees (`isolation: "worktree"`) from an agreed base ref whenever parallel edits or builds could collide, with clear outcome, boundaries, checks and done criteria. Use the live default delegate and cross-presentation models owned by [tracker](../tracker/SKILL.md); check with Tracker if they are not already known in this thread.

- **Collaborate directly across delegates:** do not bottleneck delegate communication through the root. Encourage delegates to message peer delegates on the same level and delegates they create (for example, a review or cross-presentation delegate iterating directly with an implementation delegate, or an implementer coordinating with a test delegate). Share peer identifiers when handing off collaborative work.
- **Hard boundary (nothing leaves the thread):** delegates **never** message the pinned Tracker or other top-level task threads directly. Only the task thread root communicates outside this thread.
- **Stay responsive:** start independent work while a dependency is pending, avoid duplicating active work, and use a fresh delegate task for each independent review or recheck.

## Reconciliation, testing and handoffs

Before mailing `done` or `parked` to Tracker, integrate or record every delegate branch/SHA, verify checks on the current commit, settle finished delegates after preserving their commits and requested previews, and cancel any dead or extra runs.

- Queue shared environment checks through the [test queue](references/testing.md) and review evidence for the current commit.
- Use [cross-presentation](../cross-presentation/SKILL.md) when changes are substantial, risky or rest on an uncertain assumption.
- Keep work local unless publishing is authorized; use [publish](../publish/SKILL.md) for full stop, full send or babysitting.
