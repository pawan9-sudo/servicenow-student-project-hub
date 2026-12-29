# ServiceNow Student Project Platform

Central distribution system for **ServiceNow Industry Project Hub**.

Each of 15 students receives one different project. Packages are isolated.

## Assignment

| Student | Project | Package | Repository |
|---|---|---|---|
| Student 01 | Enterprise ITSM Incident Management | `Student-01-Project-01.zip` | `servicenow-project-01-incident-management` |
| Student 02 | Automated Incident Assignment | `Student-02-Project-02.zip` | `servicenow-project-02-automated-incident-assignment` |
| Student 03 | SLA Monitoring and Escalation | `Student-03-Project-03.zip` | `servicenow-project-03-sla-monitoring` |
| Student 04 | Employee Onboarding and Offboarding | `Student-04-Project-04.zip` | `servicenow-project-04-employee-onboarding` |
| Student 05 | Access Request Approval Automation | `Student-05-Project-05.zip` | `servicenow-project-05-access-request-approval` |
| Student 06 | Hardware Request Service Catalog | `Student-06-Project-06.zip` | `servicenow-project-06-hardware-service-catalog` |
| Student 07 | Change Risk Assessment Engine | `Student-07-Project-07.zip` | `servicenow-project-07-change-risk-assessment` |
| Student 08 | Duplicate Incident Detection | `Student-08-Project-08.zip` | `servicenow-project-08-duplicate-incident-detection` |
| Student 09 | CMDB and CI Relationship Management | `Student-09-Project-09.zip` | `servicenow-project-09-cmdb-management` |
| Student 10 | Hardware and Software Asset Management | `Student-10-Project-10.zip` | `servicenow-project-10-it-asset-management` |
| Student 11 | REST API Integration Framework | `Student-11-Project-11.zip` | `servicenow-project-11-rest-api-integration` |
| Student 12 | Data Import and Transformation Engine | `Student-12-Project-12.zip` | `servicenow-project-12-data-import-engine` |
| Student 13 | Role-Based Access Control and ACL Security | `Student-13-Project-13.zip` | `servicenow-project-13-acl-security-framework` |
| Student 14 | Vulnerability Remediation Management | `Student-14-Project-14.zip` | `servicenow-project-14-vulnerability-remediation` |
| Student 15 | AI-Powered Incident Resolution Assistant | `Student-15-Project-15.zip` | `servicenow-project-15-incident-resolution-assistant` |

## Layout

- `website/` public hub
- `projects/project-01` … `project-15` project resources
- `student-packages/` 15 ZIP files
- `faculty/` faculty guide and assignment CSV
- `scripts/` build, validate and GitHub helper

## Published site

- Website: https://pawan9-sudo.github.io/servicenow-student-project-hub/
- Repository: https://github.com/pawan9-sudo/servicenow-student-project-hub
- Project pages: `https://pawan9-sudo.github.io/servicenow-student-project-hub/projects/project-01.html` through `project-15.html`
- Packages: `https://pawan9-sudo.github.io/servicenow-student-project-hub/downloads/Student-01-Project-01.zip` through `Student-15-Project-15.zip`

## Status

Source scripts were syntax-checked. They have not been run in a ServiceNow instance. Do not claim runtime success without student or faculty PDI evidence.

## Rebuild

```bash
python3 scripts/build_platform.py
python3 scripts/validate_platform.py
```
