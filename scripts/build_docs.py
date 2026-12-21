#!/usr/bin/env python3
"""Build docs/ from the skills and the README.

Every skill page and docs/index.html are generated; docs/t3-workflow.html
is the one hand-written page. Run from anywhere:

    python3 scripts/build_docs.py          # write the pages
    python3 scripts/build_docs.py --check  # exit 1 if a page is out of date
"""

from __future__ import annotations

import html
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills" / "agents"
DOCS = ROOT / "docs"
GUIDES = {"t3-workflow.html"}  # hand-written pages the build leaves alone
SITE_TITLE = "t3-tracker-skills"


# ---------------------------------------------------------------- markdown


def resolve_link(href: str, base: str) -> str:
    """Rewrite a repo-relative Markdown link for a page in docs/."""
    if re.match(r"^[a-z][a-z0-9+.-]*:", href) or href.startswith(("#", "/")):
        return href
    path, _, anchor = href.partition("#")
    target = posixpath.normpath(posixpath.join(base, path)) if path else ""
    anchor = f"#{anchor}" if anchor else ""
    skill = re.fullmatch(r"skills/agents/([^/]+)/SKILL\.md", target)
    if skill:
        return f"{skill.group(1)}.html{anchor}"
    if target.startswith("docs/"):
        return target[len("docs/"):] + anchor
    return f"../{target}{anchor}"


