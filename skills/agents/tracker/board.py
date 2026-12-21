"""Atomic updates to one area board. No network or thread side effects."""
import argparse
import fcntl
import json
import os
import re
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from uuid import uuid4

TEMPLATE = Path(__file__).with_name("assets") / "board.html"
DATA = re.compile(r'<script type="application/json" id="board-data">(.*?)</script>', re.S)


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("init").add_argument("area", choices=["personal", "work"])
    sub.add_parser("due")
    for action in ("start", "finish", "review", "hide", "restore", "report", "manager"):
        cmd = sub.add_parser(action)
        cmd.add_argument("project")
        if action in ("report", "finish", "review"):
            cmd.add_argument("id")
        if action in ("report", "manager"):
            cmd.add_argument("patch", type=json.loads)
        if action in ("start", "finish"):
            cmd.add_argument("description")
        if action == "review":
            cmd.add_argument("decision", choices=["keep", "pass"])
    return parser.parse_args()


def instant(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise SystemExit("Checkpoint needs a timezone")
    return dt


def update(data, args, now):
    action = args.action
    if action == "init":
        if data.get("area", args.area) != args.area:
            raise SystemExit("Use a separate board for each area")
        data["area"] = args.area
        return
    if data.get("area") not in ("personal", "work"):
        raise SystemExit("Initialize this area first")
    tasks = data.setdefault("tasks", [])
    hidden = data.setdefault("hiddenProjects", [])
    if action == "due":
        for task in tasks:
            if task["project"] in hidden or task["state"] == "done":
                continue
            for field in ("deadline", "checkpoint"):
                if task.get(field) and instant(task[field]) <= now:
                    print(task["project"], task["id"], field, task[field])
                    break
        return
    project = args.project
    current = [t for t in tasks if t["project"] == project]
    if action == "restore":
        if project in hidden:
            hidden.remove(project)
        return
    if project in hidden:
        raise SystemExit("Project retired. Restore it first.")
    if action == "hide":
        if any(t["state"] != "done" or t.get("experiment") in ("running", "pending") for t in current):
            raise SystemExit("Project still has active work")
        hidden.append(project)
        return
    if action in ("manager", "report"):
        if not isinstance(args.patch, dict) or set(args.patch) & {"id", "project", "experiment", "deadline"}:
            raise SystemExit("Invalid patch")
        if args.patch.get("checkpoint"):
            instant(args.patch["checkpoint"])
        if action == "manager":
            rows = data.setdefault("managers", [])
            key = {"project": project}
        else:
            rows = tasks
            key = {"project": project, "id": args.id}
        row = next((r for r in rows if all(r.get(k) == v for k, v in key.items())), None)
        if row is None:
            row = dict(key)
            if action == "report":
                row["state"] = "queued"
            rows.append(row)
        if row.get("experiment") in ("running", "pending"):
            if args.patch.get("state") == "done" or (row["experiment"] == "pending" and
                                                     {"state", "waitingOn"} & args.patch.keys()):
                raise SystemExit("Use finish and review to close an experiment")
        row.update(args.patch, updated=now.isoformat())
        return
    if data["area"] != "personal":
        raise SystemExit("Experiments are personal only")
    active = next((t for t in current if t.get("experiment") in ("running", "pending")), None)
    if action == "start":
        if active:
            raise SystemExit("Finish and review the previous experiment first")
        task = dict(project=project, id="experiment-" + uuid4().hex, title=args.description,
                    state="building", experiment="running", updated=now.isoformat(),
                    deadline=(now + timedelta(minutes=30)).isoformat())
        tasks.append(task)
        print(json.dumps(task))
    elif not active or active["id"] != args.id:
        raise SystemExit("This experiment is no longer active")
    elif action == "finish" and active["experiment"] == "running":
        active.update(experiment="pending", state="reviewing", waitingOn="You: Review experiment",
                      next=args.description, updated=now.isoformat(), checkpoint=None, deadline=None)
    elif action == "review" and active["experiment"] == "pending":
        keep = args.decision == "keep"
        active.update(experiment=args.decision, state="building" if keep else "done",
                      waitingOn="", next="Finish testing on this branch" if keep else "",
                      updated=now.isoformat())
    else:
        raise SystemExit("No matching experiment in this state")


def main():
    args = arguments()
    path = args.board.absolute()
    if path.resolve() == TEMPLATE.resolve() or path.is_symlink():
        raise SystemExit("Use a separate regular board file")
    directory = os.open(path.parent, os.O_RDONLY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        template = TEMPLATE.read_text()
        html = path.read_text() if path.exists() or args.action != "init" else template
        match = DATA.search(html)
        if not match or not re.search(r'<meta name="generator" content="t3-tracker board"', html):
            raise SystemExit("Refusing to overwrite an unrelated file")
        data = json.loads(match[1])
        now = datetime.now(timezone.utc)
        update(data, args, now)
        if args.action == "due":
            return
        data["updated"] = now.isoformat()
        encoded = json.dumps(data, ensure_ascii=False, indent=2).replace("<", r"\u003c")
        if args.action == "init":
            html = template
            match = DATA.search(html)
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w") as out:
            out.write(html[:match.start(1)] + "\n" + encoded + "\n" + html[match.end(1):])
        os.replace(out.name, path)
    finally:
        os.close(directory)


if __name__ == "__main__":
    main()
