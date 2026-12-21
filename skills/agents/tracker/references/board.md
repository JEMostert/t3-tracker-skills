# Area board

Use a distinct tracker directory per area. On Linux or macOS with Python 3.10+, run from that directory. Keep local boards out of Git via the checkout's local exclude file.

```sh
board="$HOME/.agents/skills/tracker/board.py"
python3 "$board" board.html init personal
python3 "$board" board.html manager "$project" '{"env":"machine","thread":"t3-thread://…","branch":"main"}'
python3 "$board" board.html report "$project" "$id" '{"title":"Window groups","group":"Apps & Desktop","groupColor":"sky","groupIcon":"app-window","state":"building","checkpoint":"2027-01-01T10:00:00Z"}'
python3 "$board" board.html due
python3 "$board" board.html hide "$project"
python3 "$board" board.html restore "$project"
```

Use `board.html` (or any existing recognized board filename such as `index.html`; `board.py` accepts any filename). Use `init personal` or `init work` as example area names (adapt them to your own contexts). Initialize or upgrade a recognized board in place. Group live threads and notifications under **T3 Code groups** (`groups` metadata plus per-task `group`, `groupColor`, and `groupIcon` matching the sidebar topic groups) rather than raw project names; when `group` is omitted, the board falls back to `project`. If splitting an old single board, preserve the original and reconcile entries by project, environment and thread link before activating each new board. Use unique stable project keys per checkout. Match the [template](../assets/board.html) for fields and states. Patches merge into one row. Record branch, SHA, thread/manager link, group and next step. Clear resolved asks and checkpoints explicitly. Keep the latest issue and PR details current on reports and reconcile active work on resume.

For a new project, use `t3_project_create` and launch its requested manager with `t3_thread_launch`. Verify the target T3 project, environment and checkout before launching or adopting a manager. Route follow-ups via `t3_thread_send`. Use the user's current settings. Send the tracker link and area with the brief. If a folder already exists, preserve it and resolve the collision. Keep private context within its area.

## Checkpoints

Agree on an observable next result and timezone-aware time with the manager. Bind a T3 `schedule_task` to this tracker using `bindToCurrentThread` and a one-time schedule with `runAt` set to the earlier checkpoint or experiment deadline. Record the schedule ID in the task. Replace or disable it when the task changes. If scheduling is unavailable, report the gap. A board alone cannot wake a thread.

On wake, run `due` and check the current task, manager and worker evidence. Ignore superseded alarms. For a missed checkpoint, send one targeted question or known resolution to the manager and agree a new time. Avoid duplicate nudges and blind restarts. At an experiment deadline have the manager stop the worker and preserve its result. On restart recover missing alarms from active tasks. Keep threads with unresolved questions, running checks or unsaved work open.
