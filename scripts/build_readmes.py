#!/usr/bin/env python3
"""Write a detailed GitHub README for every project and refresh the student ZIPs.

Run scripts/render_readme_images.mjs first so each project has its images/ folder.
"""

from __future__ import annotations

import csv
import json
import re
import shutil
import struct
import zipfile
from pathlib import Path
from urllib.parse import quote

from project_challenges import CHALLENGES
from project_descriptions import DESCRIPTIONS

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "website"
DIAGRAMS = [("system", "System architecture"), ("workflow", "Workflow"), ("data-flow", "Data flow"),
            ("integration", "Integration flow")]


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def sections(text: str) -> dict[str, str]:
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    return {parts[i].strip(): parts[i + 1].strip() for i in range(1, len(parts), 2)}


def items(text: str) -> list[str]:
    return [re.sub(r"^(\d+\.|-)\s+", "", l) for l in text.splitlines() if re.match(r"^(\d+\.|-)\s+", l)]


def img(folder: Path, name: str, alt: str) -> str:
    width = struct.unpack(">I", (folder / "images" / f"{name}.png").read_bytes()[16:20])[0]
    return f'<p align="center"><img src="images/{name}.png" alt="{alt}" width="{min(900, round(width / 1.5))}"></p>'


def anchor(h: str) -> str:
    return re.sub(r"[^a-z0-9 -]", "", h.lower()).replace(" ", "-")


