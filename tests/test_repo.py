"""Repo-wide consistency, allowlist, and generic public-safety checks.

Run with: python3 -m unittest discover -s tests

This file intentionally contains ZERO personal strings, hostnames, emails, or
private repo names. Keep any personal denylist strictly outside Git (for
example in ~/.config/git/public-denylist.txt) and enforce it with a local
pre-push hook.
"""

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills" / "agents"
sys.path.insert(0, str(ROOT / "scripts"))
import build_docs  # noqa: E402

SKILL_NAMES = sorted(p.name for p in SKILLS.iterdir() if p.is_dir())
TEXT_EXTENSIONS = (".md", ".html", ".py", ".sh", ".yaml", ".yml", ".css", ".rs")
TEXT_EXACT = {".gitignore", "LICENSE"}
BINARY_ALLOWLIST = {"assets/t3-tracker-mockup.png"}

ALLOWED_EXACT = {
    ".github/workflows/check.yml",
    ".gitignore",
    "AGENTS.md",
    "CLAUDE.md",
    "LICENSE",
    "README.md",
    "assets/t3-tracker-mockup.png",
    "docs/style.css",
    "docs/t3-workflow.html",
    "scripts/build_docs.py",
    "tests/skill_expectations.md",
    "tests/skill_prompts.md",
    "tests/test_repo.py",
    "tests/test_tracker.py",
}
ALLOWED_PATTERNS = (
    re.compile(r"^docs/[a-z0-9-]+\.html$"),
    re.compile(r"^skills/agents/(?:tracker|task-thread|html-pages|cross-presentation|publish|setup-t3-tracker-skills)/[A-Za-z0-9._/-]+$"),
)

NOREPLY_EMAIL = re.compile(r"^(?:\d+\+)?[A-Za-z0-9-]+@users\.noreply\.github\.com$")
GENERIC_LEAKS = {
    "UUID or environment ID": re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.IGNORECASE),
    "email address": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "hardcoded user home path": re.compile(r"(?:/home/[A-Za-z0-9._-]+|/Users/[A-Za-z0-9._-]+|/Volumes/[A-Za-z0-9._-]+|C:\\Users\\[A-Za-z0-9._-]+)"),
    ".local hostname": re.compile(r"\b[A-Za-z0-9-]+\.local\b", re.IGNORECASE),
    "private or tailnet IPv4": re.compile(
        r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3})\b"
    ),
    "hardcoded model ID": re.compile(
        r"\b(?:gpt-\d[\w.-]*|claude-(?:opus|sonnet|haiku)-?\d[\w.-]*|claude-\d[\w.-]*|gemini-\d[\w.-]*)\b",
        re.IGNORECASE,
    ),
    "token or private key": re.compile(
        r"(?:\bgh[pousr]_[A-Za-z0-9]{20,}|\bgithub_pat_[A-Za-z0-9_]{20,}|\bsk-[A-Za-z0-9_-]{16,}|\bAIza[0-9A-Za-z_-]{20,}|\bxox[abprs]-[A-Za-z0-9-]+|\bAKIA[0-9A-Z]{16}|-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----)"
    ),
    "thread deep link with ID": re.compile(r"t3-thread://v2/[0-9a-f-]{8,}", re.IGNORECASE),
}


def tracked_files() -> list[str]:
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [line for line in out.splitlines() if line]


def own_text_files():
    """Tracked text files this repo maintains."""
    for rel in tracked_files():
        if not rel.endswith(TEXT_EXTENSIONS) and rel not in TEXT_EXACT:
            continue
        path = ROOT / rel
        if path.exists():
            yield path


def is_allowed_path(rel: str) -> bool:
    if rel in ALLOWED_EXACT:
        return True
    return any(pattern.fullmatch(rel) for pattern in ALLOWED_PATTERNS)


