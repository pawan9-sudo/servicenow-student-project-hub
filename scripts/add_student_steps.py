#!/usr/bin/env python3
"""Add per-student "after download" and GitHub publishing steps to the website.

Safe to rerun. Reads the generated project folders and faculty assignment CSV.
"""

from __future__ import annotations

import csv
import html
import re
from pathlib import Path

from project_descriptions import DESCRIPTIONS

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "website"
START, END = "<!-- student-steps -->", "<!-- /student-steps -->"
esc = html.escape


def code(text: str) -> str:
    return f"<code>{esc(text)}</code>"


def inline(escaped: str) -> str:
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)


def load() -> list[dict]:
    with (ROOT / "faculty" / "student-assignment-list.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    items = []
    for row in rows:
        n = row["Student slot"].split()[-1]
        folder = ROOT / "projects" / f"project-{n}"
        page = SITE / "projects" / f"project-{n}.html"
        text = page.read_text(encoding="utf-8")
        roadmap = re.search(r'id="roadmap"><h2>.*?</h2><ol>(.*?)</ol>', text, re.S).group(1)
        roadmap = roadmap.replace(
            "Complete project 8 first (reuses DuplicateMatcher)",
            "Create the `DuplicateMatcher` Script Include first. It is included in your package",
        )
        scripts = []
        for p in sorted((folder / "src").rglob("*.js")):
            rel = p.relative_to(folder).as_posix()
            extra = " (optional advanced extension)" if p.name == "llm_draft.js" else ""
            scripts.append(code(rel) + extra)
        data = [code(p.relative_to(folder).as_posix()) for p in sorted((folder / "sample-data").iterdir())
                if p.name != "README.md"]
        items.append({
            "n": n, "title": row["Project title"], "zip": row["Package"],
            "folder": row["Package"][:-4], "repo": row["Suggested repository"],
            "page": page, "roadmap": roadmap, "scripts": scripts, "data": data,
        })
    return items


def commands(s: dict) -> tuple[str, str]:
    first = (
        f"cd {s['folder']}\n"
        "git init\n"
        "git add .\n"
        f'git commit -m "Add Project {s["n"]}"\n'
        "git branch -M main\n"
        f"git remote add origin https://github.com/YOUR_USERNAME/{s['repo']}.git\n"
        "git push -u origin main"
    )
    later = 'git add .\ngit commit -m "Add my test results and screenshots"\ngit push'
    return first, later


def steps(s: dict) -> str:
    first, later = commands(s)
    data = f" Use {', '.join(s['data'])} as sample data." if s["data"] else ""
    return f"""<h3>Part 1: What to do after downloading</h3>
<ol>
  <li><strong>Extract the ZIP.</strong> Unzip {code(s['zip'])}. On Windows, right-click it and choose <em>Extract All</em>. On a Mac, double-click it. Open the folder that contains {code('README.md')}.</li>
  <li><strong>Read the brief.</strong> Open {code('docs/00-start-here.md')}, then {code('docs/01-objective-and-scenario.md')} through {code('docs/04-data-model.md')}.</li>
  <li><strong>Get a ServiceNow instance.</strong> Sign in at <a href="https://developer.servicenow.com">developer.servicenow.com</a> and request your own free Personal Developer Instance (PDI).</li>
  <li><strong>Build {esc(s['title'])}.</strong> Follow {code('docs/05-implementation-guide.md')} in your PDI:
    <ol>{inline(s['roadmap'])}</ol>
    Your scripts are {', '.join(s['scripts'])}. The comment at the top of each file says where it goes in ServiceNow.{data}</li>
  <li><strong>Test it.</strong> Run every test in {code('docs/06-test-cases.md')} and write down what actually happened. Then go through {code('docs/07-validation-checklist.md')}.</li>
  <li><strong>Take screenshots.</strong> Capture the screens listed in {code('docs/13-screenshot-checklist.md')} and save them in the {code('screenshots/')} folder. Hide passwords, tokens and personal data.</li>
</ol>
<h3>Part 2: Publish to your own GitHub repository</h3>
<p>Your repository name: {code(s['repo'])}</p>
<h4>Easiest way: in the browser</h4>
<ol>
  <li>Sign in to <a href="https://github.com">github.com</a> with <strong>your own</strong> account. Create a free account if you do not have one.</li>
  <li>Open <a href="https://github.com/new">github.com/new</a> and enter {code(s['repo'])} as the repository name.</li>
  <li>Choose <strong>Public</strong> if faculty asked for a public link, otherwise <strong>Private</strong>. Leave the README, .gitignore and license options off, then click <strong>Create repository</strong>.</li>
  <li>Click <strong>uploading an existing file</strong>. Drag in everything <em>inside</em> your extracted folder ({code('README.md')}, {code('docs')}, {code('src')} and the rest). Do not upload the ZIP file itself.</li>
  <li>Type a message such as "Add Project {s['n']}" and click <strong>Commit changes</strong>.</li>
  <li>Check that your README shows on the repository's front page, then send the link to faculty: {code(f"https://github.com/YOUR_USERNAME/{s['repo']}")}</li>
</ol>
<details class="more"><summary>Alternative: Git commands</summary>
<p>Create the empty repository on GitHub first. Open a terminal in the folder that contains {code('README.md')} and run these, replacing {code('YOUR_USERNAME')}. Skip the first line if you are already inside that folder.</p>
<pre>{esc(first)}</pre>
<p>Sign in through the browser prompt or Git Credential Manager when asked. To upload later changes:</p>
<pre>{esc(later)}</pre>
<p>If you have GitHub CLI and have run {code('gh auth login')}, you can instead run {code('bash scripts/publish-to-github.sh')} inside the folder. It creates a private repository for you. On Windows, use Git Bash.</p>
</details>
<h3>Part 3: Finish up</h3>
<ol>
  <li>Complete {code('docs/12-completion-checklist.md')} and upload any new files to the same repository with <strong>Add file</strong>, then <strong>Upload files</strong>.</li>
  <li>Practise {code('docs/11-interview-questions.md')} so you can explain your work.</li>
  <li>Fill in {code('docs/09-resume-template.md')} and {code('docs/10-linkedin-template.md')} only with work you built and tested.</li>
</ol>
<p class="hint">Never share your GitHub password or put a token in any file. The example scripts have not been run in a ServiceNow instance, so test and fix them in your PDI.</p>"""


def description(s: dict) -> str:
    return (f'<div class="desc"><h3>Project description</h3><p class="desc-text">{esc(DESCRIPTIONS[s["n"]])}</p>'
            '<button type="button" class="btn btn-navy" data-copy>Copy description</button></div>')


def readme(s: dict) -> str:
    base = f"../readmes/project-{s['n']}"
    imgs = "".join(f'<a href="{base}/images/{i.name}"><img src="{base}/images/{i.name}" alt="{i.stem} diagram" loading="lazy"></a>'
                   for i in sorted((SITE / "readmes" / f"project-{s['n']}" / "images").glob("*.png")) if i.stem != "banner")
    return (f'<div class="desc"><h3>GitHub README</h3>'
            f'<img class="readme-banner" src="{base}/images/banner.png" alt="{esc(s["title"])} banner" loading="lazy">'
            f'<p>This README is already inside your ZIP as {code("README.md")}. If you paste it yourself, also upload the {code("images")} folder from the ZIP so the pictures show. '
            'Add your name, and fill in test results and screenshots after you test the project.</p>'
            f'<p><button type="button" class="btn btn-navy" data-readme="{base}/README.md">Copy README</button> '
            f'<a class="btn btn-line" href="{base}/README.md" download="README.md">Download README.md</a></p>'
            f'<details class="more"><summary>Preview diagrams</summary><div class="readme-imgs">{imgs}</div></details></div>')


def insert_before(text: str, anchor: str, block: str) -> str:
    if anchor not in text:
        raise SystemExit(f"Anchor not found: {anchor}")
    return text.replace(anchor, f"{START}{block}{END}{anchor}", 1)


def clean(text: str) -> str:
    return re.sub(re.escape(START) + ".*?" + re.escape(END), "", text, flags=re.S)


def update_project(s: dict) -> None:
    text = clean(s["page"].read_text(encoding="utf-8"))
    text = re.sub(r'(<section class="block" id="roadmap"><h2>.*?</h2><ol>).*?(</ol>)',
                  lambda m: m.group(1) + s["roadmap"] + m.group(2), text, count=1, flags=re.S)
    text = text.replace('<a class="btn btn-ghost" href="../guides/student-github.html">GitHub publishing guide</a>',
                        '<a class="btn btn-ghost" href="#next-steps">What to do after download</a>')
    text = insert_before(text, '<a href="#title">', '<a href="#next-steps"><strong>Start here: next steps</strong></a>')
    block = (f'<section class="block steps" id="next-steps"><h2>Student {s["n"]}: what to do after download</h2>'
             f'{description(s)}{readme(s)}{steps(s)}<p><a href="../guides/student-github.html#student-{s["n"]}">Open these steps on the student guide page</a></p></section>')
    text = insert_before(text, '<section class="block" id="title">', block)
    s["page"].write_text(text, encoding="utf-8")


def update_guide(items: list[dict]) -> None:
    path = SITE / "guides" / "student-github.html"
    text = path.read_text(encoding="utf-8")
    jump = "".join(f'<a class="jump" href="#student-{s["n"]}">{s["n"]}</a>' for s in items)
    cards = "\n".join(
        f'<details class="block steps student" id="student-{s["n"]}"><summary><span class="slot">Student {s["n"]}</span> '
        f'{esc(s["title"])}</summary><p><a class="btn btn-primary" href="../downloads/{s["zip"]}" download>Download {s["zip"]}</a> '
        f'<a class="btn btn-line" href="../projects/project-{s["n"]}.html">Project page</a></p>{description(s)}{readme(s)}{steps(s)}</details>'
        for s in items
    )
    all_desc = "".join(
        f'<div class="desc"><h3>Project {s["n"]}: {esc(s["title"])}</h3><p class="desc-text">{esc(DESCRIPTIONS[s["n"]])}</p>'
        '<button type="button" class="btn btn-navy" data-copy>Copy description</button></div>' for s in items)
    main = f"""<main id="main" class="section"><div class="wrap guide">
    <h1>Student guide: after download and GitHub publishing</h1>
    <p>Pick your student number below to see your own steps, scripts and repository name.</p>
    <section class="block steps"><h2>The short version</h2>
    <ol>
      <li>Download and extract only your assigned ZIP.</li>
      <li>Read {code('README.md')} and build the project in your ServiceNow PDI using {code('docs/05-implementation-guide.md')}.</li>
      <li>Record your test results in {code('docs/06-test-cases.md')} and save screenshots in {code('screenshots/')}.</li>
      <li>Create a repository in your own GitHub account with your assigned name.</li>
      <li>Upload the extracted files and send the repository link to faculty.</li>
    </ol></section>
    <p><a class="btn btn-navy" href="#descriptions">See all 15 project descriptions</a></p>
    <h2>Choose your student number</h2>
    <nav class="jumps" aria-label="Student numbers">{jump}</nav>
    {cards}
    <section class="block steps" id="descriptions"><h2>All project descriptions</h2>
    <p>Copy a description to share it or to use it in a GitHub repository.</p>
    {all_desc}</section>
  </div></main>"""
    text = re.sub(r'<main id="main".*?</main>', lambda m: main, text, count=1, flags=re.S)
    path.write_text(text, encoding="utf-8")


def update_markdown(items: list[dict]) -> None:
    lines = [
        "# Student guide: after download and GitHub publishing", "",
        "Full steps for each student: https://pawan9-sudo.github.io/servicenow-student-project-hub/guides/student-github.html", "",
        "## After downloading", "",
        "1. Extract your assigned ZIP and open the folder containing `README.md`.",
        "2. Read `README.md` and `docs/01` to `docs/04`.",
        "3. Request a free PDI at https://developer.servicenow.com.",
        "4. Follow `docs/05-implementation-guide.md` and add the scripts from `src/`.",
        "5. Record actual results in `docs/06-test-cases.md` and complete `docs/07-validation-checklist.md`.",
        "6. Save your screenshots from `docs/13-screenshot-checklist.md` in `screenshots/`.", "",
        "## Publish to your own GitHub account", "",
        "1. Sign in at https://github.com with your own account and open https://github.com/new.",
        "2. Enter your repository name from the table below. Leave README, .gitignore and license off.",
        "3. Click **uploading an existing file** and drag in the contents of the extracted folder, not the ZIP.",
        "4. Click **Commit changes** and send the repository link to faculty.", "",
        "Optional: run `bash scripts/publish-to-github.sh` inside the folder after `gh auth login`.", "",
        "Never share a GitHub password or token. Faculty must not publish student repositories from the faculty account.", "",
        "## Assignments", "", "| Student | Project | Package | Repository |", "|---|---|---|---|",
    ]
    lines += [f"| Student {s['n']} | {s['title']} | `{s['zip']}` | `{s['repo']}` |" for s in items]
    body = "\n".join(lines) + "\n"
    for p in (ROOT / "faculty", SITE / "guides"):
        (p / "STUDENT-GITHUB-PUBLISHING-GUIDE.md").write_text(body, encoding="utf-8")


def main() -> None:
    items = load()
    for s in items:
        update_project(s)
    update_guide(items)
    update_markdown(items)
    home = SITE / "index.html"
    text = clean(home.read_text(encoding="utf-8"))
    text = insert_before(text, '<a class="btn btn-ghost" href="#projects">Browse all projects</a>',
                         '<a class="btn btn-ghost" href="guides/student-github.html">What to do after download</a>\n            ')
    home.write_text(text, encoding="utf-8")
    for page in SITE.rglob("*.html"):
        t = page.read_text(encoding="utf-8")
        page.write_text(re.sub(r'(guides/student-github\.html"(?: aria-current="page")?)>GitHub guide<',
                               r"\1>Student guide<", t), encoding="utf-8")
    body = "# Project descriptions\n\n" + "\n".join(
        f"## Project {s['n']}: {s['title']}\n\n{DESCRIPTIONS[s['n']]}\n" for s in items)
    for folder in (ROOT / "faculty", SITE / "guides"):
        (folder / "PROJECT-DESCRIPTIONS.md").write_text(body, encoding="utf-8")
    print(f"Added student steps for {len(items)} students")


if __name__ == "__main__":
    main()
