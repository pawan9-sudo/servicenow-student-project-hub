#!/usr/bin/env python3
"""Build the 15-student ServiceNow project platform from the extracted source ZIP."""

from __future__ import annotations

import csv
import html
import json
import os
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path("/tmp/sn-source/servicenow-industry-portfolio")
PROJECTS_SRC = SOURCE / "projects"

META = [
    {
        "num": "01",
        "folder": "01-itsm-incident-management",
        "slug": "incident-management",
        "category": "ITSM",
        "difficulty": "Foundation",
        "skills": ["Incident", "Business Rules", "Client Scripts", "UI Policies", "GlideAjax"],
        "outcomes": [
            "Configure validation on the standard Incident table",
            "Keep priority calculation on the native impact and urgency lookup",
            "Show a VIP caller warning without blocking the form",
        ],
        "modules": ["Incident Management", "User administration"],
    },
    {
        "num": "02",
        "folder": "02-automated-incident-assignment",
        "slug": "automated-incident-assignment",
        "category": "ITSM",
        "difficulty": "Intermediate",
        "skills": ["Assignment rules table", "Script Includes", "GlideAggregate", "Business Rules"],
        "outcomes": [
            "Route incidents by category using a configurable rule table",
            "Assign the active group member with the fewest open incidents",
            "Leave unmatched tickets unassigned and log the miss",
        ],
        "modules": ["Incident Management", "Groups and membership"],
    },
    {
        "num": "03",
        "folder": "03-sla-monitoring",
        "slug": "sla-monitoring",
        "category": "ITSM",
        "difficulty": "Intermediate",
        "skills": ["SLA Definitions", "task_sla", "Scheduled jobs", "Events", "Notifications"],
        "outcomes": [
            "Define P1 and P2 resolution SLAs",
            "Pause an SLA while an incident is On Hold",
            "Escalate once at 75 percent without duplicate events",
        ],
        "modules": ["Service Level Management", "Incident Management"],
    },
    {
        "num": "04",
        "folder": "04-employee-onboarding",
        "slug": "employee-onboarding",
        "category": "Platform",
        "difficulty": "Intermediate",
        "skills": ["Custom tables", "Task extension", "Script Includes", "Business Rules", "Roles"],
        "outcomes": [
            "Model join and leave requests on custom tables",
            "Generate tasks from active templates",
            "Block request closure while child tasks remain open",
        ],
        "modules": ["Custom applications", "Task", "Roles"],
    },
    {
        "num": "05",
        "folder": "05-access-request-approval",
        "slug": "access-request-approval",
        "category": "Catalog",
        "difficulty": "Intermediate",
        "skills": ["Service Catalog", "Flow Designer", "Approvals", "Catalog Client Scripts"],
        "outcomes": [
            "Collect application, access level and justification",
            "Require manager approval, then application-owner approval",
            "Stop fulfilment when a request is rejected or self-approved",
        ],
        "modules": ["Service Catalog", "Flow Designer", "Approvals"],
    },
    {
        "num": "06",
        "folder": "06-hardware-service-catalog",
        "slug": "hardware-service-catalog",
        "category": "Catalog",
        "difficulty": "Foundation",
        "skills": ["Catalog items", "Variables", "Catalog UI Policy", "Flow Designer"],
        "outcomes": [
            "Build a hardware request catalog item",
            "Limit quantity to 1 through 5 on client and server",
            "Require manager approval for laptop requests",
        ],
        "modules": ["Service Catalog", "Flow Designer"],
    },
    {
        "num": "07",
        "folder": "07-change-risk-assessment",
        "slug": "change-risk-assessment",
        "category": "ITSM",
        "difficulty": "Intermediate",
        "skills": ["Change Management", "Script Includes", "Business Rules", "Custom fields"],
        "outcomes": [
            "Calculate an explainable 0-100 risk score",
            "Store score and reasons without overwriting native risk",
            "Block Authorize when a high score has no backout plan",
        ],
        "modules": ["Change Management", "CMDB"],
    },
    {
        "num": "08",
        "folder": "08-duplicate-incident-detection",
        "slug": "duplicate-incident-detection",
        "category": "ITSM",
        "difficulty": "Intermediate",
        "skills": ["Token similarity", "GlideAjax", "GlideRecordSecure", "Client Scripts"],
        "outcomes": [
            "Compare recent active incident descriptions",
            "Suggest up to five matches without auto-merging",
            "Respect the agent's read access",
        ],
        "modules": ["Incident Management"],
    },
    {
        "num": "09",
        "folder": "09-cmdb-management",
        "slug": "cmdb-management",
        "category": "CMDB",
        "difficulty": "Intermediate",
        "skills": ["CMDB", "CI relationships", "Script Includes", "IRE concepts"],
        "outcomes": [
            "Create server and application CIs and relate them",
            "Walk upstream dependants without looping",
            "Identify CIs that have no owner",
        ],
        "modules": ["CMDB", "Dependency views"],
    },
    {
        "num": "10",
        "folder": "10-it-asset-management",
        "slug": "it-asset-management",
        "category": "ITAM",
        "difficulty": "Intermediate",
        "skills": ["alm_hardware", "Business Rules", "Scheduled jobs", "Custom entitlement table"],
        "outcomes": [
            "Track hardware assignment and state",
            "Require an owner before an asset is In use",
            "Flag software installs that exceed purchased entitlements",
        ],
        "modules": ["Asset Management", "CMDB models"],
    },
    {
        "num": "11",
        "folder": "11-rest-api-integration",
        "slug": "rest-api-integration",
        "category": "Integration",
        "difficulty": "Advanced",
        "skills": ["Scripted REST", "REST Message", "OAuth concepts", "Idempotency"],
        "outcomes": [
            "Create one incident per external id",
            "Return correct status codes for invalid input",
            "Log outbound failures without putting secrets in code",
        ],
        "modules": ["Scripted REST APIs", "Outbound REST", "Incident"],
    },
    {
        "num": "12",
        "folder": "12-data-import-engine",
        "slug": "data-import-engine",
        "category": "Platform",
        "difficulty": "Intermediate",
        "skills": ["Import Sets", "Transform Maps", "Coalesce", "Transform scripts"],
        "outcomes": [
            "Load a computer CSV into a staging table",
            "Coalesce on serial number",
            "Skip incomplete rows and report transform results",
        ],
        "modules": ["Import Sets", "CMDB computers"],
    },
    {
        "num": "13",
        "folder": "13-acl-security-framework",
        "slug": "acl-security-framework",
        "category": "Security",
        "difficulty": "Advanced",
        "skills": ["Roles", "Table ACLs", "Field ACLs", "Impersonation testing"],
        "outcomes": [
            "Restrict confidential cases to the opener or assignee",
            "Hide confidential notes from case users",
            "Prove each access rule with an impersonation test",
        ],
        "modules": ["Access Control", "Custom tables"],
    },
    {
        "num": "14",
        "folder": "14-vulnerability-remediation",
        "slug": "vulnerability-remediation",
        "category": "Security",
        "difficulty": "Intermediate",
        "skills": ["Custom tables", "Business Rules", "Scheduled jobs", "CMDB ownership"],
        "outcomes": [
            "Set due dates from severity",
            "Assign findings to the CI support group",
            "Escalate overdue findings once and require remediation notes to close",
        ],
        "modules": ["Custom applications", "CMDB"],
    },
    {
        "num": "15",
        "folder": "15-ai-incident-assistant",
        "slug": "incident-resolution-assistant",
        "category": "Integration",
        "difficulty": "Advanced",
        "skills": ["Retrieval", "GlideRecordSecure", "UI Actions", "Script Includes"],
        "outcomes": [
            "Suggest similar resolved incidents and published knowledge",
            "Keep a human review before anything is saved",
            "Describe the MVP as rule-based retrieval, not a licensed AI product",
        ],
        "modules": ["Incident Management", "Knowledge Management"],
    },
]


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def section_list(text: str, heading: str) -> list[str]:
    pattern = rf"## {re.escape(heading)}\n(.*?)(?=\n## |\Z)"
    match = re.search(pattern, text, re.S)
    if not match:
        return []
    items = []
    for line in match.group(1).splitlines():
        line = line.strip()
        if re.match(r"^\d+\.\s+", line):
            items.append(re.sub(r"^\d+\.\s+", "", line))
        elif line.startswith("- "):
            items.append(line[2:])
    return items