def build(p: dict, repo: str) -> str:
    n, title = p["slot"], p["title"]
    d = ROOT / "projects" / f"project-{n}"
    src = d / "original-source"
    orig = read(src / "README.md")
    req = sections(read(src / "requirements.md"))
    guide = sections(read(src / "implementation-guide.md"))
    arch = sections(read(d / "docs" / "03-technical-architecture.md"))
    mvp = re.search(r"\*\*MVP:\*\*\s*(.+)", orig).group(1)
    cap = re.search(r"\*\*Capability class:\*\*\s*(.+)", orig).group(1)
    guide["Steps"] = guide["Steps"].replace(
        "Complete project 8 first (reuses DuplicateMatcher)",
        "Create the `DuplicateMatcher` Script Include first (included in `src/script-includes/`)")
    comps = guide["Components: where to create them"]
    if n == "15":
        comps += "\n| [DuplicateMatcher.js](src/script-includes/DuplicateMatcher.js) | Script Include ; Name: DuplicateMatcher |"
    comps = comps.replace(" ; ", " · ")
    model = "\n".join(l for l in read(src / "data-model.md").splitlines() if l.startswith("|"))
    tests = [[c.strip() for c in l.strip().strip("|").split("|")][:4]
             for l in read(d / "docs" / "06-test-cases.md").splitlines() if l.startswith("| TC")]
    feats = items(req["Functional requirements"])

    S: list[tuple[str, str]] = []
    S.append(("Overview", f"""{DESCRIPTIONS[n]}

| Item | Details |
|---|---|
| Project | {n}: {title} |
| Category | {p['category']} |
| Level | {p['difficulty']} |
| Platform | ServiceNow Personal Developer Instance (PDI) |
| Author | YOUR NAME |
| ServiceNow release | YOUR RELEASE |
| Repository | `{repo}` |"""))
    S.append(("Business problem", f"{req['Business use case']}\n\n### Objective\n\n{mvp}"))
    S.append(("Features", "\n".join(f"{i}. {f}" for i, f in enumerate(feats, 1))))
    S.append(("Technologies", f"""**ServiceNow areas:** {', '.join(items(arch['Modules involved']))}

**Skills and tools:** {', '.join(items(arch['Technologies used']))}

**Capability notes:** {cap}

_A = native platform, B = custom development, C = licensed product, D = external system._"""))
    S.append(("Architecture", "\n\n".join(
        f"### {label}\n\n{img(d, k, label)}" for k, label in DIAGRAMS if (d / "images" / f"{k}.png").exists())))
    S.append(("Data model", f"{model}\n\n### Relationships\n\n{img(d, 'tables', 'Table relationships')}"))
    S.append(("Setup and installation", f"""### Prerequisites

- A ServiceNow PDI from https://developer.servicenow.com with admin access
- The elevated `security_admin` role for any ACL changes
- A GitHub account

### Prepare the instance

1. Sign in to the PDI and note the release name. State values and plugin availability can differ by release.
2. Go to **System Update Sets > Local Update Sets** and create update set `STU_{n}`.
3. Make `STU_{n}` the current update set before building. The project uses global scope and `u_` names.

### Build steps

{guide['Steps']}"""))
    code = []
    for f in sorted((d / "src").rglob("*")):
        if not f.is_file() or f.name == "README.md":
            continue
        lang = {".js": "javascript", ".sh": "bash"}.get(f.suffix, "text")
        code.append(f"<details>\n<summary><b>{f.relative_to(d).as_posix()}</b></summary>\n\n```{lang}\n{read(f).strip()}\n```\n\n</details>")
    impl = f"### Components\n\n{comps}\n\n### Flow Designer\n\n{guide['Flow Designer']}"
    if "Integration" in guide:
        impl += f"\n\n### Integration\n\n{guide['Integration']}"
    impl += "\n\n### Source code\n\n" + "\n\n".join(code)
    S.append(("Implementation", impl))
    S.append(("Security", guide["Security"]))
    data = []
    for f in sorted((d / "sample-data").iterdir()):
        if f.suffix == ".csv":
            rows = list(csv.reader(f.open(encoding="utf-8")))
            t = ["| " + " | ".join(c or "(empty)" for c in rows[0]) + " |", "|" + "---|" * len(rows[0])]
            t += ["| " + " | ".join(c or "(empty)" for c in r) + " |" for r in rows[1:]]
            data.append(f"`sample-data/{f.name}`\n\n" + "\n".join(t))
        elif f.suffix == ".json":
            data.append(f"`sample-data/{f.name}`\n\n```json\n{read(f).strip()}\n```")
    S.append(("Sample data", "Fictitious data. Create any referenced users, groups or CIs before loading it.\n\n" + "\n\n".join(data)))
    rows = "\n".join(f"| {' | '.join(t)} | _To be filled after testing_ | Not run |" for t in tests)
    S.append(("Testing and results", f"""The expected results describe the intended behaviour. Fill in the actual result and status after running each test in the PDI.

| ID | Type | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
{rows}

### Results summary

| Total tests | Passed | Failed | Not run |
|---|---|---|---|
| {len(tests)} | 0 | 0 | {len(tests)} |

### Expected outcome

When all tests pass, the solution should meet these goals:

""" + "\n".join(f"- {f}" for f in feats) + "\n\n**My observed outcome:** _Write two or three lines about what you saw in your instance._"))
    challenges, (conf, scr, sec) = CHALLENGES[n]
    pos = next(x for x in tests if x[1] == "Positive")
    neg = next(x for x in tests if x[1] == "Negative")
    shots = [("01-update-set", f"Update set `STU_{n}`"), ("02-configuration", conf), ("03-script", scr),
             ("04-security", sec), ("05-positive-test", f"{pos[0]}: {pos[2]}"), ("06-negative-test", f"{neg[0]}: {neg[2]}")]
    S.append(("Screenshots", "Screens to capture in the PDI. In the GitHub editor, drag each image under its caption.\n\n" + "\n\n".join(
        f"**{i}. {label}**\n\n_Screenshot to be added (`{k}.png`)_" for i, (k, label) in enumerate(shots, 1))))
    challenge_rows = "\n".join(f"| {i} | {c} | {w} | {s} |" for i, (c, w, s) in enumerate(challenges, 1))
    S.append(("Issues and troubleshooting", f"""### Common issues and fixes

| Issue | Likely cause | Fix |
|---|---|---|
| A script does not run | Wrong table, condition or trigger, or the record is inactive | Compare the record with the Components table and check that Active is ticked |
| A field or table is not found | A custom name differs from the data model | Match names exactly, including the `u_` prefix |
| A Script Include is undefined | The name or scope does not match | Use the exact name in the file header and the same scope |
| A reference field is empty | The user, group or CI does not exist | Create the referenced record first |
| A user cannot see or edit a record | Missing role or an ACL blocks access | Impersonate the user and check roles and ACLs |
| Changes are missing from the update set | `STU_{n}` was not current | Make it current and move or redo the changes |

### Where to look

{guide['Error handling']}

### Key challenges and solutions

| # | Challenge | Cause | Solution |
|---|---|---|---|
{challenge_rows}"""))
    tasks = ["Set up the PDI and update set"] + items(guide["Steps"]) + ["Run all test cases and record results", "Add screenshots and finalise the README"]
    S.append(("Project tasks", "These tasks can also be created as GitHub Issues.\n\n" + "\n".join(f"- [ ] {t}" for t in tasks)))
    S.append(("Deployment", read(d / "deployment" / "README.md").split("\n", 1)[1].strip()))
    S.append(("Demonstration", sections(orig)["Demonstration (5 minutes)"]))
    S.append(("Limitations and future work", f"{req['Limitations']}\n\n### Future work\n\n{req['Advanced extension']}"))
    S.append(("Repository structure", """```text
├── README.md        This document
├── images/          Banner and architecture diagrams
├── diagrams/        Mermaid source for the diagrams
├── src/             ServiceNow scripts and configuration
├── sample-data/     Fictitious test data
├── docs/            Detailed guides, tests and checklists
├── screenshots/     Evidence from the PDI
├── deployment/      Update set export notes
├── scripts/         GitHub publishing helper
└── original-source/ Original course material
```"""))
    S.append(("Disclaimer", "This is an academic learning project built from course starter material in a ServiceNow PDI. It is not a production or client deployment. ServiceNow is a trademark of ServiceNow, Inc."))

    toc = "\n".join(f"- [{h}](#{anchor(h)})" for h, _ in S)
    badges = (f"![ServiceNow](https://img.shields.io/badge/Platform-ServiceNow-0b1f3a) "
              f"![{p['category']}](https://img.shields.io/badge/Category-{quote(p['category'])}-e87722) "
              f"![{p['difficulty']}](https://img.shields.io/badge/Level-{quote(p['difficulty'])}-1c3d66)")
    head = f"""{img(d, 'banner', title)}

# {title}

{badges}

> **Status:** Starter project. The scripts are syntax-checked examples and have not yet been verified in a ServiceNow instance. Update this line after testing.

## Contents

{toc}
"""
    return head + "".join(f"\n## {h}\n\n{b}\n" for h, b in S)


