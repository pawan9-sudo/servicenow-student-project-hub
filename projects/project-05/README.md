<p align="center"><img src="images/banner.png" alt="Access Request Approval Automation" width="900"></p>

# Access Request Approval Automation

![ServiceNow](https://img.shields.io/badge/Platform-ServiceNow-0b1f3a) ![Catalog](https://img.shields.io/badge/Category-Catalog-e87722) ![Intermediate](https://img.shields.io/badge/Level-Intermediate-1c3d66)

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

A Service Catalog workflow that makes access to business applications approved and auditable. Employees choose an application and access level and give a justification. The manager approves first, followed by the application owner, before a fulfilment task is created. Requesters cannot approve their own requests, and a rejection stops fulfilment.

| Item | Details |
|---|---|
| Project | 05: Access Request Approval Automation |
| Category | Catalog |
| Level | Intermediate |
| Platform | ServiceNow Personal Developer Instance (PDI) |
| Author | YOUR NAME |
| ServiceNow release | YOUR RELEASE |
| Repository | `servicenow-project-05-access-request-approval` |

## Business problem

Access to business applications must be approved and auditable.

### Objective

Service Catalog item with manager approval then application-owner approval, ending in a fulfilment task.

## Features

1. Requester selects application, access level and justification
2. Manager approves first, then application owner
3. Requester cannot approve their own request
4. Rejection stops fulfilment

## Technologies

**ServiceNow areas:** Service Catalog, Flow Designer, Approvals

**Skills and tools:** Service Catalog, Flow Designer, Approvals, Catalog Client Scripts, ServiceNow Personal Developer Instance, JavaScript, Mermaid, Git and GitHub

**Capability notes:** A (Catalog, Flow Designer approvals) + B (validation). D: real provisioning needs Integration Hub or an external API.

_A = native platform, B = custom development, C = licensed product, D = external system._

## Architecture

### System architecture

<p align="center"><img src="images/system.png" alt="System architecture" width="849"></p>

### Workflow

<p align="center"><img src="images/workflow.png" alt="Workflow" width="228"></p>

### Data flow

<p align="center"><img src="images/data-flow.png" alt="Data flow" width="862"></p>

### Integration flow

<p align="center"><img src="images/integration.png" alt="Integration flow" width="670"></p>

## Data model

| Table | Type | Fields |
|---|---|---|
| `sc_req_item` | Native | requested_for, approval, stage |
| `sysapproval_approver` | Native | approver, state, sysapproval |
| `u_business_application` | Custom | u_name (String, display), u_owner (Reference sys_user), u_active (True/False) |

### Relationships

<p align="center"><img src="images/tables.png" alt="Table relationships" width="464"></p>

## Setup and installation

### Prerequisites

- A ServiceNow PDI from https://developer.servicenow.com with admin access
- The elevated `security_admin` role for any ACL changes
- A GitHub account

### Prepare the instance

1. Sign in to the PDI and note the release name. State values and plugin availability can differ by release.
2. Go to **System Update Sets > Local Update Sets** and create update set `STU_05`.
3. Make `STU_05` the current update set before building. The project uses global scope and `u_` names.

### Build steps

1. Create table `u_business_application`
2. Create catalog item `Application Access` with variables application (Reference), access_level (Select: read, write, admin), justification (Multi-line)
3. Add the catalog client script
4. Build the flow and set it as the item's process
5. Add the self-approval Business Rule

## Implementation

### Components

| File | Where and when it runs |
|---|---|
| [justification_required.js](src/client-scripts/justification_required.js) | Catalog Client Script · Catalog Item: Application Access · Type: onSubmit · UI Type: All |
| [block_self_approval.js](src/business-rules/block_self_approval.js) | Business Rule · Table: sysapproval_approver · When: before · Update · Condition: State changes to Approved · Note: also applies to other request types |

### Flow Designer

Trigger: Service Catalog. 1) Get Catalog Variables. 2) Ask For Approval: requested_for.manager. 3) If rejected, Update Record stage and End. 4) Ask For Approval: application.u_owner. 5) If approved, Create Catalog Task for the fulfilment group and wait. Test with a requester who has a manager set.

### Integration

Advanced stage only: after approval, call a provisioning API with RESTMessageV2 (see project 11).

### Source code

<details>
<summary><b>src/business-rules/block_self_approval.js</b></summary>