def first_paragraph_after(text: str, heading: str) -> str:
    pattern = rf"## {re.escape(heading)}\n(.+?)(?=\n## |\Z)"
    match = re.search(pattern, text, re.S)
    if not match:
        return ""
    for line in match.group(1).splitlines():
        line = line.strip()
        if line and not line.startswith("#") and not line.startswith("|") and not line.startswith(">"):
            return line
    return ""


def parse_readme(text: str) -> dict:
    title = ""
    m = re.search(r"^# Project \d+:\s+(.+)$", text, re.M)
    if m:
        title = m.group(1).strip()
    mvp = ""
    m = re.search(r"\*\*MVP:\*\*\s*(.+)", text)
    if m:
        mvp = m.group(1).strip()
    cap = ""
    m = re.search(r"\*\*Capability class:\*\*\s*(.+)", text)
    if m:
        cap = m.group(1).strip()
    problem = ""
    lines = [ln.strip() for ln in text.splitlines()]
    for i, ln in enumerate(lines):
        if ln.startswith("# "):
            for later in lines[i + 1 :]:
                if later and not later.startswith("#") and not later.startswith(">") and not later.startswith("**"):
                    problem = later
                    break
            break
    demo = section_list(text, "Demonstration (5 minutes)")
    return {"title": title, "mvp": mvp, "capability": cap, "problem": problem, "demo": demo}


def parse_tests(text: str) -> list[dict]:
    rows = []
    for line in text.splitlines():
        if line.startswith("| TC"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) >= 4:
                rows.append(
                    {
                        "id": parts[0],
                        "type": parts[1],
                        "steps": parts[2],
                        "expected": parts[3],
                    }
                )
    return rows


def parse_interview(text: str) -> list[tuple[str, str]]:
    pairs = []
    blocks = re.split(r"\n(?=\*\*\d+\.)", text)
    for block in blocks:
        m = re.match(r"\*\*\d+\.\s*(.+?)\*\*\s*\n(.+)", block.strip(), re.S)
        if m:
            pairs.append((m.group(1).strip(), m.group(2).strip()))
    return pairs


