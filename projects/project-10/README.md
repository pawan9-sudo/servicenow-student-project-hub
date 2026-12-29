<p align="center"><img src="images/banner.png" alt="Hardware and Software Asset Management" width="900"></p>

# Hardware and Software Asset Management

![ServiceNow](https://img.shields.io/badge/Platform-ServiceNow-0b1f3a) ![ITAM](https://img.shields.io/badge/Category-ITAM-e87722) ![Intermediate](https://img.shields.io/badge/Level-Intermediate-1c3d66)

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

An IT asset management solution that tracks who holds each device and whether software use stays within purchased entitlements. It records the assignment and state of hardware assets, requires an owner for assets in use, and lists warranties ending within 30 days. A compliance check flags software with more installations than purchased licences.

| Item | Details |
|---|---|
| Project | 10: Hardware and Software Asset Management |
| Category | ITAM |
| Level | Intermediate |
| Platform | ServiceNow Personal Developer Instance (PDI) |
| Author | YOUR NAME |
| ServiceNow release | YOUR RELEASE |
| Repository | `servicenow-project-10-it-asset-management` |

## Business problem

The organisation must know who holds each device and whether software installs exceed entitlements.

### Objective

Hardware assets on native tables with warranty alerts; simple software entitlement table with compliance check.

## Features

1. Track assignment and state of hardware
2. In-use assets must have an owner
3. List warranties ending within 30 days
4. Flag software where installed count exceeds purchased

## Technologies

**ServiceNow areas:** Asset Management, CMDB models

**Skills and tools:** alm_hardware, Business Rules, Scheduled jobs, Custom entitlement table, ServiceNow Personal Developer Instance, JavaScript, Mermaid, Git and GitHub

**Capability notes:** A (alm_asset, alm_hardware) + B (entitlement table). C: Hardware and Software Asset Management Pro are licensed.

_A = native platform, B = custom development, C = licensed product, D = external system._

## Architecture

### System architecture

<p align="center"><img src="images/system.png" alt="System architecture" width="849"></p>

### Workflow

<p align="center"><img src="images/workflow.png" alt="Workflow" width="189"></p>

### Data flow

<p align="center"><img src="images/data-flow.png" alt="Data flow" width="876"></p>

## Data model

| Table | Type | Fields |
|---|---|---|
| `alm_hardware` | Native | asset_tag, serial_number, model, assigned_to, install_status, warranty_expiration |
| `u_software_entitlement` | Custom | u_product (String), u_purchased (Integer), u_installed (Integer), u_compliant (True/False) |

### Relationships

<p align="center"><img src="images/tables.png" alt="Table relationships" width="607"></p>

## Setup and installation

### Prerequisites

- A ServiceNow PDI from https://developer.servicenow.com with admin access
- The elevated `security_admin` role for any ACL changes
- A GitHub account

### Prepare the instance

1. Sign in to the PDI and note the release name. State values and plugin availability can differ by release.
2. Go to **System Update Sets > Local Update Sets** and create update set `STU_10`.
3. Make `STU_10` the current update set before building. The project uses global scope and `u_` names.

### Build steps

1. Create a hardware model and model category
2. Create assets through Asset > Portfolios > Hardware Assets
3. Create u_software_entitlement
4. Add the Business Rules and scheduled job; register event `asset.warranty.expiring`

## Implementation

### Components

| File | Where and when it runs |
|---|---|
| [require_owner.js](src/business-rules/require_owner.js) | Business Rule · Table: alm_hardware · When: before · Insert, Update · Condition: State is In use (install_status = 1) |
| [check_compliance.js](src/business-rules/check_compliance.js) | Business Rule · Table: u_software_entitlement · When: before · Insert, Update |
| [warranty_job.js](src/scripts/warranty_job.js) | Scheduled Script Execution · Daily |

### Flow Designer

Optional flow: on offboarding task (project 4), look up assets assigned to the employee and create a recovery task.

### Source code

<details>
<summary><b>src/business-rules/check_compliance.js</b></summary>

```javascript
/*
 * Business Rule | Table: u_software_entitlement | When: before | Insert, Update
 */
(function executeRule(current, previous) {
    var bought = parseInt(current.getValue('u_purchased'), 10) || 0;
    var used = parseInt(current.getValue('u_installed'), 10) || 0;
    current.setValue('u_compliant', used <= bought);
})(current, previous);
```

</details>

<details>
<summary><b>src/business-rules/require_owner.js</b></summary>

```javascript
/*
 * Business Rule | Table: alm_hardware | When: before | Insert, Update | Condition: State is In use (install_status = 1)
 */
(function executeRule(current, previous) {
    if (current.assigned_to.nil()) {
        gs.addErrorMessage('An asset that is In use must have an owner.');
        current.setAbortAction(true);
    }
})(current, previous);
```

</details>

<details>
<summary><b>src/scripts/warranty_job.js</b></summary>

```javascript
/*
 * Scheduled Script Execution | Daily
 */
(function() {
    var asset = new GlideRecord('alm_hardware');
    asset.addQuery('warranty_expiration', '>=', gs.daysAgoStart(0));
    asset.addQuery('warranty_expiration', '<=', gs.daysAgoEnd(-30));
    asset.addNotNullQuery('assigned_to');
    asset.query();
    while (asset.next()) {
        gs.eventQueue('asset.warranty.expiring', asset, asset.getValue('assigned_to'), asset.getValue('warranty_expiration'));
    }
})();
```

</details>

## Security

Use native `asset` role for assets. u_software_entitlement: read and write for `asset`.

## Sample data

Fictitious data. Create any referenced users, groups or CIs before loading it.

`sample-data/entitlements.csv`

| u_product | u_purchased | u_installed |
|---|---|---|
| Design Suite | 10 | 8 |
| IDE Professional | 5 | 7 |

## Testing and results

The expected results describe the intended behaviour. Fill in the actual result and status after running each test in the PDI.

| ID | Type | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC01 | Positive | Assign asset and set In use | Saved | _To be filled after testing_ | Not run |
| TC02 | Positive | Installed 7, purchased 5 | u_compliant false | _To be filled after testing_ | Not run |
| TC03 | Negative | Set In use without owner | Blocked | _To be filled after testing_ | Not run |
| TC04 | Negative | Warranty 90 days away | No event | _To be filled after testing_ | Not run |

### Results summary

| Total tests | Passed | Failed | Not run |
|---|---|---|---|
| 4 | 0 | 0 | 4 |

### Expected outcome

When all tests pass, the solution should meet these goals:

- Track assignment and state of hardware
- In-use assets must have an owner
- List warranties ending within 30 days
- Flag software where installed count exceeds purchased

**My observed outcome:** _Write two or three lines about what you saw in your instance._

## Screenshots

Screens to capture in the PDI. In the GitHub editor, drag each image under its caption.

**1. Update set `STU_10`**

_Screenshot to be added (`01-update-set.png`)_

**2. Hardware asset record**

_Screenshot to be added (`02-configuration.png`)_

**3. Warranty scheduled job**

_Screenshot to be added (`03-script.png`)_

**4. ACLs on `u_software_entitlement`**

_Screenshot to be added (`04-security.png`)_

**5. TC01: Assign asset and set In use**

_Screenshot to be added (`05-positive-test.png`)_

**6. TC03: Set In use without owner**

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
| Changes are missing from the update set | `STU_10` was not current | Make it current and move or redo the changes |

### Where to look

Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.

### Key challenges and solutions

| # | Challenge | Cause | Solution |
|---|---|---|---|
| 1 | A hardware asset cannot be created | No hardware model or model category exists | Create the model category and model first |
| 2 | The owner check does not run | The condition does not match the In use state | Set the condition to `install_status = 1` |
| 3 | No warranty event appears | The event is not registered or the asset has no assignee | Register `asset.warranty.expiring` and assign the test asset |

## Project tasks

These tasks can also be created as GitHub Issues.

- [ ] Set up the PDI and update set
- [ ] Create a hardware model and model category
- [ ] Create assets through Asset > Portfolios > Hardware Assets
- [ ] Create u_software_entitlement
- [ ] Add the Business Rules and scheduled job; register event `asset.warranty.expiring`
- [ ] Run all test cases and record results
- [ ] Add screenshots and finalise the README

## Deployment

1. System Update Sets > Local Update Sets: create `STU_10` and make it current **before** building.
2. Build. Scripts and tables are captured; test data, users and groups generally are not.
3. Mark Complete, then Export to XML.
4. Review the XML for secrets or personal data before committing it here.

## Demonstration

1. State the business problem.
2. Show the data model.
3. Run one positive test: Assign asset and set In use.
4. Run one negative test: Set In use without owner.
5. Explain one script and one limitation.

## Limitations and future work

- Warranty job repeats daily until expiry; add a log table as an extension
- Install counts are entered manually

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
