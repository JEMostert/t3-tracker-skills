<div align="center">

# t3-tracker-skills

**One calm pinned Tracker. Any number of task threads. A live local `board.html`.**

A small, public blueprint for the **Tracker** + **task-thread** + `board.html` workflow in [T3 Code](https://github.com/pingdotgg/t3code), plus a handful of optional companion skills.

[Workflow Guide](docs/t3-workflow.html) · [Local Docs](docs/index.html) · [Core Skills](#skills) · [Install](#install) · [Credits](#credits--further-reading)

<br>

<img src="assets/t3-tracker-mockup.png" alt="Mockup painting of the T3 Code interface with a pinned Tracker sidebar, queued mailbox updates, and the Forest-themed board.html live status board" width="100%">

<sub>Sanitized interface mockup painted procedurally with LoomScript. All projects, groups, and hosts shown are fictional.</sub>

</div>

<br>

> **Don't use this repo as-is.** Treat it as a starting blueprint: copy the pieces you like into your own skills repo, **delete the skills you don't want** (such as `html-pages`, `cross-presentation`, or `publish`), and rewrite the rules and example areas to match your own workflow and taste.

## The three-pane loop

Look at the mockup above — that is the whole idea in one screen:

1. **Left — Calm topic sidebar (`tracker`)**
   Instead of dumping threads into standing machine buckets, **one pinned Tracker thread** organizes everything into color-coded **T3 Code topic groups** (like *Web App*, *Games*, *CLI Tools*) and handles **symmetric focus switching** (e.g. wake *work* and snooze *personal*, or vice versa). Multi-machine setups use T3 Code's built-in `t3_environment_links` — no separate machines manifest file needed.
2. **Center — Queued mailbox, not micromanagement (`task-thread`)**
   You chat directly in as many task threads per project as you want. Each root thread sends one compact `new` check-in mail to Tracker on turn one, then stays quiet on routine turns and only sends queued mail on meaningful triggers (`milestone`, `blocked`, `needs-you`, `pivot`, `pr-ready`, `done / parked`). Inside a thread, delegates collaborate peer-to-peer in isolated worktrees — nothing leaves the thread except through the root.
3. **Right — Local, self-contained `board.html`**
   Updated atomically via `board.py` and kept out of Git. It renders an **Open Balance** donut, an interactive **Thread Flow** graph, **T3 Code group radar tiles**, and **Group Notifications** cards with one-click jumps straight back to the thread waiting on you.

Read the full walkthrough in [docs/t3-workflow.html](docs/t3-workflow.html).

## Install

The **recommended way to install** is to paste the prompt below into a **non-project (scratch) thread in T3 Code**:

1. **Clone or fork and trim to taste.** Copy what you want into your own skills repo, remove skills you don't need, and adjust the starter rules and example areas to fit your setup.
2. **Paste this starter prompt into a non-project thread in T3 Code** (no project attached — just point it at your local repo path or fork URL):

   ```text
   Set up my t3-tracker-skills repo from <path-or-url-to-your-repo>.
   Follow skills/agents/setup-t3-tracker-skills/SKILL.md to link the instructions and skills as symlinks, preserving anything I already have.
   After verifying the links, stop and ask my permission before:
   1. creating and pinning a new ungrouped Tracker thread (ask where to store board.html outside Git and my preferred live model policy for Tracker, delegates, and cross-presentation — don't hardcode model IDs), and
   2. organizing existing open threads (list loose threads and propose topic groups, icons, and colors first; don't move, rename, snooze, or settle anything until I approve).
   ```

   The [setup-t3-tracker-skills](skills/agents/setup-t3-tracker-skills/SKILL.md) skill links every path in the [Layout](#layout) table as **symlinks** so a `git pull` updates all your agents at once, backs up anything it replaces, and leaves app-managed folders (`~/.codex/skills/.system`, `~/.claude/skills/synced`) and your personal skills untouched.
3. **Finish T3 Code onboarding (ask first).** After linking the skills, the agent should **ask your permission** before making any changes to your T3 Code workspace:
   - **Create and pin a new ungrouped Tracker thread** — confirming where to store `board.html` (outside Git) and which preferred models you want Tracker to use for itself, delegates, and cross-presentation (never hardcoding exact model IDs in the repo).
   - **Organize existing open threads into clean topic groups** — listing loose threads and proposing topic groups, icons, and colors first, and waiting for your approval before moving, renaming, snoozing, or settling anything.

```sh
# Optional: try the local board helper right away
python3 skills/agents/tracker/board.py board.html init personal
python3 skills/agents/tracker/board.py board.html report my-app task-1 \
  '{"title":"Billing dashboard","group":"Web App","groupColor":"sky","groupIcon":"app-window","state":"building"}'
```

## Recommended Tracker models (current snapshot)

Tracker doesn't need your heaviest coding model — it mainly routes queued mail, organizes sidebar groups, detects overlaps, and keeps `board.html` up to date, so **fast + cheap + reliable** beats max reasoning.

| Subscription / family | Current pick | Why |
| --- | --- | --- |
| **Gemini** *(my daily driver)* | **Helium (Medium)** | Fast, cheap, and plenty smart for organizing threads and reconciling `board.html`. |
| **Claude** | **Opus 5.5 (Medium)** | Strong instruction following and clean context brokering across many threads. |
| **OpenAI / ChatGPT** | **Any GPT Sol model** | Snappy and capable for routing mail, checking overlaps, and keeping state accurate. |

> Treat this list as a **dated snapshot, not hardcoded rules**. The whole point of this blueprint is that **Tracker owns the live model policy** — never hardcode exact model IDs inside your skills or `AGENTS.md`, and swap models freely as newer/cheaper ones land.

## Layout

| Path | What it is | Installed at |
| --- | --- | --- |
| `CLAUDE.md` | Starter global instructions for Claude Code | `~/.claude/CLAUDE.md` |
| `AGENTS.md` | Starter global instructions for Codex and Antigravity | `~/.codex/AGENTS.md` and `~/.gemini/AGENTS.md` |
| `skills/agents/<name>` | Skills for every agent | `~/.agents/skills/<name>`, linked from `~/.claude/skills/<name>` and `~/.gemini/config/skills/<name>` |
| `skills/codex/<name>` | Codex-only skills (when present) | `~/.codex/skills/<name>` |
| `assets/` | Rendered LoomScript interface mockup PNG (`t3-tracker-mockup.png`) | — |
| `docs/` | One generated HTML page per skill, an index and the T3 workflow guide | — |

## Skills

### Core workflow

| Skill | Use it for |
| --- | --- |
| [tracker](skills/agents/tracker/SKILL.md) | Organize T3 threads, group and snooze contexts, broker cross-thread context, own the live model policy and maintain `board.html` |
| [task-thread](skills/agents/task-thread/SKILL.md) | Check in once with Tracker, mail meaningful updates and orchestrate peer delegates inside the thread |

### Optional companions (keep or delete to taste)

| Skill | Use it for |
| --- | --- |
| [cross-presentation](skills/agents/cross-presentation/SKILL.md) | Present what changed and why, then ask another model for an independent review |
| [html-pages](skills/agents/html-pages/SKILL.md) | Show comparisons, progress and interactive explanations with inline SVG and HTML |
| [publish](skills/agents/publish/SKILL.md) | Full stop leaves a draft PR open, full send authorizes merging, babysit watches checks and feedback |

### Setup

| Skill | Use it for |
| --- | --- |
| [setup-t3-tracker-skills](skills/agents/setup-t3-tracker-skills/SKILL.md) | Install or sync your customized copy of these instructions and skills as symlinks |

## Changing things

- Keep `CLAUDE.md` and `AGENTS.md` identical and minimal. Put task details in the relevant skill.
- Start every description of a skill the agent may start with "Use when", "Use only", or "Read on", and keep `: ` out of unquoted descriptions so the YAML stays valid.
- Never hardcode model IDs, personal paths, hostnames, emails, or environment UUIDs in this repo. [Tracker](skills/agents/tracker/SKILL.md) owns the live model policy.
- [tests/test_repo.py](tests/test_repo.py) enforces a **strict tracked-file allowlist**, generic leak checks (UUIDs, emails, home paths, private IPs, tokens, model IDs), and noreply commit identities — with zero personal strings committed inside the test file.
- Keep any personal denylist strictly **outside Git** (for example `~/.config/git/public-denylist.txt`) and enforce it with a local `.git/hooks/pre-push` hook, paired with GitHub Secret Scanning / Push Protection and `.github/workflows/check.yml` (`gitleaks` on full history).
- After any change, run `python3 scripts/build_docs.py` to rebuild the skill pages and the index, then `python3 -m unittest discover -s tests` to verify links, docs, the board helper, and allowlist/leak checks.
- `docs/t3-workflow.html` is the one hand-written page; every other page in `docs/` is generated from the skills and this README.

For manual skill-selection sanity checks, see [skill prompts](tests/skill_prompts.md) and [expected outcomes](tests/skill_expectations.md).

## Credits & Further Reading

This blueprint was shaped by ideas from across the community. If you want to go deeper or pull in skills intentionally left out of this repo:

- **Matt Pocock's skills** — [github.com/mattpocock/skills](https://github.com/mattpocock/skills) (`test-design`, `grill-me`, `grill-with-docs`, and more). Not bundled here — install them straight from upstream if you want them.
- **Theo's skills** (`t3dotgg`) — [github.com/t3dotgg/tstack](https://github.com/t3dotgg/tstack) (inspiration for `full-send` / `full-stop` / `babysit-pr` PR workflows).
- **OpenAI Codex plugins & skills** — [github.com/openai/plugins](https://github.com/openai/plugins) (note that `openai/skills` is deprecated) and [github.com/openai/codex](https://github.com/openai/codex).

## License

MIT — see [LICENSE](LICENSE).
