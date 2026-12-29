<p align="center"><img src="images/banner.png" alt="Vulnerability Remediation Management" width="900"></p>

# Vulnerability Remediation Management

![ServiceNow](https://img.shields.io/badge/Platform-ServiceNow-0b1f3a) ![Security](https://img.shields.io/badge/Category-Security-e87722) ![Intermediate](https://img.shields.io/badge/Level-Intermediate-1c3d66)

> **Status:** Starter project. The scripts are syntax-checked examples and have not yet been verified in a ServiceNow instance. Update this line after testing.

## Contents

- [Overview](#overview)
- [Business problem](#business-problem)
- [Features](#features)
- [Technologies](#technologies)
- [Architecture](#architecture)
- [Data model](#data-model)
- [Setup and installation](#setup-and-installation)
- [Implementation](#implementation)
- [Security](#security)
- [Sample data](#sample-data)
- [Testing and results](#testing-and-results)
- [Screenshots](#screenshots)
- [Issues and troubleshooting](#issues-and-troubleshooting)
- [Project tasks](#project-tasks)
- [Deployment](#deployment)
- [Demonstration](#demonstration)
- [Limitations and future work](#limitations-and-future-work)
- [Repository structure](#repository-structure)
- [Disclaimer](#disclaimer)

## Overview

A custom vulnerability tracking solution that helps security teams fix findings before their deadlines. Due dates depend on severity, from 7 days for critical findings to 90 days for low ones, and each finding goes to the affected CI's support group. Closing a finding requires remediation notes, and overdue items are escalated once.

| Item | Details |
|---|---|
| Project | 14: Vulnerability Remediation Management |
| Category | Security |
| Level | Intermediate |
| Platform | ServiceNow Personal Developer Instance (PDI) |
| Author | YOUR NAME |
| ServiceNow release | YOUR RELEASE |
| Repository | `servicenow-project-14-vulnerability-remediation` |

## Business problem

Security teams must fix vulnerabilities by severity deadlines.

### Objective

Custom findings table with due dates from severity, owner from the CI, and overdue escalation.

## Features

1. Due date: critical 7, high 30, medium 60, low 90 days
2. Assign to the CI support group
3. Closing needs remediation notes
4. Escalate overdue items once

## Technologies

**ServiceNow areas:** Custom applications, CMDB

**Skills and tools:** Custom tables, Business Rules, Scheduled jobs, CMDB ownership, ServiceNow Personal Developer Instance, JavaScript, Mermaid, Git and GitHub

**Capability notes:** B (custom learning model). C: Vulnerability Response (SecOps) is licensed. D: real findings come from an external scanner.

_A = native platform, B = custom development, C = licensed product, D = external system._

## Architecture

### System architecture

<p align="center"><img src="images/system.png" alt="System architecture" width="849"></p>

### Workflow

<p align="center"><img src="images/workflow.png" alt="Workflow" width="255"></p>

### Data flow

<p align="center"><img src="images/data-flow.png" alt="Data flow" width="878"></p>

### Integration flow

<p align="center"><img src="images/integration.png" alt="Integration flow" width="660"></p>

## Data model

| Table | Type | Fields |
|---|---|---|
| `u_vuln_finding` | Custom, extends task | u_cve (String), u_severity (Choice: critical, high, medium, low), u_remediation (String), u_escalated (True/False), cmdb_ci (inherited) |

### Relationships

<p align="center"><img src="images/tables.png" alt="Table relationships" width="426"></p>

## Setup and installation

### Prerequisites

- A ServiceNow PDI from https://developer.servicenow.com with admin access
- The elevated `security_admin` role for any ACL changes
- A GitHub account

### Prepare the instance

1. Sign in to the PDI and note the release name. State values and plugin availability can differ by release.
2. Go to **System Update Sets > Local Update Sets** and create update set `STU_14`.
3. Make `STU_14` the current update set before building. The project uses global scope and `u_` names.

### Build steps

1. Create u_vuln_finding extending Task
2. Set Support group on test CIs
3. Create the Business Rules and daily job
4. Register event `vuln.finding.overdue`
5. Use fictitious CVE ids such as CVE-0000-0001 in sample data

## Implementation

### Components

| File | Where and when it runs |
|---|---|
| [set_due_and_group.js](src/business-rules/set_due_and_group.js) | Business Rule · Table: u_vuln_finding · When: before · Insert |
| [require_evidence.js](src/business-rules/require_evidence.js) | Business Rule · Table: u_vuln_finding · When: before · Update · Condition: State changes to 3 (Closed Complete) |
| [overdue_job.js](src/scripts/overdue_job.js) | Scheduled Script Execution · Daily |

### Flow Designer

Optional: flow requests risk-acceptance approval from a security manager instead of remediation.

### Integration

Advanced: receive scanner results through the Scripted REST pattern in project 11.

### Source code

<details>
<summary><b>src/business-rules/require_evidence.js</b></summary>

```javascript
/*
 * Business Rule | Table: u_vuln_finding | When: before | Update | Condition: State changes to 3 (Closed Complete)
 */
(function executeRule(current, previous) {
    if (!current.getValue('u_remediation')) {
        gs.addErrorMessage('Record the remediation before closing.');
        current.setAbortAction(true);
    }
})(current, previous);
```

</details>

<details>
<summary><b>src/business-rules/set_due_and_group.js</b></summary>

```javascript
/*
 * Business Rule | Table: u_vuln_finding | When: before | Insert
 */
(function executeRule(current, previous) {
    var days = { critical: 7, high: 30, medium: 60, low: 90 }[current.getValue('u_severity')];
    if (!days) {
        gs.addErrorMessage('Select a severity.');
        current.setAbortAction(true);
        return;
    }
    var due = new GlideDateTime();
    due.addDaysUTC(days);
    current.setValue('due_date', due);
    if (current.assignment_group.nil() && !current.cmdb_ci.nil()) {
        current.setValue('assignment_group', current.cmdb_ci.support_group.toString());
    }
})(current, previous);
```

</details>

<details>
<summary><b>src/scripts/overdue_job.js</b></summary>

```javascript
/*
 * Scheduled Script Execution | Daily
 */
(function() {
    var f = new GlideRecord('u_vuln_finding');
    f.addActiveQuery();
    f.addQuery('due_date', '<', new GlideDateTime());
    f.addQuery('u_escalated', false);
    f.query();
    while (f.next()) {
        gs.eventQueue('vuln.finding.overdue', f, f.getValue('assignment_group'), f.getValue('u_severity'));
        f.setValue('u_escalated', true);
        f.update();
    }
})();
```

</details>

## Security

Create role `u_vuln_analyst`; restrict read and write to it and the assigned group. Vulnerability data is sensitive.

## Sample data

Fictitious data. Create any referenced users, groups or CIs before loading it.

`sample-data/findings.csv`

| u_cve | u_severity | cmdb_ci |
|---|---|---|
| CVE-0000-0001 | critical | demo-db-01 |
| CVE-0000-0002 | medium | demo-app-01 |

## Testing and results

The expected results describe the intended behaviour. Fill in the actual result and status after running each test in the PDI.

| ID | Type | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC01 | Positive | Insert critical finding | Due in 7 days, group from CI | _To be filled after testing_ | Not run |
| TC02 | Positive | Run job on overdue item | One event, flag true | _To be filled after testing_ | Not run |
| TC03 | Negative | Close without remediation | Blocked | _To be filled after testing_ | Not run |
| TC04 | Negative | Run job again | No second event | _To be filled after testing_ | Not run |

### Results summary

| Total tests | Passed | Failed | Not run |
|---|---|---|---|
| 4 | 0 | 0 | 4 |

### Expected outcome

When all tests pass, the solution should meet these goals:

- Due date: critical 7, high 30, medium 60, low 90 days
- Assign to the CI support group
- Closing needs remediation notes
- Escalate overdue items once

**My observed outcome:** _Write two or three lines about what you saw in your instance._

## Screenshots

Screens to capture in the PDI. In the GitHub editor, drag each image under its caption.

**1. Update set `STU_14`**

_Screenshot to be added (`01-update-set.png`)_

**2. `u_vuln_finding` form**

_Screenshot to be added (`02-configuration.png`)_

**3. Due date and group Business Rule**

_Screenshot to be added (`03-script.png`)_

**4. ACLs for `u_vuln_analyst`**

_Screenshot to be added (`04-security.png`)_

**5. TC01: Insert critical finding**

_Screenshot to be added (`05-positive-test.png`)_

**6. TC03: Close without remediation**

_Screenshot to be added (`06-negative-test.png`)_

## Issues and troubleshooting

### Common issues and fixes

| Issue | Likely cause | Fix |
|---|---|---|
| A script does not run | Wrong table, condition or trigger, or the record is inactive | Compare the record with the Components table and check that Active is ticked |
| A field or table is not found | A custom name differs from the data model | Match names exactly, including the `u_` prefix |
| A Script Include is undefined | The name or scope does not match | Use the exact name in the file header and the same scope |
| A reference field is empty | The user, group or CI does not exist | Create the referenced record first |
| A user cannot see or edit a record | Missing role or an ACL blocks access | Impersonate the user and check roles and ACLs |
| Changes are missing from the update set | `STU_14` was not current | Make it current and move or redo the changes |

### Where to look

Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.

### Key challenges and solutions

| # | Challenge | Cause | Solution |
|---|---|---|---|
| 1 | Saving fails with Select a severity | Severity choice values are not lowercase | Use `critical`, `high`, `medium` and `low` |
| 2 | The assignment group stays empty | The CI has no support group | Set Support group on the test CIs |
| 3 | Overdue items could be escalated daily | The job runs every day | The `u_escalated` flag limits escalation to once |

## Project tasks

These tasks can also be created as GitHub Issues.

- [ ] Set up the PDI and update set
- [ ] Create u_vuln_finding extending Task
- [ ] Set Support group on test CIs
- [ ] Create the Business Rules and daily job
- [ ] Register event `vuln.finding.overdue`
- [ ] Use fictitious CVE ids such as CVE-0000-0001 in sample data
- [ ] Run all test cases and record results
- [ ] Add screenshots and finalise the README

## Deployment

1. System Update Sets > Local Update Sets: create `STU_14` and make it current **before** building.
2. Build. Scripts and tables are captured; test data, users and groups generally are not.
3. Mark Complete, then Export to XML.
4. Review the XML for secrets or personal data before committing it here.

## Demonstration

1. State the business problem.
2. Show the data model.
3. Run one positive test: Insert critical finding.
4. Run one negative test: Close without remediation.
5. Explain one script and one limitation.

## Limitations and future work

- Not a substitute for Vulnerability Response
- Severity alone ignores exploitability and exposure

### Future work

Start only after all MVP tests pass. Add one improvement that addresses a limitation below.

## Repository structure

```text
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
```

## Disclaimer

This is an academic learning project built from course starter material in a ServiceNow PDI. It is not a production or client deployment. ServiceNow is a trademark of ServiceNow, Inc.
