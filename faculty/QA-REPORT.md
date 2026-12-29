# Quality assurance report

Date: 2026-12-29  
Scope: static platform checks and website checks.  
Not in scope: ServiceNow runtime behaviour. No Personal Developer Instance was available, so no project was executed in ServiceNow.

## Source inspection
The uploaded archive contained 15 project folders:

1. Enterprise ITSM Incident Management
2. Automated Incident Assignment
3. SLA Monitoring and Escalation
4. Employee Onboarding and Offboarding
5. Access Request Approval Automation
6. Hardware Request Service Catalog
7. Change Risk Assessment Engine
8. Duplicate Incident Detection
9. CMDB and CI Relationship Management
10. Hardware and Software Asset Management
11. REST API Integration Framework
12. Data Import and Transformation Engine
13. Role-Based Access Control and ACL Security
14. Vulnerability Remediation Management
15. AI-Powered Incident Resolution Assistant

Original requirements, architecture, data models, scripts, diagrams, sample data, test cases and interview answers were preserved in each package under `original-source/`, and expanded into student documents.

## Checks performed

| Check | Result |
|---|---|
| Exactly 15 project folders | Pass |
| Exactly 15 student ZIP packages | Pass |
| Each package extracts | Pass |
| Each package contains only its assigned project | Pass |
| Project 15 includes DuplicateMatcher.js as a documented dependency of its own Script Include | Pass |
| Every project has its own README | Pass |
| Internal website links | Pass |
| All 15 project download buttons point to the matching ZIP | Pass |
| All 15 website ZIP URLs return HTTP 200 | Pass |
| Architecture diagrams render in the browser | Pass |
| JavaScript syntax check | Pass, 78 files |
| Homepage search and category filter | Pass |
| Faculty name field and CSV export | Pass |
| Desktop and mobile layout after overflow fix | Pass |
| GitHub Pages deployment | Pass. Public site: https://pawan9-sudo.github.io/servicenow-student-project-hub/ |
| Live homepage, faculty page, both guides, all 15 project pages and all 15 ZIP URLs | Pass, HTTP 200 |
| Live project download links | Pass. Each project page links only to its matching `Student-NN-Project-NN.zip` |
| Live ZIP bytes match the local packages | Pass. Each live ZIP extracted and contained no other student package |
| Live desktop and mobile browser check | Pass for homepage cards, search, category filter, project diagrams, downloads, faculty names, CSV export and both guides |
| Diagram contrast and mobile diagram sizing | Pass after a website fix. Diagram panels are light, labels are readable, and wide diagrams scroll inside their panel on a narrow screen |

## Incomplete or untested items
- No ServiceNow application was configured or tested in an instance.
- Example scripts were syntax-checked only.
- Expected test results in the packages are source expectations, not observed results.
- Student GitHub repositories are not created by the faculty account. Each student must publish to their own account.
- Diagram rendering on the website depends on the Mermaid CDN.
- GitHub Pages was verified at https://pawan9-sudo.github.io/servicenow-student-project-hub/ on 2026-12-29.
- Faculty student names are stored only in the browser that entered them.