```javascript
/*
 * Business Rule | Table: sysapproval_approver | When: before | Update | Condition: State changes to Approved | Note: also applies to other request types
 */
(function executeRule(current, previous) {
    var item = new GlideRecord('sc_req_item');
    if (!item.get(current.getValue('sysapproval'))) {
        return;
    }
    var requestedFor = item.request.requested_for.toString();
    if (current.getValue('approver') === requestedFor) {
        gs.addErrorMessage('You cannot approve access for yourself.');
        current.setAbortAction(true);
    }
})(current, previous);
```

</details>

<details>
<summary><b>src/client-scripts/justification_required.js</b></summary>

```javascript
/*
 * Catalog Client Script | Catalog Item: Application Access | Type: onSubmit | UI Type: All
 */
function onSubmit() {
    var level = g_form.getValue('access_level');
    var reason = g_form.getValue('justification').trim();
    if (level === 'admin' && reason.length < 30) {
        g_form.addErrorMessage('Admin access needs a justification of at least 30 characters.');
        return false;
    }
    return true;
}
```

</details>

## Security

u_business_application: read for all authenticated users (`snc_internal`), write for `admin`.

## Sample data

Fictitious data. Create any referenced users, groups or CIs before loading it.

`sample-data/applications.csv`

| u_name | u_owner | u_active |
|---|---|---|
| Payroll Portal | owner.finance | true |
| Source Control | owner.engineering | true |

## Testing and results

The expected results describe the intended behaviour. Fill in the actual result and status after running each test in the PDI.

| ID | Type | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC01 | Positive | Request read access, both approve | Catalog task created | _To be filled after testing_ | Not run |
| TC02 | Positive | Admin access with full justification | Submits | _To be filled after testing_ | Not run |
| TC03 | Negative | Manager rejects | No task; request rejected | _To be filled after testing_ | Not run |
| TC04 | Negative | Admin access with short justification | Submit blocked | _To be filled after testing_ | Not run |
| TC05 | Negative | Requester tries to approve own request | Update aborted | _To be filled after testing_ | Not run |

### Results summary

| Total tests | Passed | Failed | Not run |
|---|---|---|---|
| 5 | 0 | 0 | 5 |

### Expected outcome

When all tests pass, the solution should meet these goals:

- Requester selects application, access level and justification
- Manager approves first, then application owner
- Requester cannot approve their own request
- Rejection stops fulfilment

**My observed outcome:** _Write two or three lines about what you saw in your instance._

## Screenshots

Screens to capture in the PDI. In the GitHub editor, drag each image under its caption.

**1. Update set `STU_05`**

_Screenshot to be added (`01-update-set.png`)_

**2. Application Access catalog item and variables**

_Screenshot to be added (`02-configuration.png`)_

**3. Approval flow in Flow Designer**

_Screenshot to be added (`03-script.png`)_

**4. Self-approval Business Rule**

_Screenshot to be added (`04-security.png`)_

**5. TC01: Request read access, both approve**

_Screenshot to be added (`05-positive-test.png`)_

**6. TC03: Manager rejects**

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
| Changes are missing from the update set | `STU_05` was not current | Make it current and move or redo the changes |

### Where to look

Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.

### Key challenges and solutions

| # | Challenge | Cause | Solution |
|---|---|---|---|
| 1 | The approval flow does not start | The flow is inactive or not selected on the catalog item | Activate the flow and select it in the catalog item's process settings |
| 2 | The manager approval has no approver | The requester has no manager on their user record | Set a manager for the test requester |
| 3 | The justification check never triggers | Variable names or choice values differ from the script | Name the variables `access_level` and `justification` and use the value `admin` |

## Project tasks

These tasks can also be created as GitHub Issues.

- [ ] Set up the PDI and update set
- [ ] Create table `u_business_application`
- [ ] Create catalog item `Application Access` with variables application (Reference), access_level (Select: read, write, admin), justification (Multi-line)
- [ ] Add the catalog client script
- [ ] Build the flow and set it as the item's process
- [ ] Add the self-approval Business Rule
- [ ] Run all test cases and record results
- [ ] Add screenshots and finalise the README

## Deployment

1. System Update Sets > Local Update Sets: create `STU_05` and make it current **before** building.
2. Build. Scripts and tables are captured; test data, users and groups generally are not.
3. Mark Complete, then Export to XML.
4. Review the XML for secrets or personal data before committing it here.

## Demonstration

1. State the business problem.
2. Show the data model.
3. Run one positive test: Request read access, both approve.
4. Run one negative test: Manager rejects.
5. Explain one script and one limitation.

## Limitations and future work

- No automatic revocation or expiry
- A requester without a manager needs a fallback approver branch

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