class Safety(unittest.TestCase):
    def test_tracked_files_match_allowlist(self):
        unexpected = [rel for rel in tracked_files() if not is_allowed_path(rel)]
        self.assertEqual(
            unexpected,
            [],
            "unexpected tracked file(s); add only intentional public blueprint files to ALLOWED_EXACT/ALLOWED_PATTERNS",
        )
        loom_sources = [rel for rel in tracked_files() if rel.endswith((".loom", ".loom.rs"))]
        self.assertEqual(loom_sources, [], "keep LoomScript source files private")

    def test_only_allowlisted_binary_files(self):
        unexpected = [
            rel
            for rel in tracked_files()
            if not rel.endswith(TEXT_EXTENSIONS) and rel not in TEXT_EXACT and rel not in BINARY_ALLOWLIST
        ]
        self.assertEqual(unexpected, [], "unexpected non-text/binary file(s) tracked")

    def test_no_generic_leaks(self):
        hits = []
        for path in own_text_files():
            if path.name == "test_repo.py":
                continue
            for line_no, line in enumerate(path.read_text().splitlines(), 1):
                for label, pattern in GENERIC_LEAKS.items():
                    if pattern.search(line):
                        hits.append(f"{path.relative_to(ROOT)}:{line_no} [{label}]")
        self.assertEqual(hits, [], "remove generic sensitive/host/model data before publishing")

    def test_commit_identities_use_noreply(self):
        head = subprocess.run(["git", "rev-parse", "--verify", "HEAD"], cwd=ROOT, capture_output=True, text=True)
        if head.returncode != 0:
            self.skipTest("no commits yet")
        log = subprocess.run(
            ["git", "log", "--format=%h%x00%ae%x00%ce"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        bad = []
        for line in log.splitlines():
            sha, author_email, committer_email = line.split("\x00")
            if not NOREPLY_EMAIL.fullmatch(author_email):
                bad.append(f"{sha} author email is not a GitHub noreply address")
            if not NOREPLY_EMAIL.fullmatch(committer_email):
                bad.append(f"{sha} committer email is not a GitHub noreply address")
        self.assertEqual(bad, [], "use a GitHub noreply email in repo-local git config")


class Skills(unittest.TestCase):
    def test_frontmatter(self):
        for name in SKILL_NAMES:
            with self.subTest(skill=name):
                content = (SKILLS / name / "SKILL.md").read_text()
                meta, _ = build_docs.frontmatter(content)
                self.assertEqual(meta.get("name"), name, "name must match the folder")
                description = meta.get("description", "")
                self.assertTrue(description, "description is missing")
                raw = re.search(r"(?m)^description: (.*)$", content).group(1)
                if not raw.startswith('"'):
                    self.assertNotIn(": ", raw, "unquoted ': ' breaks YAML; rephrase")
                if meta.get("disable-model-invocation") != "true":
                    self.assertTrue(
                        description.startswith(("Use when", "Use only", "Use during", "Use before", "Use for", "Read on")),
                        "a description the agent reads opens with 'Use …' or 'Read on …'",
                    )

    def test_readme_lists_every_skill_once(self):
        listed = [n for _, rows in build_docs.readme_groups() for n, _ in rows]
        self.assertEqual(sorted(listed), SKILL_NAMES)
        self.assertEqual(len(listed), len(set(listed)), "a skill is listed twice")

    def test_app_managed_skill_folders_are_ignored_and_untracked(self):
        app_managed = ("skills/claude/synced", "skills/codex/.system")
        tracked = subprocess.run(
            ["git", "ls-files", "--", *app_managed],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.splitlines()
        self.assertEqual(tracked, [], "app-managed skill folders must not be tracked")
        for folder in app_managed:
            with self.subTest(folder=folder):
                ignored = subprocess.run(
                    ["git", "check-ignore", "-v", f"{folder}/SKILL.md"],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(ignored.returncode, 0, f"{folder}/ must be gitignored")
                self.assertTrue(
                    ignored.stdout.startswith(".gitignore:"),
                    f"{folder}/ must be ignored by repo .gitignore, got: {ignored.stdout!r}",
                )


class Docs(unittest.TestCase):
    def test_pages_are_built_from_current_sources(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "build_docs.py"), "--check"], capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_relative_links_resolve(self):
        broken = []
        for path in own_text_files():
            text = path.read_text()
            if path.suffix == ".md":
                text = re.sub(r"```.*?```", "", text, flags=re.S)
                links = re.findall(r"\]\(([^)\s]+)\)", text)
            elif path.suffix == ".html":
                if "assets" in path.parts:
                    continue
                links = re.findall(r'(?:href|src)="([^"]+)"', text)
            else:
                continue
            for link in links:
                if re.match(r"^[a-z][a-z0-9+.-]*:", link) or link.startswith("/"):
                    continue
                file_part, _, anchor = link.partition("#")
                target = (path.parent / file_part).resolve() if file_part else path
                if not target.exists():
                    broken.append(f"{path.relative_to(ROOT)} -> {link}")
                elif anchor and target.suffix == ".html" and f'id="{anchor}"' not in target.read_text():
                    broken.append(f"{path.relative_to(ROOT)} -> {link} (no such heading)")
        self.assertEqual(broken, [])


class Instructions(unittest.TestCase):
    def test_claude_and_codex_instructions_match(self):
        self.assertEqual((ROOT / "CLAUDE.md").read_text(), (ROOT / "AGENTS.md").read_text())

    def test_install_targets_documented_consistently(self):
        setup_text = (SKILLS / "setup-t3-tracker-skills" / "SKILL.md").read_text()
        targets = re.findall(r"^\| [^|]+\| `(~[^`]+)`\s*\|$", setup_text, re.MULTILINE)
        self.assertTrue(targets, "the setup skill must document installation targets")

        layout_text = build_docs.readme_section("Layout")
        for target in targets:
            with self.subTest(target=target):
                self.assertIn(f"`{target}`", layout_text)


if __name__ == "__main__":
    unittest.main()