def inline(text: str, base: str) -> str:
    parts = re.split(r"(`[^`]+`)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append(f"<code>{html.escape(part[1:-1], quote=False)}</code>")
            continue
        s = html.escape(part, quote=False)
        s = re.sub(
            r"\[([^\]]+)\]\(([^)\s]+)\)",
            lambda m: f'<a href="{html.escape(resolve_link(m.group(2), base))}">{m.group(1)}</a>',
            s,
        )
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
        s = re.sub(r"(?<![\w])_(?!\s)(.+?)(?<!\s)_(?![\w])", r"<em>\1</em>", s)
        out.append(s)
    # Inline code split can break a link label that contains code; rejoin.
    joined = "".join(out)
    return re.sub(
        r"\[((?:[^\[\]]|<code>[^<]*</code>)+)\]\(([^)\s]+)\)",
        lambda m: f'<a href="{html.escape(resolve_link(m.group(2), base))}">{m.group(1)}</a>',
        joined,
    )


def slug(heading: str) -> str:
    """GitHub's heading anchor, so links written for GitHub work here too."""
    text = re.sub(r"[`*_]|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", heading).lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


LIST_ITEM = re.compile(r"^( *)([-*]|\d+\.) +(.*)$")


def render(md: str, base: str) -> str:
    lines = md.split("\n")
    out: list[str] = []
    i = 0

    def para(buf: list[str]) -> None:
        if buf:
            out.append(f"<p>{inline(' '.join(x.strip() for x in buf), base)}</p>")
            buf.clear()

    buf: list[str] = []
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            para(buf)
            i += 1
        elif stripped.startswith("```"):
            para(buf)
            indent = len(line) - len(line.lstrip())
            i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code.append(lines[i][indent:] if lines[i][:indent].strip() == "" else lines[i])
                i += 1
            i += 1
            out.append(f"<pre><code>{html.escape(chr(10).join(code), quote=False)}</code></pre>")
        elif re.match(r"^#{1,6} ", line):
            para(buf)
            level = len(line) - len(line.lstrip("#"))
            text = line[level:].strip()
            out.append(f'<h{level} id="{slug(text)}">{inline(text, base)}</h{level}>')
            i += 1
        elif re.fullmatch(r"-{3,}|\*{3,}", stripped) and not line.startswith(" "):
            para(buf)
            out.append("<hr>")
            i += 1
        elif stripped.startswith(">"):
            para(buf)
            quote = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                quote.append(re.sub(r"^>\s?", "", lines[i].lstrip(), count=1))
                i += 1
            out.append(f"<blockquote>{render(chr(10).join(quote), base)}</blockquote>")
        elif stripped.startswith("|") and i + 1 < len(lines) and re.fullmatch(r"\|?[\s:|-]+\|?", lines[i + 1].strip()):
            para(buf)
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            cells = [[c.strip() for c in re.split(r"(?<!\\)\|", r.strip("|"))] for r in rows]
            head, body = cells[0], cells[2:]
            t = ['<div class="table-wrap"><table><thead><tr>']
            t += [f"<th>{inline(c, base)}</th>" for c in head]
            t.append("</tr></thead><tbody>")
            for r in body:
                t.append("<tr>" + "".join(f"<td>{inline(c, base)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
        elif LIST_ITEM.match(line):
            para(buf)
            block = []
            while i < len(lines):
                l = lines[i]
                if l.strip() == "":
                    j = i + 1
                    while j < len(lines) and lines[j].strip() == "":
                        j += 1
                    if j < len(lines) and (LIST_ITEM.match(lines[j]) or lines[j].startswith("  ")):
                        block.append("")
                        i += 1
                        continue
                    break
                if LIST_ITEM.match(l) or l.startswith(" ") or (block and not re.match(r"^(#|\||```|>)", l)):
                    if not LIST_ITEM.match(l) and not l.startswith(" ") and block and block[-1] == "":
                        break
                    block.append(l)
                    i += 1
                else:
                    break
            out.append(render_list(block, base))
        else:
            buf.append(line)
            i += 1
    para(buf)
    return "\n".join(out)


def render_list(block: list[str], base: str) -> str:
    first = LIST_ITEM.match(block[0])
    indent = len(first.group(1))
    tag = "ol" if first.group(2)[0].isdigit() else "ul"
    items: list[list[str]] = []
    for l in block:
        m = LIST_ITEM.match(l)
        if m and len(m.group(1)) == indent:
            items.append([m.group(3)])
        elif items:
            items[-1].append(l)
    html_items = []
    for item in items:
        head = [item[0]]
        rest = item[1:]
        k = 0
        while k < len(rest) and rest[k].strip() and not LIST_ITEM.match(rest[k]) and not rest[k].strip().startswith("```"):
            head.append(rest[k])
            k += 1
        body = inline(" ".join(x.strip() for x in head), base)
        nested = rest[k:]
        if any(x.strip() for x in nested):
            depth = min(len(x) - len(x.lstrip()) for x in nested if x.strip())
            body += render("\n".join(x[depth:] if x.strip() else "" for x in nested), base)
        html_items.append(f"<li>{body}</li>")
    return f"<{tag}>" + "".join(html_items) + f"</{tag}>"


# ---------------------------------------------------------------- sources


def frontmatter(text: str) -> tuple[dict[str, str], str]:
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            meta[key.strip()] = value.strip().strip('"')
    return meta, text[m.end():]


def readme_groups() -> list[tuple[str, list[tuple[str, str]]]]:
    readme = (ROOT / "README.md").read_text()
    section = readme.split("## Skills", 1)[1].split("\n## ", 1)[0]
    groups: list[tuple[str, list[tuple[str, str]]]] = []
    for line in section.splitlines():
        if line.startswith("### "):
            groups.append((line[4:].strip(), []))
        m = re.match(r"^\| \[([^\]]+)\]\(skills/agents/\1/SKILL\.md\) \| (.+) \|$", line)
        if m and groups:
            groups[-1][1].append((m.group(1), m.group(2)))
    return groups


def readme_section(name: str) -> str:
    readme = (ROOT / "README.md").read_text()
    return readme.split(f"## {name}\n", 1)[1].split("\n## ", 1)[0]


# ---------------------------------------------------------------- pages


def page(title: str, nav: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site">{nav}</header>
<main>
{body}
</main>
</body>
</html>
"""


def starter(meta: dict[str, str]) -> str:
    if meta.get("disable-model-invocation") == "true":
        return f"only you, by typing <code>/{meta['name']}</code> or <code>${meta['name']}</code>"
    if meta.get("description", "").startswith("Use only when the user"):
        return "you, with the phrase or request it names"
    if meta.get("description", "").startswith("Read on the first turn"):
        return "the agent, on the first turn of any top-level task thread"
    return "the agent, when the task fits"


def skill_page(name: str, group: str, summary: str) -> str:
    src = SKILLS / name / "SKILL.md"
    meta, body = frontmatter(src.read_text())
    body = re.sub(r"^\s*# [^\n]*\n", "", body, count=1)
    base = f"skills/agents/{name}"
    files = sorted(
        p.relative_to(SKILLS / name).as_posix()
        for p in (SKILLS / name).rglob("*")
        if p.is_file() and p.name != "SKILL.md" and not any(part.startswith(".") for part in p.relative_to(SKILLS / name).parts)
    )
    examples = DOCS / "examples" / name
    example_files = sorted(p.name for p in examples.iterdir() if p.is_file()) if examples.is_dir() else []
    parts = [
        f"<h1>{name}</h1>",
        f'<p class="meta">{html.escape(group)} · Started by {starter(meta)} · Source: '
        f'<a href="../{base}/SKILL.md"><code>{base}/SKILL.md</code></a></p>',
        f'<p class="lead">{inline(summary, "")}</p>',
        f'<div class="note"><p><strong>When it starts:</strong> {inline(meta.get("description", ""), base)}</p></div>',
        render(body, base),
    ]
    if files or example_files:
        parts.append("<h2>Files</h2><ul>")
        parts += [f'<li><a href="../{base}/{f}"><code>{f}</code></a></li>' for f in files]
        parts += [f'<li><a href="examples/{name}/{f}">Example: <code>{f}</code></a></li>' for f in example_files]
        parts.append("</ul>")
    parts.append(
        '<footer>Generated from the skill by <code>scripts/build_docs.py</code>. '
        'Edit the skill, not this page. <a href="index.html">All skills</a></footer>'
    )
    nav = '<a href="index.html">← All skills</a><a href="../README.md">README</a>'
    return page(f"{name} · {SITE_TITLE}", nav, "\n".join(parts))


def index_page(groups) -> str:
    parts = [
        f"<h1>{SITE_TITLE}</h1>",
        '<p class="lead">One calm pinned <strong>Tracker</strong>, any number of <strong>task threads</strong>, '
        'and a live local <code>board.html</code> in <a href="https://github.com/pingdotgg/t3code">T3 Code</a>.</p>',
        '<figure style="margin:20px 0"><img src="../assets/t3-tracker-mockup.png" '
        'alt="Mockup painting of the T3 Code interface with a pinned Tracker sidebar, queued mailbox updates, and board.html" '
        'style="width:100%;height:auto;border-radius:10px;border:1px solid var(--line)">'
        '<figcaption style="font-size:13px;color:var(--muted);margin-top:6px">'
        'Sanitized interface mockup painted procedurally with LoomScript. '
        'All projects, groups, and hosts shown are fictional.</figcaption></figure>',
        '<nav class="toc" aria-label="Contents"><a href="#start">Start here</a><a href="#skills">Skills</a>'
        '<a href="#layout">Layout</a><a href="#install">Install</a><a href="#changing">Changing things</a>'
        '<a href="#credits">Credits</a></nav>',
        '<h2 id="start">Start here</h2>',
        '<p>This repo is a small blueprint meant to be copied and customized — trim skills you do not want and adapt the rules to your taste. '
        'Organize work with one pinned tracker, work directly in task threads while delegates collaborate inside the thread, '
        'and keep a local <code>board.html</code>. <a href="t3-workflow.html">Read the T3 workflow guide</a>.</p>',
        '<h2 id="skills">Skills</h2>',
    ]
    for group, rows in groups:
        parts.append(f"<h3>{html.escape(group)}</h3>\n<div class=\"skills\">")
        parts += [
            f'  <a class="card" href="{n}.html"><b>{n}</b><span>{inline(d, "")}</span></a>' for n, d in rows
        ]
        parts.append("</div>")
    for anchor, name in (
        ("layout", "Layout"),
        ("install", "Install"),
        ("changing", "Changing things"),
        ("credits", "Credits & Further Reading"),
    ):
        parts.append(f'<h2 id="{anchor}">{html.escape(name)}</h2>')
        parts.append(render(readme_section(name), ""))
    parts.append(
        "<footer>Generated from the README and the skills by <code>scripts/build_docs.py</code>. "
        "Pages use <code>docs/style.css</code>; open any of them straight from disk.</footer>"
    )
    nav = '<a href="../README.md">README</a><a href="../CLAUDE.md">CLAUDE.md</a>'
    return page(SITE_TITLE, nav, "\n".join(parts))


def build() -> dict[str, str]:
    groups = readme_groups()
    pages = {"index.html": index_page(groups)}
    for group, rows in groups:
        for name, summary in rows:
            pages[f"{name}.html"] = skill_page(name, group, summary)
    return pages


def main() -> int:
    pages = build()
    check = "--check" in sys.argv[1:]
    stale = []
    for name, content in pages.items():
        path = DOCS / name
        if not path.exists() or path.read_text() != content:
            stale.append(name)
            if not check:
                path.write_text(content)
    orphans = sorted(
        p.name for p in DOCS.glob("*.html") if p.name not in pages and p.name not in GUIDES
    )
    for name in orphans:
        if check:
            stale.append(f"{name} (no skill)")
        else:
            (DOCS / name).unlink()
    if check and stale:
        print("Out of date; run python3 scripts/build_docs.py:\n  " + "\n  ".join(stale))
        return 1
    if not check:
        print(f"Built {len(pages)} pages" + (f", removed {', '.join(orphans)}" if orphans else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
