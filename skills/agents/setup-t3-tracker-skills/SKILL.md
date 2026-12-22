---
name: setup-t3-tracker-skills
description: Use only when the user asks to "set up t3-tracker-skills" or explicitly requests installing or syncing these instructions and skills.
---

# Setup t3-tracker-skills

This repository is a **blueprint** meant to be copied into your own skills repo and customized — trim skills you do not want, adjust the rules to fit your workflow, and only link the repo you own.

To install your customized copy so a `git pull` updates every agent, find its local checkout first and use its absolute path as `$REPO`. Preserve existing edits.

Link each source to its target (relative sources are inside `$REPO`):

| Source                    | Target                           |
| ------------------------- | -------------------------------- |
| `CLAUDE.md`               | `~/.claude/CLAUDE.md`            |
| `AGENTS.md`               | `~/.codex/AGENTS.md`             |
| `AGENTS.md`               | `~/.gemini/AGENTS.md`            |
| `skills/agents/<name>`    | `~/.agents/skills/<name>`        |
| `~/.agents/skills/<name>` | `~/.claude/skills/<name>`        |
| `~/.agents/skills/<name>` | `~/.gemini/config/skills/<name>` |
| `skills/codex/<name>`     | `~/.codex/skills/<name>`         |

Codex reads `~/.agents/skills` itself. Antigravity reads `~/.gemini/AGENTS.md` and `~/.gemini/config/skills` by default. It also discovers `GEMINI.md` and `config/AGENTS.md`. Use the root `AGENTS.md` path in the table so T3 Code can mirror it when starting an Antigravity provider. See [Antigravity rules](https://antigravity.google/docs/rules/#global-rules).

Start a new Antigravity session in T3 Code after setup. On provider startup, T3 Code mirrors `~/.gemini/AGENTS.md` and `~/.gemini/config/skills` into its isolated provider profile under `~/.t3/userdata/providers/antigravity/<hash>/`.

If an existing profile still needs manual setup, link those paths to `AGENTS.md` and `config/skills` in the profile. A folder link keeps new skills visible there. If the profile already has a populated skills folder, keep it and add missing skill links by name. Sync again when your skill list changes. Keep profile-specific rules and skills in place and report conflicts.

When linking from `$REPO`, skip hidden folders and anything `.gitignore` ignores (such as `skills/codex/.system`). Leave app-managed target folders like `~/.codex/skills/.system` and `~/.claude/skills/synced` untouched; the apps manage them directly.

Rules:
- Create missing parent directories for targets. Let T3 Code create its own profiles. Leave correct links as they are.
- Inspect existing targets, including symlinks, before replacing them. Preserve differing files, directories and links in a unique sibling backup (timestamp plus suffix if needed). Never overwrite a backup.
- In each Antigravity skills folder, keep personal skills in place. Skip a shared link if its name is already in use by a personal skill and report the conflict. If the folder already links to the shared skills, leave that link in place. If it links to a different directory, preserve it and report the skipped target.
- Remove obsolete installation links only when their resolved target is inside `$REPO`'s managed skill directories. This includes dangling links and per-skill links through `~/.agents/skills` or `~/.gemini/config/skills`. Preserve unrelated skills and unknown real directories. Report ambiguity.
- On Windows, use directory junctions or copy if symlinks fail, and say which you used. Copies require another sync after repo updates.

For other agents (Gemini CLI, Cursor, opencode, ...), only when the user asks: find where that agent reads its global instructions and skills, link `AGENTS.md` and `~/.agents/skills` there the same way, and report the paths.

Verify that installed links resolve to the intended sources and removed skills leave no dangling managed links. In the Antigravity CLI, run `/skills` to see the loaded skills. To refresh the list in an open conversation, run `/skills reload`.

## Post-install in T3 Code (ask first)

After symlinks are verified, **stop and ask the user for permission** before touching their T3 Code workspace:

1. **Tracker thread** — Offer to launch and pin a new ungrouped **Tracker** thread (see [tracker](../tracker/SKILL.md)). Before creating it, ask the user to confirm:
   - where to keep `board.html` (outside Git, e.g. a local state or projects folder), and
   - their preferred live model policy for Tracker, delegates, and cross-presentation (never hardcode exact model IDs in the repo or starter rules).
2. **Existing open threads** — Offer to organize loose open threads into clean topic groups. Inspect and list the loose threads with a proposed grouping plan first (group names, icons, and colors). Never move, rename, snooze, or settle any thread without the user's explicit approval.

Summarize material replacements, backups and skipped targets, plus any pending T3 Code onboarding choices. Include full paths when useful.