def main() -> None:
    catalog = json.loads(re.sub(r";\s*$", "", read(SITE / "assets" / "projects.js").split("=", 1)[1]))
    with (ROOT / "faculty" / "student-assignment-list.csv").open(encoding="utf-8", newline="") as f:
        repos = [r["Suggested repository"] for r in csv.DictReader(f)]
    for p, repo in zip(catalog, repos):
        n = p["slot"]
        d = ROOT / "projects" / f"project-{n}"
        start = d / "docs" / "00-start-here.md"
        if not start.exists():
            shutil.copy2(d / "README.md", start)
        text = build(p, repo)
        (d / "README.md").write_text(text, encoding="utf-8")
        web = SITE / "readmes" / f"project-{n}"
        if web.exists():
            shutil.rmtree(web)
        shutil.copytree(d / "images", web / "images")
        # The copy-paste version uses absolute links so it works in an empty repository.
        paste = text.replace('src="images/', f'src="https://pawan9-sudo.github.io/servicenow-student-project-hub/readmes/project-{n}/images/')
        paste = re.sub(r"\[([^\]]+)\]\((src/[^)]+)\)", r"`\2`", paste)
        paste = re.sub(r"## Repository structure.*?(?=## Disclaimer)", "", paste, flags=re.S)
        paste = paste.replace("- [Repository structure](#repository-structure)\n", "")
        (web / "README.md").write_text(paste, encoding="utf-8")
        name = f"Student-{n}-Project-{n}"
        z = ROOT / "student-packages" / f"{name}.zip"
        with zipfile.ZipFile(z, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(d.rglob("*")):
                if f.is_file():
                    zf.write(f, arcname=f"{name}/{f.relative_to(d).as_posix()}")
        shutil.copy2(z, SITE / "downloads" / z.name)
    print(f"Built {len(catalog)} READMEs")


if __name__ == "__main__":
    main()
