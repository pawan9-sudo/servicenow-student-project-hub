<p align="center"><img src="images/banner.png" alt="Data Import and Transformation Engine" width="900"></p>

# Data Import and Transformation Engine

![ServiceNow](https://img.shields.io/badge/Platform-ServiceNow-0b1f3a) ![Platform](https://img.shields.io/badge/Category-Platform-e87722) ![Intermediate](https://img.shields.io/badge/Level-Intermediate-1c3d66)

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

A data import solution that loads computer records from a CSV file into ServiceNow using an Import Set and a Transform Map. It matches records on serial number to avoid duplicates, skips rows missing a serial number or name, and cleans up text values. The import reports how many rows were inserted, updated or ignored.

| Item | Details |
|---|---|
| Project | 12: Data Import and Transformation Engine |
| Category | Platform |
| Level | Intermediate |
| Platform | ServiceNow Personal Developer Instance (PDI) |
| Author | YOUR NAME |
| ServiceNow release | YOUR RELEASE |
| Repository | `servicenow-project-12-data-import-engine` |

## Business problem

User and asset data arrives as spreadsheets with errors.

### Objective

Import a CSV of computers through Import Set and Transform Map with coalesce and row validation.

## Features

1. Load CSV to a staging table
2. Coalesce on serial number
3. Skip rows without serial number or name
4. Normalise text
5. Report inserted, updated, ignored

## Technologies

**ServiceNow areas:** Import Sets, CMDB computers

**Skills and tools:** Import Sets, Transform Maps, Coalesce, Transform scripts, ServiceNow Personal Developer Instance, JavaScript, Mermaid, Git and GitHub

**Capability notes:** A (Import Sets, Transform Maps) + B (transform scripts). D: scheduled file or JDBC sources need external systems.

_A = native platform, B = custom development, C = licensed product, D = external system._

## Architecture

### System architecture

<p align="center"><img src="images/system.png" alt="System architecture" width="849"></p>

### Workflow

<p align="center"><img src="images/workflow.png" alt="Workflow" width="224"></p>

### Data flow

<p align="center"><img src="images/data-flow.png" alt="Data flow" width="894"></p>

## Data model

| Table | Type | Fields |
|---|---|---|
| `u_imp_computer` | Import set staging (created by the load) | u_name, u_serial_number, u_owner_email |
| `cmdb_ci_computer` | Native | name, serial_number, assigned_to |

### Relationships

<p align="center"><img src="images/tables.png" alt="Table relationships" width="431"></p>

## Setup and installation

### Prerequisites

- A ServiceNow PDI from https://developer.servicenow.com with admin access
- The elevated `security_admin` role for any ACL changes
- A GitHub account

### Prepare the instance

1. Sign in to the PDI and note the release name. State values and plugin availability can differ by release.
2. Go to **System Update Sets > Local Update Sets** and create update set `STU_12`.
3. Make `STU_12` the current update set before building. The project uses global scope and `u_` names.

### Build steps

1. System Import Sets > Load Data: upload sample CSV, table u_imp_computer
2. Create Transform Map to cmdb_ci_computer
3. Field maps: u_name to name, u_serial_number to serial_number with Coalesce = true
4. Add the two transform scripts and run Transform
5. For production-style CMDB loads, prefer IRE (project 9); this direct map is for learning

## Implementation

### Components

| File | Where and when it runs |
|---|---|
| [transform_onBefore.js](src/scripts/transform_onBefore.js) | Transform Script · When: onBefore |
| [transform_onAfter.js](src/scripts/transform_onAfter.js) | Transform Script · When: onAfter · Links the owner by email |

### Flow Designer

Optional: Scheduled Data Import for a recurring file source.

### Source code

<details>
<summary><b>src/scripts/transform_onAfter.js</b></summary>

```javascript
/*
 * Transform Script | When: onAfter | Links the owner by email
 */
(function runTransformScript(source, map, log, target /*undefined onStart*/) {
    var email = String(source.u_owner_email || '').trim().toLowerCase();
    if (!email) {
        return;
    }
    var user = new GlideRecord('sys_user');
    if (user.get('email', email)) {
        target.assigned_to = user.getUniqueValue();
        target.update();
    } else {
        log.warn('Row ' + source.sys_import_row + ': no user for the given email.');
    }
})(source, map, log, target);
```

</details>

<details>
<summary><b>src/scripts/transform_onBefore.js</b></summary>

```javascript
/*
 * Transform Script | When: onBefore
 */
(function runTransformScript(source, map, log, target /*undefined onStart*/) {
    var serial = String(source.u_serial_number || '').trim();
    var name = String(source.u_name || '').trim();
    if (!serial || !name) {
        ignore = true;
        log.warn('Row ' + source.sys_import_row + ' ignored: name and serial number are required.');
        return;
    }
    target.serial_number = serial.toUpperCase();
    target.name = name;
})(source, map, log, target);
```

</details>

## Security

Only `admin` or `import_admin` may load and transform. Staging data may contain personal data; delete it after use.

## Sample data

Fictitious data. Create any referenced users, groups or CIs before loading it.

`sample-data/computers.csv`

| name | serial_number | owner_email |
|---|---|---|
| LAP-001 | sn-1001 | student.one@example.com |
| LAP-002 | sn-1002 | (empty) |
| (empty) | sn-1003 | student.two@example.com |

## Testing and results

The expected results describe the intended behaviour. Fill in the actual result and status after running each test in the PDI.

| ID | Type | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC01 | Positive | Load and transform sample | 2 inserted, 1 ignored | _To be filled after testing_ | Not run |
| TC02 | Positive | Run again with a changed name | Updated, not duplicated | _To be filled after testing_ | Not run |
| TC03 | Negative | Row without serial | Ignored and logged | _To be filled after testing_ | Not run |
| TC04 | Negative | Unknown email | Record saved, warning logged | _To be filled after testing_ | Not run |

### Results summary

| Total tests | Passed | Failed | Not run |
|---|---|---|---|
| 4 | 0 | 0 | 4 |

### Expected outcome

When all tests pass, the solution should meet these goals:

- Load CSV to a staging table
- Coalesce on serial number
- Skip rows without serial number or name
- Normalise text
- Report inserted, updated, ignored

**My observed outcome:** _Write two or three lines about what you saw in your instance._

## Screenshots

Screens to capture in the PDI. In the GitHub editor, drag each image under its caption.

**1. Update set `STU_12`**

_Screenshot to be added (`01-update-set.png`)_

**2. Transform Map with field maps**

_Screenshot to be added (`02-configuration.png`)_

**3. onBefore transform script**

_Screenshot to be added (`03-script.png`)_

**4. Import access for `import_admin`**

_Screenshot to be added (`04-security.png`)_

**5. TC01: Load and transform sample**

_Screenshot to be added (`05-positive-test.png`)_

**6. TC03: Row without serial**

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
| Changes are missing from the update set | `STU_12` was not current | Make it current and move or redo the changes |

### Where to look

Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.

### Key challenges and solutions

| # | Challenge | Cause | Solution |
|---|---|---|---|
| 1 | Re-importing creates duplicates | Coalesce is off on the serial number map | Set Coalesce to true on the `serial_number` field map |
| 2 | Every row is ignored | Staging column names differ from the script | Match the columns to `u_name` and `u_serial_number` |
| 3 | The owner is empty | No user has that email address | Create the test user or correct the email |

## Project tasks

These tasks can also be created as GitHub Issues.

- [ ] Set up the PDI and update set
- [ ] System Import Sets > Load Data: upload sample CSV, table u_imp_computer
- [ ] Create Transform Map to cmdb_ci_computer
- [ ] Field maps: u_name to name, u_serial_number to serial_number with Coalesce = true
- [ ] Add the two transform scripts and run Transform
- [ ] For production-style CMDB loads, prefer IRE (project 9); this direct map is for learning
- [ ] Run all test cases and record results
- [ ] Add screenshots and finalise the README

## Deployment

1. System Update Sets > Local Update Sets: create `STU_12` and make it current **before** building.
2. Build. Scripts and tables are captured; test data, users and groups generally are not.
3. Mark Complete, then Export to XML.
4. Review the XML for secrets or personal data before committing it here.

## Demonstration

1. State the business problem.
2. Show the data model.
3. Run one positive test: Load and transform sample.
4. Run one negative test: Row without serial.
5. Explain one script and one limitation.

## Limitations and future work

- Email matching takes the first user found
- Direct CMDB transforms skip IRE identification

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