def parse_data_rows(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        if line.startswith("| `") or line.startswith("| Table"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            rows.append(parts)
    return rows


def list_files(folder: Path, suffixes: tuple[str, ...]) -> list[Path]:
    found = []
    if not folder.exists():
        return found
    for path in sorted(folder.rglob("*")):
        if path.is_file() and path.suffix in suffixes and path.name != "README.md":
            found.append(path)
    return found


def copytree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def md_escape(text: str) -> str:
    return text.replace("\r\n", "\n")


def html_escape(text: str) -> str:
    return html.escape(text, quote=True)


def bullets(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items) if items else "- See the source requirements."


def numbered(items: list[str]) -> str:
    return "\n".join(f"{i}. {item}" for i, item in enumerate(items, 1)) if items else "1. Follow the implementation guide."


def load_project(meta: dict) -> dict:
    src = PROJECTS_SRC / meta["folder"]
    readme = parse_readme(read(src / "README.md"))
    req = read(src / "requirements.md")
    data = {
        **meta,
        **readme,
        "requirements": section_list(req, "Functional requirements"),
        "limitations": section_list(req, "Limitations"),
        "use_case": first_paragraph_after(req, "Business use case") or readme["problem"],
        "implementation": read(src / "implementation-guide.md"),
        "architecture": read(src / "architecture.md"),
        "data_model": read(src / "data-model.md"),
        "tests": parse_tests(read(src / "test-cases.md")),
        "interview": parse_interview(read(src / "interview-questions.md")),
        "resume_source": read(src / "resume-bullets.md"),
        "src_dir": src,
        "repo": f"servicenow-project-{meta['num']}-{meta['slug']}",
        "package": f"Student-{meta['num']}-Project-{meta['num']}.zip",
        "page": f"project-{meta['num']}.html",
        "download": f"downloads/Student-{meta['num']}-Project-{meta['num']}.zip",
        "scripts": list_files(src / "src", (".js", ".md", ".sh")),
        "diagrams": sorted((src / "diagrams").glob("*.mmd")) if (src / "diagrams").exists() else [],
        "samples": sorted(p for p in (src / "sample-data").glob("*") if p.name != "README.md")
        if (src / "sample-data").exists()
        else [],
    }
    return data


def script_blocks(project: dict) -> str:
    chunks = []
    files = list(project["scripts"])
    if project["num"] == "15":
        dep = PROJECTS_SRC / "08-duplicate-incident-detection" / "src" / "script-includes" / "DuplicateMatcher.js"
        files = [dep] + files
    for path in files:
        rel = path.name if path.name == "DuplicateMatcher.js" and project["num"] == "15" else path.relative_to(project["src_dir"]).as_posix()
        if path.name == "DuplicateMatcher.js" and project["num"] == "15" and "08-duplicate" in str(path):
            rel = "src/script-includes/DuplicateMatcher.js"
            note = (
                "Required helper. The source implementation guide for project 15 says ResolutionAssistant "
                "depends on DuplicateMatcher. This file is copied from project 08 so this package can be built "
                "on its own. It is a dependency, not a second assigned project."
            )
        else:
            note = "Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance."
        chunks.append(f"### `{rel}`\n\n{note}\n\n```javascript\n{read(path).rstrip()}\n```\n" if path.suffix == ".js" else f"### `{rel}`\n\n```\n{read(path).rstrip()}\n```\n")
    return "\n".join(chunks) if chunks else "No script files are required for this MVP beyond the configuration steps.\n"


def write_docs(project: dict, dest: Path) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    n = project["num"]
    title = project["title"]
    repo = project["repo"]

    (dest / "README.md").write_text(
        f"""# Student {n} — Project {n}: {title}

Assigned slot: **Student {n}**  
Assigned project: **Project {n} only**  
Suggested repository: `{repo}`

> Status: the scripts in this package are learning examples. They were syntax-checked. They have **not** been run or tested in a ServiceNow instance. Configure them in your own Personal Developer Instance, record your own results, and describe only work you actually completed.

## What this package is
This package contains the materials for Project {n} only. Do not add the other 14 projects to this repository.

## Business scenario
{project['use_case']}

## Project objective
{project['mvp']}

## Capability class
{project['capability']}

Capability legend: A = native platform, B = custom development in these materials, C = licensed product not required for the MVP, D = external system.

## Start here
1. Read `docs/01-objective-and-scenario.md`
2. Follow `docs/05-implementation-guide.md` in your PDI
3. Run every test in `docs/06-test-cases.md` and fill in your own results
4. Capture your own screenshots listed in `docs/13-screenshot-checklist.md`
5. Publish this folder to **your** GitHub account using `docs/08-github-publishing.md`
6. Fill resume and LinkedIn templates only after you can demonstrate the work

## Honesty
Claim only what you built and tested. Be ready to explain every script in a viva. Do not present this learning project as client or production work.
""",
        encoding="utf-8",
    )

    docs = dest / "docs"
    docs.mkdir(exist_ok=True)

    (docs / "01-objective-and-scenario.md").write_text(
        f"""# Objective and business scenario

## Project title
Project {n}: {title}

## Business scenario
{project['use_case']}

## Project objective
{project['mvp']}

## Business problem
{project['problem']}

## Why this matters
The source materials define this as an industry-style learning project for a ServiceNow Personal Developer Instance. The goal is a working configuration you can demonstrate, not a hosted production service.
""",
        encoding="utf-8",
    )

    (docs / "02-functional-requirements.md").write_text(
        f"""# Functional requirements

## Requirements from the source project
{numbered(project['requirements'])}

## Limitations stated in the source
{bullets(project['limitations'])}

## Out of scope unless you add a tested extension
- Licensed products named in the capability class
- External systems named as advanced or D-class work
- Any result that you have not observed in your own instance
""",
        encoding="utf-8",
    )

    arch = project["architecture"]
    (docs / "03-technical-architecture.md").write_text(
        f"""# Technical architecture

The diagrams below are the architecture diagrams supplied with this project.

{arch}

## Modules involved
{bullets(project['modules'])}

## Technologies used
{bullets(project['skills'] + ['ServiceNow Personal Developer Instance', 'JavaScript', 'Mermaid', 'Git and GitHub'])}
""",
        encoding="utf-8",
    )

    (docs / "04-data-model.md").write_text(project["data_model"] + "\n", encoding="utf-8")

    (docs / "05-implementation-guide.md").write_text(
        f"""# Step-by-step configuration

Do this in **your** Personal Developer Instance. These steps expand the original implementation guide. They do not prove the application works until you test it.

## Common setup
1. Request a free PDI at https://developer.servicenow.com and sign in as admin.
2. Note your release name. State values and plugin availability can differ by release.
3. These materials use global scope and `u_` names, as the source does.
4. Create update set `STU_{n}` and make it current before you build.
5. ACL edits need the elevated `security_admin` role.
6. Export your update set often. PDIs hibernate.

## Original implementation guide
{project['implementation']}

## Copy-paste script examples
Paste each script into the record type named in its header. After pasting, save the record and run the test cases. If your release rejects a field name or state value, record the difference. Do not invent a passing result.

{script_blocks(project)}

## Sample data
Load sample files only after the referenced groups, users or CIs exist in your instance. The sample files use fictitious values.

## What you must do yourself
- Create the records in the instance
- Confirm each positive and negative test
- Capture screenshots
- Write what failed and what you changed
""",
        encoding="utf-8",
    )

    test_rows = "\n".join(
        f"| {t['id']} | {t['type']} | {t['steps']} | {t['expected']} |  |  |" for t in project["tests"]
    )
    (docs / "06-test-cases.md").write_text(
        f"""# Test cases and expected results

Fill **Actual result** and **Pass/Fail** yourself after you run the test in your PDI. Empty cells mean the test has not been run.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
{test_rows}

## How to record a result
1. Note the instance release.
2. Perform the steps exactly.
3. Write what the instance actually did.
4. If the result differs from the expected result, keep the failure and fix the configuration. Do not rewrite the expected result to match a failure.
""",
        encoding="utf-8",
    )

    checks = [
        "PDI is available and update set STU_%s is current" % n,
        "Every required table and field from the data model exists",
        "Every script in src/ is saved on the record named in its header",
        "Security notes from the implementation guide are applied",
        "Every test case has an actual result and Pass/Fail value",
        "Screenshot checklist items are captured from your own instance",
        "README describes only work you completed",
        "Repository contains only Project %s" % n,
        "No password, token or instance credential is committed",
    ]
    (docs / "07-validation-checklist.md").write_text(
        "# Validation checklist\n\n" + "\n".join(f"- [ ] {c}" for c in checks) + "\n",
        encoding="utf-8",
    )

    (docs / "08-github-publishing.md").write_text(
        f"""# GitHub publishing instructions

Publish this project to **your own** GitHub account. Do not use a faculty account. Do not paste a password or access token into any file, chat, or remote URL.

## Suggested repository name
`{repo}`

## Browser method
1. Sign in at https://github.com with your own account.
2. Create a new repository named `{repo}`.
3. Leave it empty. Do not add a README on GitHub if you will upload this folder.
4. Upload the extracted package files, or use GitHub Desktop.
5. Confirm the repository shows this README and only Project {n} files.
6. Make the repository public only when your faculty asks for a public link.

## Command-line method
```bash
cd Student-{n}-Project-{n}
git init
git add .
git status
git commit -m "Add Project {n} learning package and my implementation notes"
git branch -M main
git remote add origin https://github.com/<YOUR_GITHUB_USERNAME>/{repo}.git
git push -u origin main
```

Sign in through the browser prompt, Git Credential Manager, GitHub CLI, or SSH. If a command asks for a password, stop and use the official GitHub login flow instead.

## Optional helper
From the extracted package:

```bash
bash scripts/publish-to-github.sh
```

The helper checks Git, checks whether GitHub authentication is already available, and then helps you create the repository in **your** account. It never asks for a password and never prints a token.

## After publishing
- Replace `<YOUR_NAME>` in your notes with your name.
- Add your own screenshots under `screenshots/`.
- Commit again after you add test evidence.
""",
        encoding="utf-8",
    )

    (docs / "09-resume-template.md").write_text(
        f"""# Resume project description template

Use this only after you have configured and tested the project. Delete any line you did not complete.

**Project:** {title}  
**Type:** Academic / personal project in a ServiceNow Personal Developer Instance  
**Link:** `<YOUR_GITHUB_URL>`

## Fill-in description
Academic project in a ServiceNow PDI. I configured `<WHAT YOU BUILT>` using `<TABLES AND TOOLS YOU USED>`. I verified it by `<HOW YOU TESTED IT>`.

## Source example bullet
The original materials include this example. Use it only if it matches work you built and tested:

{project['resume_source']}

## Rules
- Label the work as an academic or personal project.
- Do not invent percentages, customers, certifications or production use.
- Do not list a test you did not run.
""",
        encoding="utf-8",
    )

    (docs / "10-linkedin-template.md").write_text(
        f"""# LinkedIn project description template

Use this after you can demonstrate the project.

## Project entry
I built **{title}** in my ServiceNow Personal Developer Instance.

- Problem: {project['problem']}
- What I configured: `<YOUR CONFIGURATION>`
- How I tested it: `<YOUR TEST EVIDENCE>`
- Repository: `<YOUR_GITHUB_URL>`

## Short post
I completed a ServiceNow learning project: {title}. Problem: {project['problem']} I configured the solution in a PDI and recorded my own test evidence here: `<YOUR_GITHUB_URL>`.

## Rules
- Mask instance URLs and personal data in screenshots.
- Do not present a learning project as client work.
- Describe project 15 as rule-based retrieval unless you actually built and tested an advanced extension.
"""
        if n == "15"
        else f"""# LinkedIn project description template

Use this after you can demonstrate the project.

## Project entry
I built **{title}** in my ServiceNow Personal Developer Instance.

- Problem: {project['problem']}
- What I configured: `<YOUR CONFIGURATION>`
- How I tested it: `<YOUR TEST EVIDENCE>`
- Repository: `<YOUR_GITHUB_URL>`

## Short post
I completed a ServiceNow learning project: {title}. Problem: {project['problem']} I configured the solution in a PDI and recorded my own test evidence here: `<YOUR_GITHUB_URL>`.

## Rules
- Mask instance URLs and personal data in screenshots.
- Do not present a learning project as client work.
""",
        encoding="utf-8",
    )

    qa = "\n\n".join(f"**{q}**  \n{a}" for q, a in project["interview"])
    (docs / "11-interview-questions.md").write_text(
        f"""# Interview questions and answers

These answers come from the source project materials. Practise explaining them in your own words, using what you observed in your instance.

{qa}

## Demonstration outline from the source README
{numbered(project['demo'])}
""",
        encoding="utf-8",
    )

    (docs / "12-completion-checklist.md").write_text(
        f"""# Student completion checklist

- [ ] I opened only Student {n} / Project {n}
- [ ] I configured the project in my own PDI
- [ ] I ran every test case and recorded the actual result
- [ ] I captured my own screenshots
- [ ] I can explain each script and one limitation
- [ ] I published the work to my own GitHub repository `{repo}`
- [ ] My resume and LinkedIn text describe only completed, tested work
- [ ] I did not commit secrets
""",
        encoding="utf-8",
    )

    (docs / "13-screenshot-checklist.md").write_text(
        """# Screenshot checklist

Add only your own screenshots. Hide the instance URL, emails and personal data. Do not use screenshots supplied by someone else.

- [ ] Update set or application scope used for the build
- [ ] Table or form configuration
- [ ] Each script record
- [ ] Flow, SLA, catalog, ACL or scheduled job records required by this project
- [ ] Security configuration
- [ ] One positive test result
- [ ] One negative test result
- [ ] GitHub repository showing your commits
""",
        encoding="utf-8",
    )

    # Preserve original source materials
    original = dest / "original-source"
    copytree(project["src_dir"], original)
    old_page = original / "index.html"
    if old_page.exists():
        old_page.unlink()
    # Project 15 dependency
    if n == "15":
        dep_dir = dest / "src" / "script-includes"
        dep_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(
            PROJECTS_SRC / "08-duplicate-incident-detection" / "src" / "script-includes" / "DuplicateMatcher.js",
            dep_dir / "DuplicateMatcher.js",
        )
        (dep_dir / "DEPENDENCY.txt").write_text(
            "DuplicateMatcher.js is required by ResolutionAssistant.js. "
            "It is copied from the project 08 source so Student 15 can implement the assigned project. "
            "Student 15 is not assigned project 08.\n",
            encoding="utf-8",
        )

    # Working copies of implementation files
    for name in ("src", "diagrams", "sample-data", "screenshots", "deployment"):
        src = project["src_dir"] / name
        if src.exists():
            target = dest / name
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(src, target)
    if n == "15":
        shutil.copy2(
            PROJECTS_SRC / "08-duplicate-incident-detection" / "src" / "script-includes" / "DuplicateMatcher.js",
            dest / "src" / "script-includes" / "DuplicateMatcher.js",
        )

    scripts_dir = dest / "scripts"
    scripts_dir.mkdir(exist_ok=True)
    helper = (ROOT / "scripts" / "publish-to-github.sh").read_text(encoding="utf-8")
    helper = helper.replace("__REPO_NAME__", repo).replace("__STUDENT_SLOT__", n)
    (scripts_dir / "publish-to-github.sh").write_text(helper, encoding="utf-8")
    os.chmod(scripts_dir / "publish-to-github.sh", 0o755)

    (dest / "screenshots").mkdir(exist_ok=True)
    shot = dest / "screenshots" / "README.md"
    if not shot.exists():
        shot.write_text("# Screenshots\n\nAdd your own screenshots here after testing.\n", encoding="utf-8")


def zip_dir(src: Path, dest_zip: Path, arc_root: str) -> None:
    if dest_zip.exists():
        dest_zip.unlink()
    with zipfile.ZipFile(dest_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(src.rglob("*")):
            if path.is_file():
                zf.write(path, arcname=str(Path(arc_root) / path.relative_to(src)))


def page_shell(title: str, body: str, current: str = "") -> str:
    def nav(href: str, label: str, key: str) -> str:
        cur = ' aria-current="page"' if current == key else ""
        return f'<a href="{href}"{cur}>{label}</a>'

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html_escape(title)} | ServiceNow Industry Project Hub</title>
  <meta name="description" content="ServiceNow Industry Project Hub for 15 assigned student projects.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet">
  <link rel="icon" href="{'../' if current != 'home' else ''}favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{'../' if current != 'home' else ''}assets/styles.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="topbar">
    <div class="topbar-inner">
      <a class="brand" href="{'../' if current != 'home' else ''}index.html">
        <span class="mark">SN</span>
        <span>ServiceNow Industry Project Hub<small>15 STUDENTS · 15 PROJECTS</small></span>
      </a>
      <button class="nav-toggle" data-nav-toggle aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav class="nav" id="site-nav" data-nav>
        {nav('../index.html#projects' if current != 'home' else '#projects', 'Projects', 'projects')}
        {nav('../index.html#assignments' if current != 'home' else '#assignments', 'Assignments', 'assignments')}
        {nav('../faculty/index.html' if current != 'home' else 'faculty/index.html', 'Faculty', 'faculty')}
        {nav('../guides/student-github.html' if current != 'home' else 'guides/student-github.html', 'GitHub guide', 'github')}
      </nav>
    </div>
  </header>
  {body}
  <footer class="footer">
    <div class="footer-inner">
      <span>ServiceNow Industry Project Hub · One project per student</span>
      <span><a href="{'../guides/faculty.html' if current != 'home' else 'guides/faculty.html'}">Faculty guide</a> · Learning materials, not a hosted ServiceNow instance</span>
    </div>
  </footer>
  <script src="{'../' if current != 'home' else ''}assets/app.js"></script>
</body>
</html>
"""


def list_html(items: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{html_escape(i)}</li>" for i in items) + "</ul>"


def write_project_page(project: dict) -> None:
    n = project["num"]
    diagrams = []
    for path in project["diagrams"]:
        diagrams.append(
            f"<h3>{html_escape(path.stem.replace('-', ' ').title())}</h3>"
            f'<div class="diagram"><pre class="mermaid">{html_escape(read(path))}</pre></div>'
        )
    tests = "".join(
        f"<tr><td>{html_escape(t['id'])}</td><td>{html_escape(t['type'])}</td>"
        f"<td>{html_escape(t['steps'])}</td><td>{html_escape(t['expected'])}</td></tr>"
        for t in project["tests"]
    )
    data_rows = parse_data_rows(project["data_model"])
    data_html = ""
    if data_rows:
        head, *body = data_rows
        data_html = "<div class='table-wrap'><table class='data'><thead><tr>" + "".join(
            f"<th>{html_escape(c)}</th>" for c in head
        ) + "</tr></thead><tbody>"
        for row in body:
            data_html += "<tr>" + "".join(f"<td>{html_escape(c)}</td>" for c in row) + "</tr>"
        data_html += "</tbody></table></div>"

    impl_steps = section_list(project["implementation"], "Steps")
    body = f"""
  <main id="main">
    <section class="detail-hero">
      <div class="wrap">
        <div class="crumb"><a href="../index.html">Home</a> / <a href="../index.html#projects">Projects</a> / Project {n}</div>
        <div class="eyebrow"><i></i> STUDENT {n} · PROJECT {n} · {html_escape(project['category'].upper())}</div>
        <h1>{html_escape(project['title'])}</h1>
        <p>{html_escape(project['problem'])}</p>
        <div class="detail-actions">
          <a class="btn btn-primary" href="../{project['download']}" download>Download Project Package</a>
          <a class="btn btn-ghost" href="../guides/student-github.html">GitHub publishing guide</a>
        </div>
      </div>
    </section>
    <div class="wrap layout">
      <aside class="toc" aria-label="Project sections">
        <a href="#title">1. Project title</a>
        <a href="#scenario">2. Business scenario</a>
        <a href="#overview">3. Project overview</a>
        <a href="#problem">4. Business problem</a>
        <a href="#architecture">5. Technical architecture</a>
        <a href="#modules">6. Modules involved</a>
        <a href="#requirements">7. Functional requirements</a>
        <a href="#tech">8. Technologies used</a>
        <a href="#roadmap">9. Implementation roadmap</a>
        <a href="#deliverables">10. Deliverables</a>
        <a href="#testing">11. Testing requirements</a>
        <a href="#resume">12. Resume description</a>
        <a href="#download">13. Download</a>
      </aside>
      <div>
        <section class="block" id="title"><h2>1. Project title</h2><p>Project {n}: {html_escape(project['title'])}</p><p>Assigned to Student {n} only.</p></section>
        <section class="block" id="scenario"><h2>2. Business scenario</h2><p>{html_escape(project['use_case'])}</p></section>
        <section class="block" id="overview"><h2>3. Project overview</h2><p>{html_escape(project['mvp'])}</p><p>{html_escape(project['capability'])}</p><div class="chips"><span class="pill">{html_escape(project['difficulty'])}</span><span class="pill navy">{html_escape(project['category'])}</span></div></section>
        <section class="block" id="problem"><h2>4. Business problem</h2><p>{html_escape(project['problem'])}</p></section>
        <section class="block" id="architecture"><h2>5. Technical architecture</h2>{''.join(diagrams)}{data_html}</section>
        <section class="block" id="modules"><h2>6. Modules involved</h2>{list_html(project['modules'])}</section>
        <section class="block" id="requirements"><h2>7. Functional requirements</h2>{list_html(project['requirements'])}<h3>Limitations</h3>{list_html(project['limitations'])}</section>
        <section class="block" id="tech"><h2>8. Technologies used</h2>{list_html(project['skills'] + ['ServiceNow PDI', 'JavaScript', 'GitHub'])}</section>
        <section class="block" id="roadmap"><h2>9. Implementation roadmap</h2><ol>{''.join(f'<li>{html_escape(s)}</li>' for s in (impl_steps or ['Follow the package implementation guide.']))}</ol><p>The downloadable package contains the copy-paste scripts and the full configuration guide.</p></section>
        <section class="block" id="deliverables"><h2>10. Deliverables</h2>{list_html(['Configured project in your own PDI', 'Completed test cases with your actual results', 'Your own screenshots', 'GitHub repository ' + project['repo'], 'Resume and LinkedIn text based on tested work'])}</section>
        <section class="block" id="testing"><h2>11. Testing requirements</h2><div class="table-wrap"><table class="data"><thead><tr><th>ID</th><th>Type</th><th>Steps</th><th>Expected result</th></tr></thead><tbody>{tests}</tbody></table></div><p>Record actual results yourself. These expected results have not been verified in a ServiceNow instance by this hub.</p></section>
        <section class="block" id="resume"><h2>12. Resume description</h2><p>Academic project in a ServiceNow PDI. After you build and test the work, describe what you configured and how you verified it. Do not copy a finished claim before the work is done.</p><pre>{html_escape(project['resume_source'])}</pre></section>
        <section class="block" id="download"><h2>13. Download Project Package</h2><p>This button downloads only <code>{html_escape(project['package'])}</code>.</p><a class="btn btn-primary" href="../{project['download']}" download>Download Project Package</a></section>
        <div class="notice"><strong>Status</strong><div>Scripts are syntax-checked learning examples. They have not been executed in a ServiceNow instance as part of this website build. Students must configure, test and document their own PDI work.</div></div>
      </div>
    </div>
  </main>
  <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
"""
    # page_shell uses ../ for non-home. Good.
    html_doc = page_shell(f"Project {n}: {project['title']}", body, current="project")
    (ROOT / "website" / "projects" / project["page"]).write_text(html_doc, encoding="utf-8")


def write_home(projects: list[dict]) -> None:
    cards_note = ""
    assignment_rows = "\n".join(
        f"<tr><td>Student {p['num']}</td><td>Project {p['num']}</td><td>{html_escape(p['title'])}</td>"
        f"<td><a href='projects/{p['page']}'>Open assigned page</a></td></tr>"
        for p in projects
    )
    filters = ["all", "ITSM", "Catalog", "Platform", "CMDB", "ITAM", "Security", "Integration"]
    filter_html = "".join(
        f'<button class="filter{" active" if f == "all" else ""}" data-filter="{f}">{"All projects" if f == "all" else f}</button>'
        for f in filters
    )
    body = f"""
  <main id="main">
    <section class="hero">
      <div class="wrap hero-grid">
        <div>
          <div class="eyebrow"><i></i> FACULTY DISTRIBUTION HUB</div>
          <h1>One student.<br><em>One ServiceNow project.</em></h1>
          <p>Fifteen industry projects, fifteen assignment slots. Each student downloads only the assigned package, builds it in a Personal Developer Instance, and publishes it to their own GitHub account.</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="#assignments">Find your assignment</a>
            <a class="btn btn-ghost" href="#projects">Browse all projects</a>
          </div>
        </div>
        <aside class="hero-panel">
          <div class="stat-grid">
            <div class="stat"><strong>15</strong><span>Industry projects</span></div>
            <div class="stat"><strong>15</strong><span>Student slots</span></div>
            <div class="stat"><strong>1:1</strong><span>One project each</span></div>
            <div class="stat"><strong>Own</strong><span>GitHub account</span></div>
          </div>
        </aside>
      </div>
    </section>

    <section class="section" id="assignments">
      <div class="wrap">
        <div class="section-head">
          <div>
            <h2>Assignment slots</h2>
            <p>Faculty assigns Student 01 to Project 01, and so on. No student account is required. Open the row that matches your slot.</p>
          </div>
        </div>
        <div class="table-wrap">
          <table class="assign-table">
            <thead><tr><th>Student</th><th>Project</th><th>Title</th><th>Page</th></tr></thead>
            <tbody>{assignment_rows}</tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section alt" id="projects">
      <div class="wrap">
        <div class="section-head">
          <div>
            <h2>Project library</h2>
            <p>Search by title, skill or module. Each card opens one project page. The download on that page contains only that project.</p>
          </div>
          <div><strong id="result-count">15</strong> shown</div>
        </div>
        <div class="toolbar">
          <label class="search"><span>Search</span><input id="search" type="search" placeholder="Search projects, skills or modules" aria-label="Search projects"></label>
          <div class="filters">{filter_html}</div>
        </div>
        <div class="project-grid" id="project-grid"></div>
        <div class="empty" id="empty-state">No projects match that search.</div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="notice"><strong>Important</strong><div>This website distributes learning materials. It does not run ServiceNow. The supplied scripts have not been tested in a ServiceNow instance. Students must configure and test their assigned project before describing it as completed.</div></div>
      </div>
    </section>
  </main>
  <script src="assets/projects.js"></script>
"""
    (ROOT / "website" / "index.html").write_text(page_shell("Home", body, current="home"), encoding="utf-8")


def write_faculty(projects: list[dict]) -> None:
    rows = []
    for p in projects:
        rows.append(
            f"""<tr data-student-row="Student {p['num']}" data-project="Project {p['num']}" data-title="{html_escape(p['title'])}" data-package="{p['package']}" data-repo="{p['repo']}">
              <td>Student {p['num']}</td>
              <td><input data-name type="text" maxlength="80" placeholder="Student name" aria-label="Student {p['num']} name"></td>
              <td>Project {p['num']}</td>
              <td>{html_escape(p['title'])}</td>
              <td><a href="../{p['download']}" download>{p['package']}</a></td>
              <td><code>{p['repo']}</code></td>
            </tr>"""
        )
    body = f"""
  <main id="main" class="section">
    <div class="wrap">
      <div class="section-head">
        <div>
          <h2>Faculty assignment dashboard</h2>
          <p>Names stay in this browser only. Nothing is sent to a server. Export the list when you are ready.</p>
        </div>
      </div>
      <div class="faculty-tools">
        <button class="btn btn-primary" id="export-csv" type="button">Export assignment CSV</button>
        <button class="btn btn-line" id="clear-names" type="button">Clear names on this browser</button>
        <a class="btn btn-navy" href="../guides/faculty.html">Faculty management guide</a>
      </div>
      <p class="hint">Student 01 receives Project 01. Student 15 receives Project 15. Do not give every student all 15 packages.</p>
      <div class="table-wrap">
        <table class="faculty-table">
          <thead><tr><th>Student</th><th>Student name</th><th>Project</th><th>Title</th><th>Package</th><th>Repository</th></tr></thead>
          <tbody>
            {''.join(rows)}
          </tbody>
        </table>
      </div>
    </div>
  </main>
  <script src="../assets/faculty.js"></script>
"""
    (ROOT / "website" / "faculty" / "index.html").write_text(
        page_shell("Faculty dashboard", body, current="faculty"), encoding="utf-8"
    )


def write_guides(projects: list[dict]) -> None:
    repo_list = "".join(f"<li>Student {p['num']}: <code>{p['repo']}</code></li>" for p in projects)
    student = f"""
  <main id="main" class="section"><div class="wrap">
    <h1>Student GitHub publishing guide</h1>
    <p>Publish only your assigned project, and only to your own GitHub account.</p>
    <ol>
      <li>Open the hub and find your student slot.</li>
      <li>Open that project page and download that package only.</li>
      <li>Extract the ZIP.</li>
      <li>Create a repository in your own GitHub account. Suggested names:</li>
    </ol>
    <ul>{repo_list}</ul>
    <p>Use the publishing steps inside your package, or run <code>bash scripts/publish-to-github.sh</code> from the extracted folder.</p>
    <p>Never share a GitHub password. Never paste a token into the repository. The faculty account must not be used to publish student repositories.</p>
  </div></main>
"""
    faculty = """
  <main id="main" class="section"><div class="wrap">
    <h1>Faculty management guide</h1>
    <ol>
      <li>Open the faculty dashboard.</li>
      <li>Enter each student name. Names stay in the browser local storage.</li>
      <li>Export the assignment CSV.</li>
      <li>Give each student the hub URL and their slot number.</li>
      <li>Each student downloads only the matching package and publishes to their own GitHub account.</li>
    </ol>
    <p>Evaluate with the student's own screenshots, test results, repository history and a viva. The source rubric is in the faculty folder of the repository.</p>
    <p>Do not treat a downloaded package as proof that the ServiceNow application works. The examples were not runtime-tested in an instance for this distribution.</p>
  </div></main>
"""
    (ROOT / "website" / "guides" / "student-github.html").write_text(
        page_shell("Student GitHub guide", student, current="github"), encoding="utf-8"
    )
    (ROOT / "website" / "guides" / "faculty.html").write_text(
        page_shell("Faculty guide", faculty, current="faculty"), encoding="utf-8"
    )


def write_faculty_files(projects: list[dict]) -> None:
    faculty = ROOT / "faculty"
    faculty.mkdir(exist_ok=True)
    csv_path = faculty / "student-assignment-list.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            ["Student slot", "Student name", "Project number", "Project title", "Package", "Suggested repository"]
        )
        for p in projects:
            writer.writerow([f"Student {p['num']}", "", f"Project {p['num']}", p["title"], p["package"], p["repo"]])
    shutil.copy2(csv_path, ROOT / "website" / "faculty" / "student-assignment-list.csv")

    (faculty / "FACULTY-MANAGEMENT-GUIDE.md").write_text(
        """# Faculty management guide

## Distribution rule
Exactly 15 students. Exactly 15 projects. Student N receives Project N only.

| Student | Project |
|---|---|
| Student 01 | Project 01 Enterprise ITSM Incident Management |
| Student 02 | Project 02 Automated Incident Assignment |
| Student 03 | Project 03 SLA Monitoring and Escalation |
| Student 04 | Project 04 Employee Onboarding and Offboarding |
| Student 05 | Project 05 Access Request Approval Automation |
| Student 06 | Project 06 Hardware Request Service Catalog |
| Student 07 | Project 07 Change Risk Assessment Engine |
| Student 08 | Project 08 Duplicate Incident Detection |
| Student 09 | Project 09 CMDB and CI Relationship Management |
| Student 10 | Project 10 Hardware and Software Asset Management |
| Student 11 | Project 11 REST API Integration Framework |
| Student 12 | Project 12 Data Import and Transformation Engine |
| Student 13 | Project 13 Role-Based Access Control and ACL Security |
| Student 14 | Project 14 Vulnerability Remediation Management |
| Student 15 | Project 15 Incident Resolution Assistant |

## How to run the cohort
1. Share the central website URL.
2. Tell each student their slot number.
3. The student opens that project page and downloads that package.
4. The student builds in their own PDI, records test results, and publishes to their own GitHub account.
5. Use the faculty dashboard to record names locally and export CSV.

## Privacy
The website does not require student accounts. The faculty name fields stay in the browser. Do not publish a filled assignment CSV if it contains student names.

## Evaluation
Use the student's screenshots, completed test sheet, repository and viva. The source faculty rubric remains:

| Criterion | Points |
|---|---|
| Architecture and data model | 15 |
| Implementation and code quality | 25 |
| Security and error handling | 10 |
| Testing with evidence | 20 |
| README and documentation | 10 |
| Live demonstration | 10 |
| Viva / explanation of code | 10 |

## Integrity
Require evidence the student configured and tested the work. A downloaded package is starter material, not a completed project. The example code has not been runtime-tested in a ServiceNow instance for this hub.
""",
        encoding="utf-8",
    )

    (faculty / "STUDENT-GITHUB-PUBLISHING-GUIDE.md").write_text(
        """# Student GitHub publishing guide

1. Open the project hub.
2. Open the project page for your assigned slot.
3. Download only that package.
4. Extract it.
5. Create a repository in your own GitHub account, using the suggested name in the package README.
6. Publish with GitHub Desktop, the GitHub website, or `bash scripts/publish-to-github.sh`.
7. Sign in with the official GitHub login flow. Never send a password or token to faculty chat.
8. After you implement and test the project in your PDI, commit your notes, screenshots and test results.

Faculty must not publish student repositories from the faculty GitHub account.
""",
        encoding="utf-8",
    )


def write_catalog_js(projects: list[dict]) -> None:
    payload = []
    for p in projects:
        payload.append(
            {
                "slot": p["num"],
                "number": int(p["num"]),
                "title": p["title"],
                "description": p["problem"],
                "category": p["category"],
                "difficulty": p["difficulty"],
                "skills": p["skills"],
                "page": p["page"],
                "download": p["download"],
            }
        )
    (ROOT / "website" / "assets" / "projects.js").write_text(
        "window.HUB_PROJECTS = " + json.dumps(payload, indent=2) + ";\n",
        encoding="utf-8",
    )


def write_root_readme(projects: list[dict]) -> None:
    lines = [
        "# ServiceNow Student Project Platform",
        "",
        "Central distribution system for **ServiceNow Industry Project Hub**.",
        "",
        "Each of 15 students receives one different project. Packages are isolated.",
        "",
        "## Assignment",
        "",
        "| Student | Project | Package | Repository |",
        "|---|---|---|---|",
    ]
    for p in projects:
        lines.append(f"| Student {p['num']} | {p['title']} | `{p['package']}` | `{p['repo']}` |")
    lines += [
        "",
        "## Layout",
        "",
        "- `website/` public hub",
        "- `projects/project-01` … `project-15` project resources",
        "- `student-packages/` 15 ZIP files",
        "- `faculty/` faculty guide and assignment CSV",
        "- `scripts/` build, validate and GitHub helper",
        "",
        "## Status",
        "",
        "Source scripts were syntax-checked. They have not been run in a ServiceNow instance. Do not claim runtime success without student or faculty PDI evidence.",
        "",
        "## Rebuild",
        "",
        "```bash",
        "python3 scripts/build_platform.py",
        "python3 scripts/validate_platform.py",
        "```",
        "",
    ]
    (ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    if not PROJECTS_SRC.exists():
        raise SystemExit(f"Source projects not found: {PROJECTS_SRC}")

    for path in [
        ROOT / "projects",
        ROOT / "student-packages",
        ROOT / "website" / "downloads",
        ROOT / "website" / "projects",
    ]:
        path.mkdir(parents=True, exist_ok=True)

    # clean generated project dirs and packages
    for child in (ROOT / "projects").glob("project-*"):
        if child.is_dir():
            shutil.rmtree(child)
    for z in (ROOT / "student-packages").glob("*.zip"):
        z.unlink()
    for z in (ROOT / "website" / "downloads").glob("*.zip"):
        z.unlink()

    projects = [load_project(meta) for meta in META]
    if len(projects) != 15:
        raise SystemExit("Expected 15 projects")

    build_root = ROOT / ".package-build"
    if build_root.exists():
        shutil.rmtree(build_root)
    build_root.mkdir()

    for project in projects:
        project_dir = ROOT / "projects" / f"project-{project['num']}"
        package_dir = build_root / f"Student-{project['num']}-Project-{project['num']}"
        write_docs(project, project_dir)
        write_docs(project, package_dir)
        zip_path = ROOT / "student-packages" / project["package"]
        zip_dir(package_dir, zip_path, package_dir.name)
        shutil.copy2(zip_path, ROOT / "website" / "downloads" / project["package"])
        write_project_page(project)

    write_catalog_js(projects)
    write_home(projects)
    write_faculty(projects)
    write_guides(projects)
    write_faculty_files(projects)
    write_root_readme(projects)

    # website copies of guides
    shutil.copy2(ROOT / "faculty" / "FACULTY-MANAGEMENT-GUIDE.md", ROOT / "website" / "guides" / "FACULTY-MANAGEMENT-GUIDE.md")
    shutil.copy2(ROOT / "faculty" / "STUDENT-GITHUB-PUBLISHING-GUIDE.md", ROOT / "website" / "guides" / "STUDENT-GITHUB-PUBLISHING-GUIDE.md")
    (ROOT / "website" / ".nojekyll").write_text("", encoding="utf-8")
    shutil.rmtree(build_root)
    from add_student_steps import main as add_student_steps
    add_student_steps()
    print("Built 15 projects and 15 packages")


if __name__ == "__main__":
    main()
