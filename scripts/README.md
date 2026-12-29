# Scripts

- `build_platform.py` rebuilds project folders, website pages and the 15 student ZIP files from the extracted source materials.
- `add_student_steps.py` adds each student's after-download and publishing steps to the website.
- `render_readme_images.mjs` renders README images with headless Chrome. `build_readmes.py` then writes the detailed READMEs and refreshes the ZIPs. After a full rebuild, run both and then `add_student_steps.py`.
- `validate_platform.py` runs static checks: package count, isolation, links, ZIP integrity and JavaScript syntax.
- `publish-to-github.sh` is the optional student helper. It checks Git and GitHub authentication, then publishes to the signed-in student's account. It never asks for a password or token.

These scripts do not connect to a ServiceNow instance.
