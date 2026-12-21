---
name: publish
description: Use when the user requests publication, “full stop”, “full send” or PR babysitting.
---

Follow project rules first. Questions about commands grant no permission.

- **Full stop** authorizes publishing the task branch and opening or updating its PR. Leave it open in the project's required draft state.
- **Full send** also authorizes merging the verified head once required checks and approvals pass, blockers are resolved and the branch is current.
- **Babysit** watches checks and feedback on request. Only fix, push or reply within existing permissions. Watching alone grants no merge authority.

Review the diff, exercise the change and fix confirmed regressions. Recheck after changes. Keep unrelated work out. Respect history and branch protections. At takeover and before pushing, prevent unintended automatic merges or queue entry. Stop if that cannot be ensured.

Use the repository template. Prefix GitHub bodies, comments and reviews written for the user with the completed note below.

```markdown
> [!NOTE]
> 🤖 **<model> responding on behalf of <GitHub login>**
```

Link published PRs in T3. The coordinator owns event watches and removes them before handoff. Recheck live head, draft status, reviews and checks. Report the PR link, outcome and remaining risks.
