<p align="center"><img src="images/banner.png" alt="Hardware Request Service Catalog" width="900"></p>

# Hardware Request Service Catalog

![ServiceNow](https://img.shields.io/badge/Platform-ServiceNow-0b1f3a) ![Catalog](https://img.shields.io/badge/Category-Catalog-e87722) ![Foundation](https://img.shields.io/badge/Level-Foundation-1c3d66)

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

A Service Catalog item that gives employees one place to request laptops and accessories. Users select the hardware type, a quantity from 1 to 5 and a reason, and a developer laptop option appears only for laptops. Laptop requests need manager approval, and approved requests move on to a fulfilment task.

| Item | Details |
|---|---|
| Project | 06: Hardware Request Service Catalog |
| Category | Catalog |
| Level | Foundation |
| Platform | ServiceNow Personal Developer Instance (PDI) |
| Author | YOUR NAME |
| ServiceNow release | YOUR RELEASE |
| Repository | `servicenow-project-06-hardware-service-catalog` |

## Business problem

Employees need one place to request laptops and accessories.

### Objective

Catalog item with variables, dynamic UI Policy, manager approval for laptops and a fulfilment task.

## Features

1. Choose hardware type, quantity and reason
2. Quantity 1 to 5
3. Developer laptop option appears only for laptops
4. Laptop requests need manager approval

## Technologies

**ServiceNow areas:** Service Catalog, Flow Designer

**Skills and tools:** Catalog items, Variables, Catalog UI Policy, Flow Designer, ServiceNow Personal Developer Instance, JavaScript, Mermaid, Git and GitHub

**Capability notes:** A (Service Catalog, Flow Designer) + B (scripts).

_A = native platform, B = custom development, C = licensed product, D = external system._

## Architecture

### System architecture

<p align="center"><img src="images/system.png" alt="System architecture" width="849"></p>

### Workflow

<p align="center"><img src="images/workflow.png" alt="Workflow" width="217"></p>

### Data flow

<p align="center"><img src="images/data-flow.png" alt="Data flow" width="860"></p>

## Data model

| Table | Type | Fields |
|---|---|---|
| `sc_cat_item` | Native | name, category, flow_designer_flow |
| `sc_req_item` | Native | quantity, stage |
| `sc_task` | Native | request_item, assignment_group |

### Relationships

<p align="center"><img src="images/tables.png" alt="Table relationships" width="401"></p>

## Setup and installation

### Prerequisites

- A ServiceNow PDI from https://developer.servicenow.com with admin access
- The elevated `security_admin` role for any ACL changes
- A GitHub account

### Prepare the instance

1. Sign in to the PDI and note the release name. State values and plugin availability can differ by release.
2. Go to **System Update Sets > Local Update Sets** and create update set `STU_06`.
3. Make `STU_06` the current update set before building. The project uses global scope and `u_` names.

### Build steps

1. Service Catalog > Maintain Items: create `Hardware Request`
2. Variables: hardware_type (Select Box: laptop, monitor, keyboard), developer_spec (CheckBox), qty (Single Line Text), reason (Multi-line)
3. Catalog UI Policy: hardware_type is laptop shows developer_spec
4. Add client script, flow and Business Rule

## Implementation

### Components

| File | Where and when it runs |
|---|---|
| [validate_quantity.js](src/client-scripts/validate_quantity.js) | Catalog Client Script · Item: Hardware Request · Type: onChange · Variable: qty |
| [enforce_quantity.js](src/business-rules/enforce_quantity.js) | Business Rule · Table: sc_req_item · When: before · Insert · Condition: Item is Hardware Request |

### Flow Designer

Trigger Service Catalog; Get Catalog Variables; If hardware_type is laptop then Ask For Approval (manager); Create Catalog Task assigned to the Hardware group.

### Source code

<details>
<summary><b>src/business-rules/enforce_quantity.js</b></summary>

```javascript
/*
 * Business Rule | Table: sc_req_item | When: before | Insert | Condition: Item is Hardware Request
 */
(function executeRule(current, previous) {
    var qty = String(current.variables.qty);
    if (!/^[1-5]$/.test(qty)) {
        gs.addErrorMessage('Quantity must be between 1 and 5.');
        current.setAbortAction(true);
    }
})(current, previous);
```

</details>

<details>
<summary><b>src/client-scripts/validate_quantity.js</b></summary>

```javascript
/*
 * Catalog Client Script | Item: Hardware Request | Type: onChange | Variable: qty
 */
function onChange(control, oldValue, newValue, isLoading) {
    if (isLoading || newValue === '') {
        return;
    }
    g_form.hideFieldMsg('qty', true);
    if (!/^[1-5]$/.test(newValue)) {
        g_form.showFieldMsg('qty', 'Enter a whole number from 1 to 5.', 'error');
        g_form.setValue('qty', '');
    }
}
```

</details>

## Security

Use User Criteria on the catalog item (Available For) to control who may order.

## Sample data

Fictitious data. Create any referenced users, groups or CIs before loading it.

`sample-data/orders.csv`

| hardware_type | developer_spec | qty | reason |
|---|---|---|---|
| laptop | true | 1 | New developer joining |
| monitor | false | 2 | Dual screen setup |

## Testing and results

The expected results describe the intended behaviour. Fill in the actual result and status after running each test in the PDI.

| ID | Type | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC01 | Positive | Order one laptop | Approval then task | _To be filled after testing_ | Not run |
| TC02 | Positive | Order two monitors | Task without approval | _To be filled after testing_ | Not run |
| TC03 | Negative | Enter quantity 9 | Field error and value cleared | _To be filled after testing_ | Not run |
| TC04 | Negative | Submit without mandatory reason | Submit blocked | _To be filled after testing_ | Not run |

### Results summary

| Total tests | Passed | Failed | Not run |
|---|---|---|---|
| 4 | 0 | 0 | 4 |

### Expected outcome

When all tests pass, the solution should meet these goals:

- Choose hardware type, quantity and reason
- Quantity 1 to 5
- Developer laptop option appears only for laptops
- Laptop requests need manager approval

**My observed outcome:** _Write two or three lines about what you saw in your instance._

## Screenshots

Screens to capture in the PDI. In the GitHub editor, drag each image under its caption.

**1. Update set `STU_06`**

_Screenshot to be added (`01-update-set.png`)_

**2. Hardware Request catalog form**

_Screenshot to be added (`02-configuration.png`)_

**3. Quantity validation client script**

_Screenshot to be added (`03-script.png`)_

**4. User Criteria on the catalog item**

_Screenshot to be added (`04-security.png`)_

**5. TC01: Order one laptop**

_Screenshot to be added (`05-positive-test.png`)_

**6. TC03: Enter quantity 9**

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
| Changes are missing from the update set | `STU_06` was not current | Make it current and move or redo the changes |

### Where to look

Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.

### Key challenges and solutions

| # | Challenge | Cause | Solution |
|---|---|---|---|
| 1 | Invalid quantities could reach the server | The client script runs only in the browser | A before Business Rule on `sc_req_item` enforces the same 1 to 5 limit |
| 2 | The developer option stays hidden | The laptop choice value does not match the UI Policy condition | Use `laptop` as the choice value and check the Catalog UI Policy action |
| 3 | The quantity check does not run | The variable name differs from `qty` | Name the variable exactly `qty` |

## Project tasks

These tasks can also be created as GitHub Issues.

- [ ] Set up the PDI and update set
- [ ] Service Catalog > Maintain Items: create `Hardware Request`
- [ ] Variables: hardware_type (Select Box: laptop, monitor, keyboard), developer_spec (CheckBox), qty (Single Line Text), reason (Multi-line)
- [ ] Catalog UI Policy: hardware_type is laptop shows developer_spec
- [ ] Add client script, flow and Business Rule
- [ ] Run all test cases and record results
- [ ] Add screenshots and finalise the README

## Deployment

1. System Update Sets > Local Update Sets: create `STU_06` and make it current **before** building.
2. Build. Scripts and tables are captured; test data, users and groups generally are not.
3. Mark Complete, then Export to XML.
4. Review the XML for secrets or personal data before committing it here.

## Demonstration

1. State the business problem.
2. Show the data model.
3. Run one positive test: Order one laptop.
4. Run one negative test: Enter quantity 9.
5. Explain one script and one limitation.

## Limitations and future work

- No stock check; combine with project 10 as an extension
- Server rule reads variables at insert; verify this in your release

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
