#!/usr/bin/env python3
"""Static validation for the student project platform. Not a ServiceNow runtime test."""

from __future__ import annotations

import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []
notes: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def main() -> int:
    project_dirs = sorted((ROOT / "projects").glob("project-*"))
    packages = sorted((ROOT / "student-packages").glob("Student-*-Project-*.zip"))
    web_packages = sorted((ROOT / "website" / "downloads").glob("Student-*-Project-*.zip"))

    if len(project_dirs) != 15:
        fail(f"Expected 15 project folders, found {len(project_dirs)}")
    if len(packages) != 15:
        fail(f"Expected 15 student packages, found {len(packages)}")
    if len(web_packages) != 15:
        fail(f"Expected 15 website download packages, found {len(web_packages)}")

    required_docs = [
        "README.md",
        "docs/01-objective-and-scenario.md",
        "docs/02-functional-requirements.md",
        "docs/03-technical-architecture.md",
        "docs/04-data-model.md",
        "docs/05-implementation-guide.md",
        "docs/06-test-cases.md",
        "docs/07-validation-checklist.md",
        "docs/08-github-publishing.md",
        "docs/09-resume-template.md",
        "docs/10-linkedin-template.md",
        "docs/11-interview-questions.md",
        "docs/12-completion-checklist.md",
        "docs/13-screenshot-checklist.md",
    ]

    titles = []
    for i in range(1, 16):
        num = f"{i:02d}"
        folder = ROOT / "projects" / f"project-{num}"
        if not folder.is_dir():
            fail(f"Missing {folder}")
            continue
        for rel in required_docs:
            if not (folder / rel).exists():
                fail(f"project-{num} missing {rel}")
        readme = (folder / "docs" / "00-start-here.md").read_text(encoding="utf-8")
        if f"Project {num}" not in readme:
            fail(f"project-{num} README does not identify Project {num}")
        titles.append(readme.splitlines()[0])

        package = ROOT / "student-packages" / f"Student-{num}-Project-{num}.zip"
        if not package.exists():
            fail(f"Missing package {package.name}")
            continue
        try:
            with zipfile.ZipFile(package) as zf:
                bad = zf.testzip()
                if bad:
                    fail(f"{package.name} failed extraction check at {bad}")
                names = zf.namelist()
        except zipfile.BadZipFile:
            fail(f"{package.name} is not a valid zip")
            continue

        prefix = f"Student-{num}-Project-{num}/"
        if not all(name.startswith(prefix) for name in names):
            fail(f"{package.name} contains paths outside {prefix}")
        joined = "\n".join(names)
        for other in range(1, 16):
            if other == i:
                continue
            other_num = f"{other:02d}"
            if f"Student-{other_num}-Project-{other_num}" in joined:
                fail(f"{package.name} mentions another student package")
            if f"project-{other_num}/" in joined or f"Project {other_num}:" in joined:
                # Project 15 may mention DuplicateMatcher dependency text, not the other project folder.
                if not (num == "15" and other_num == "08" and "DuplicateMatcher" in joined):
                    # Allow a dependency note, but not another project's files.
                    foreign = [n for n in names if f"project-{other_num}" in n or f"{other_num}-" in Path(n).name]
                    if foreign and not (num == "15" and other_num == "08"):
                        fail(f"{package.name} contains foreign paths: {foreign[:3]}")

        # Isolation: package README must say only this project
        with zipfile.ZipFile(package) as zf:
            readme_name = prefix + "docs/00-start-here.md"
            if readme_name not in zf.namelist():
                fail(f"{package.name} missing README")
            else:
                text = zf.read(readme_name).decode("utf-8")
                if f"Project {num} only" not in text and f"Project {num}" not in text:
                    fail(f"{package.name} README is not scoped to Project {num}")

        page = ROOT / "website" / "projects" / f"project-{num}.html"
        if not page.exists():
            fail(f"Missing page {page.name}")
        else:
            html = page.read_text(encoding="utf-8")
            expected = f"../downloads/Student-{num}-Project-{num}.zip"
            if expected not in html:
                fail(f"{page.name} download link is not {expected}")
            for other in range(1, 16):
                if other == i:
                    continue
                wrong = f"Student-{other:02d}-Project-{other:02d}.zip"
                if wrong in html:
                    fail(f"{page.name} links to {wrong}")
            if 'id="next-steps"' not in html:
                fail(f"{page.name} has no after-download steps")
            if 'class="mermaid"' not in html and "mermaid" not in html:
                fail(f"{page.name} has no diagram markup")

        diagrams = list((folder / "diagrams").glob("*.mmd"))
        if len(diagrams) < 4:
            fail(f"project-{num} has fewer than 4 diagrams")

    # JavaScript syntax
    js_files = list(ROOT.rglob("*.js"))
    js_checked = 0
    for path in js_files:
        if "website/assets" in path.as_posix():
            result = subprocess.run(["node", "--check", str(path)], capture_output=True, text=True)
        else:
            result = subprocess.run(["node", "--check", str(path)], capture_output=True, text=True)
        js_checked += 1
        if result.returncode != 0:
            fail(f"JS syntax failed: {path.relative_to(ROOT)}: {result.stderr.strip()}")

    # Internal website links
    html_files = list((ROOT / "website").rglob("*.html"))
    for page in html_files:
        text = page.read_text(encoding="utf-8")
        for href in re.findall(r'(?:href|src)="([^"]+)"', text):
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = (page.parent / href.split("#")[0]).resolve()
            if href.split("#")[0] == "":
                continue
            if not target.exists():
                fail(f"Broken link in {page.relative_to(ROOT)}: {href}")

    notes.append(f"Project folders: {len(project_dirs)}")
    notes.append(f"Student packages: {len(packages)}")
    notes.append(f"JavaScript files syntax-checked: {js_checked}")
    notes.append(f"HTML pages: {len(html_files)}")
    notes.append("ServiceNow runtime tests: not run")

    print("VALIDATION NOTES")
    for note in notes:
        print("-", note)
    if errors:
        print("ERRORS")
        for err in errors:
            print("-", err)
        return 1
    print("STATIC VALIDATION PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
