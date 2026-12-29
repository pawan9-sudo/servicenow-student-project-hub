<p align="center"><img src="images/banner.png" alt="Role-Based Access Control and ACL Security" width="900"></p>

# Role-Based Access Control and ACL Security

![ServiceNow](https://img.shields.io/badge/Platform-ServiceNow-0b1f3a) ![Security](https://img.shields.io/badge/Category-Security-e87722) ![Advanced](https://img.shields.io/badge/Level-Advanced-1c3d66)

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

A role-based security model that keeps confidential case records visible only to the right people. Table and field ACLs let users see only the cases they opened or are assigned, restrict confidential notes to managers, and allow only admins to delete records. Roles are granted through groups, and access is checked against a documented test matrix.

| Item | Details |
|---|---|
| Project | 13: Role-Based Access Control and ACL Security |
| Category | Security |
| Level | Advanced |
| Platform | ServiceNow Personal Developer Instance (PDI) |
| Author | YOUR NAME |
| ServiceNow release | YOUR RELEASE |
| Repository | `servicenow-project-13-acl-security-framework` |

## Business problem

Confidential case records must be visible only to the right people.

### Objective

A custom confidential case table with table and field ACLs and a documented test matrix.

## Features

1. Roles u_case_user and u_case_manager
2. Users see cases they opened or are assigned
3. Only managers see u_notes_confidential
4. Only admin deletes
5. Grant roles to groups, not individuals

## Technologies

**ServiceNow areas:** Access Control, Custom tables

**Skills and tools:** Roles, Table ACLs, Field ACLs, Impersonation testing, ServiceNow Personal Developer Instance, JavaScript, Mermaid, Git and GitHub

**Capability notes:** A (roles, groups, ACLs) + B (table and rules).

_A = native platform, B = custom development, C = licensed product, D = external system._

## Architecture

### System architecture

<p align="center"><img src="images/system.png" alt="System architecture" width="849"></p>

### Workflow

<p align="center"><img src="images/workflow.png" alt="Workflow" width="237"></p>

### Data flow

<p align="center"><img src="images/data-flow.png" alt="Data flow" width="866"></p>

## Data model

| Table | Type | Fields |
|---|---|---|
| `u_conf_case` | Custom | u_subject (String), u_opened_for (Reference sys_user), u_assignee (Reference sys_user), u_notes_confidential (String) |
| `sys_user_has_role` | Native | user, role |

### Relationships

<p align="center"><img src="images/tables.png" alt="Table relationships" width="657"></p>

## Setup and installation

### Prerequisites

- A ServiceNow PDI from https://developer.servicenow.com with admin access
- The elevated `security_admin` role for any ACL changes
- A GitHub account

### Prepare the instance

1. Sign in to the PDI and note the release name. State values and plugin availability can differ by release.
2. Go to **System Update Sets > Local Update Sets** and create update set `STU_13`.
3. Make `STU_13` the current update set before building. The project uses global scope and `u_` names.

### Build steps

1. Create the table with Create access controls unchecked
2. Create roles and groups; add test users
3. Elevate to security_admin, then create the ACLs below
4. Test each cell of the matrix with Impersonate

## Implementation

### Components

| File | Where and when it runs |
|---|---|
| [read_case.js](src/acl/read_case.js) | ACL script · Table: u_conf_case · Operations: read, write · Requires role: u_case_user |
| [before_query.js](src/business-rules/before_query.js) | Business Rule · Table: u_conf_case · When: before · Query · Keeps lists clean; does not replace ACLs |

### Flow Designer

Not needed.

### Source code

<details>
<summary><b>src/acl/read_case.js</b></summary>

```javascript
/*
 * ACL script | Table: u_conf_case | Operations: read, write | Requires role: u_case_user
 */
answer = gs.hasRole('u_case_manager') ||
    current.getValue('u_opened_for') === gs.getUserID() ||
    current.getValue('u_assignee') === gs.getUserID();
```

</details>

<details>
<summary><b>src/business-rules/before_query.js</b></summary>

```javascript
/*
 * Business Rule | Table: u_conf_case | When: before | Query | Keeps lists clean; does not replace ACLs
 */
(function executeRule(current, previous) {
    if (gs.getSession().isInteractive() && !gs.hasRole('u_case_manager')) {
        var me = gs.getUserID();
        var q = current.addQuery('u_opened_for', me);
        q.addOrCondition('u_assignee', me);
    }
})(current, previous);
```

</details>

## Security

Create: (1) u_conf_case read, role u_case_user, script `read_case.js`; (2) u_conf_case create, role u_case_user; (3) u_conf_case write, role u_case_user, same script; (4) u_conf_case delete, role admin; (5) u_conf_case.u_notes_confidential read and write, role u_case_manager. u_case_manager contains u_case_user. Also check the table has no broader `*` rule granting access.

## Sample data

Fictitious data. Create any referenced users, groups or CIs before loading it.

`sample-data/access_matrix.csv`

| user | role | own_case | others_case | confidential_field |
|---|---|---|---|---|
| alice | u_case_user | read/write | none | hidden |
| bob | u_case_manager | read/write | read/write | visible |
| carol | none | none | none | hidden |

## Testing and results

The expected results describe the intended behaviour. Fill in the actual result and status after running each test in the PDI.

| ID | Type | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC01 | Positive | Case user opens own case | Visible, notes hidden | _To be filled after testing_ | Not run |
| TC02 | Positive | Manager opens any case | Visible with notes | _To be filled after testing_ | Not run |
| TC03 | Negative | Case user opens another case by URL | Denied | _To be filled after testing_ | Not run |
| TC04 | Negative | User without role queries Table API | No data | _To be filled after testing_ | Not run |
| TC05 | Negative | Case user tries delete | Not offered / denied | _To be filled after testing_ | Not run |

### Results summary

| Total tests | Passed | Failed | Not run |
|---|---|---|---|
| 5 | 0 | 0 | 5 |

### Expected outcome

When all tests pass, the solution should meet these goals:

- Roles u_case_user and u_case_manager
- Users see cases they opened or are assigned
- Only managers see u_notes_confidential
- Only admin deletes
- Grant roles to groups, not individuals

**My observed outcome:** _Write two or three lines about what you saw in your instance._

## Screenshots

Screens to capture in the PDI. In the GitHub editor, drag each image under its caption.

**1. Update set `STU_13`**

_Screenshot to be added (`01-update-set.png`)_

**2. `u_conf_case` table definition**

_Screenshot to be added (`02-configuration.png`)_

**3. ACL script for reading cases**

_Screenshot to be added (`03-script.png`)_

**4. List of ACLs on `u_conf_case`**

_Screenshot to be added (`04-security.png`)_

**5. TC01: Case user opens own case**

_Screenshot to be added (`05-positive-test.png`)_

**6. TC03: Case user opens another case by URL**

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
| Changes are missing from the update set | `STU_13` was not current | Make it current and move or redo the changes |

### Where to look

Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.

### Key challenges and solutions

| # | Challenge | Cause | Solution |
|---|---|---|---|
| 1 | ACLs cannot be created | The `security_admin` role is not elevated | Elevate the role from the user menu |
| 2 | Everything is visible while testing | Testing as admin bypasses restrictions | Impersonate the test users |
| 3 | Users see other people's cases | A broader ACL still grants access | Remove or narrow the broader ACL on the table |

## Project tasks

These tasks can also be created as GitHub Issues.

- [ ] Set up the PDI and update set
- [ ] Create the table with Create access controls unchecked
- [ ] Create roles and groups; add test users
- [ ] Elevate to security_admin, then create the ACLs below
- [ ] Test each cell of the matrix with Impersonate
- [ ] Run all test cases and record results
- [ ] Add screenshots and finalise the README

## Deployment

1. System Update Sets > Local Update Sets: create `STU_13` and make it current **before** building.
2. Build. Scripts and tables are captured; test data, users and groups generally are not.
3. Mark Complete, then Export to XML.
4. Review the XML for secrets or personal data before committing it here.

## Demonstration

1. State the business problem.
2. Show the data model.
3. Run one positive test: Case user opens own case.
4. Run one negative test: Case user opens another case by URL.
5. Explain one script and one limitation.

## Limitations and future work

- Admin override applies to ACLs by default
- Before-query rule shown only limits interactive sessions; ACLs protect APIs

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
