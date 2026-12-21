# Proactive work (example area rules)

`personal` and `work` are example area names supported by [board.py](board.md) — rename or replace them to match how you split your own contexts.

## Personal (example: time-boxed experiments)

Choose an opportunity grounded in a goal or recurring friction. Reserve one experiment per active project before dispatch. Include setup, build and checks in the 30 minutes. Use the ID and UTC deadline printed by the [board helper](board.md).

```sh
python3 "$board" board.html start "$project" "Preview grouped windows"
python3 "$board" board.html report "$project" "$id" "$evidence_json"
python3 "$board" board.html finish "$project" "$id" "Open the local preview"
python3 "$board" board.html review "$project" "$id" keep
```

Send the deadline and goal to the task thread for a runnable prototype. Use `report` to attach the T3 Code `group` (`groupColor`, `groupIcon`), branch, commit, thread/manager link and preview `url` or local `artifact` path. Put launch instructions and limitations in the finish description, including an incomplete attempt. Only the user's review unlocks another experiment. Use `keep` to continue testing on that branch, `pass` to park it. A change request continues the same branch as requested work.

## Work (example: assigned issue fixes)

At kickoff, relevant reports and checkpoints, look for open issues assigned to the user in your project's issue tracker. Restrict proactive work to a clear, small, verifiable fix. Defer ambiguous, sensitive, migration-heavy or blocked work. Check discussion, current ownership, dependencies, linked PRs and existing tasks across threads. Skip work already underway.

Choose a free compatible environment before dispatch. Record the issue once and send the task thread the issue link, acceptance criteria and local-only scope. Have ownership rechecked before work and handoff. If reassigned, pause and preserve progress. Prepare a tested commit in that clone's worktree. Leave the remote host unchanged until authorized. No unsolicited features here.
