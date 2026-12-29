<p align="center"><img src="images/banner.png" alt="CMDB and CI Relationship Management" width="900"></p>

# CMDB and CI Relationship Management

![ServiceNow](https://img.shields.io/badge/Platform-ServiceNow-0b1f3a) ![CMDB](https://img.shields.io/badge/Category-CMDB-e87722) ![Intermediate](https://img.shields.io/badge/Level-Intermediate-1c3d66)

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

A CMDB solution that shows which applications and services are affected when a server fails. It models server and application configuration items (CIs) and their relationships, and finds dependants up to three levels. It also helps avoid duplicate CIs and reports CIs that have no owner.

| Item | Details |
|---|---|
| Project | 09: CMDB and CI Relationship Management |
| Category | CMDB |
| Level | Intermediate |
| Platform | ServiceNow Personal Developer Instance (PDI) |
| Author | YOUR NAME |
| ServiceNow release | YOUR RELEASE |
| Repository | `servicenow-project-09-cmdb-management` |

## Business problem

Teams need to know which business services fail when a server fails.

### Objective

Create server and application CIs, relate them, and list upstream dependants of a CI.

## Features

1. Model at least 5 CIs and 4 relationships
2. Find dependants up to 3 levels
3. Avoid duplicate CIs
4. Report CIs with no owner

## Technologies

**ServiceNow areas:** CMDB, Dependency views

**Skills and tools:** CMDB, CI relationships, Script Includes, IRE concepts, ServiceNow Personal Developer Instance, JavaScript, Mermaid, Git and GitHub

**Capability notes:** A (CMDB, Dependency Views, IRE) + B (impact walk). C: Discovery and Service Mapping are licensed ITOM products.

_A = native platform, B = custom development, C = licensed product, D = external system._

## Architecture

### System architecture

<p align="center"><img src="images/system.png" alt="System architecture" width="849"></p>

### Workflow

<p align="center"><img src="images/workflow.png" alt="Workflow" width="239"></p>

### Data flow

<p align="center"><img src="images/data-flow.png" alt="Data flow" width="888"></p>

## Data model

| Table | Type | Fields |
|---|---|---|
| `cmdb_ci_server` | Native | name, ip_address, serial_number, owned_by, operational_status |
| `cmdb_ci_appl` | Native | name, version |
| `cmdb_rel_ci` | Native | parent, child, type |
| `cmdb_rel_type` | Native | parent_descriptor, child_descriptor |

### Relationships

<p align="center"><img src="images/tables.png" alt="Table relationships" width="435"></p>

## Setup and installation

### Prerequisites

- A ServiceNow PDI from https://developer.servicenow.com with admin access
- The elevated `security_admin` role for any ACL changes
- A GitHub account

### Prepare the instance

1. Sign in to the PDI and note the release name. State values and plugin availability can differ by release.
2. Go to **System Update Sets > Local Update Sets** and create update set `STU_09`.
3. Make `STU_09` the current update set before building. The project uses global scope and `u_` names.

### Build steps

1. Create CIs from sample data
2. Add relationships with type `Depends on::Used by` (parent depends on child)
3. Create the Script Include; run the test script in Scripts - Background on a PDI only
4. Advanced: load CIs through the Identification and Reconciliation Engine

## Implementation

### Components

| File | Where and when it runs |
|---|---|
| [CIImpact.js](src/script-includes/CIImpact.js) | Script Include · Name: CIImpact |
| [test_impact.js](src/scripts/test_impact.js) | Scripts - Background (PDI only). Replace the CI name with yours. |
| [ire_load.js](src/scripts/ire_load.js) | Advanced, Scripts - Background. Verify the discovery source value exists on your instance. |

### Flow Designer

Not needed for the MVP.

### Integration

Advanced stage: import CI data using project 12, then pass it to IRE rather than inserting directly.

### Source code

<details>
<summary><b>src/script-includes/CIImpact.js</b></summary>

```javascript
/*
 * Script Include | Name: CIImpact
 */
var CIImpact = Class.create();
CIImpact.prototype = {
    initialize: function() {},

    dependants: function(ciId, maxDepth) {
        var seen = {};
        seen[ciId] = true;
        var level = [ciId];
        var result = [];
        for (var depth = 1; depth <= (maxDepth || 3) && level.length; depth++) {
            var next = [];
            var rel = new GlideRecord('cmdb_rel_ci');
            rel.addQuery('child', 'IN', level.join(','));
            rel.query();
            while (rel.next()) {
                var parentId = rel.getValue('parent');
                if (!seen[parentId]) {
                    seen[parentId] = true;
                    next.push(parentId);
                    result.push({ name: rel.parent.getDisplayValue(), depth: depth });
                }
            }
            level = next;
        }
        return result;
    },

    type: 'CIImpact'
};
```

</details>

<details>
<summary><b>src/scripts/ire_load.js</b></summary>

```javascript
/*
 * Advanced, Scripts - Background. Verify the discovery source value exists on your instance.
 */
var payload = {
    items: [{
        className: 'cmdb_ci_linux_server',
        values: { name: 'demo-app-01', serial_number: 'DEMO-SN-001' }
    }]
};
var result = sn_cmdb.IdentificationEngine.createOrUpdateCI('ServiceNow', JSON.stringify(payload));
gs.info(result);
```

</details>

<details>
<summary><b>src/scripts/test_impact.js</b></summary>

```javascript
/*
 * Scripts - Background (PDI only). Replace the CI name with yours.
 */
var ci = new GlideRecord('cmdb_ci');
if (ci.get('name', 'demo-db-01')) {
    gs.info(JSON.stringify(new CIImpact().dependants(ci.getUniqueValue(), 3)));
} else {
    gs.info('CI not found');
}
```

</details>

## Security

Keep native CMDB roles (for example `itil` to read). Restrict relationship edits to CMDB administrators.

## Sample data

Fictitious data. Create any referenced users, groups or CIs before loading it.

`sample-data/cis.csv`

| name | class | serial_number |
|---|---|---|
| demo-db-01 | cmdb_ci_linux_server | DEMO-SN-010 |
| demo-app-01 | cmdb_ci_linux_server | DEMO-SN-001 |
| Demo Payroll App | cmdb_ci_appl | (empty) |

## Testing and results

The expected results describe the intended behaviour. Fill in the actual result and status after running each test in the PDI.

| ID | Type | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC01 | Positive | Query dependants of the database server | Application and service listed with depth | _To be filled after testing_ | Not run |
| TC02 | Positive | Run IRE load twice | One CI, updated not duplicated | _To be filled after testing_ | Not run |
| TC03 | Negative | Query unknown CI | Message CI not found | _To be filled after testing_ | Not run |
| TC04 | Negative | Create a circular relationship | Walk ends; no infinite loop | _To be filled after testing_ | Not run |

### Results summary

| Total tests | Passed | Failed | Not run |
|---|---|---|---|
| 4 | 0 | 0 | 4 |

### Expected outcome

When all tests pass, the solution should meet these goals:

- Model at least 5 CIs and 4 relationships
- Find dependants up to 3 levels
- Avoid duplicate CIs
- Report CIs with no owner

**My observed outcome:** _Write two or three lines about what you saw in your instance._

## Screenshots

Screens to capture in the PDI. In the GitHub editor, drag each image under its caption.

**1. Update set `STU_09`**

_Screenshot to be added (`01-update-set.png`)_

**2. CI relationship list or Dependency View**

_Screenshot to be added (`02-configuration.png`)_

**3. `CIImpact` Script Include**

_Screenshot to be added (`03-script.png`)_

**4. Native CMDB role or ACL**

_Screenshot to be added (`04-security.png`)_

**5. TC01: Query dependants of the database server**

_Screenshot to be added (`05-positive-test.png`)_

**6. TC03: Query unknown CI**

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
| Changes are missing from the update set | `STU_09` was not current | Make it current and move or redo the changes |

### Where to look

Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.

### Key challenges and solutions

| # | Challenge | Cause | Solution |
|---|---|---|---|
| 1 | The dependant list is empty | Parent and child are reversed in the relationship | Create the relationship so the parent depends on the child |
| 2 | A circular relationship could loop forever | Two CIs depend on each other | The script tracks visited CIs and stops at three levels |
| 3 | The test script prints CI not found | The CI name differs from `demo-db-01` | Replace the name in the test script with your CI's name |

## Project tasks

These tasks can also be created as GitHub Issues.

- [ ] Set up the PDI and update set
- [ ] Create CIs from sample data
- [ ] Add relationships with type `Depends on::Used by` (parent depends on child)
- [ ] Create the Script Include; run the test script in Scripts - Background on a PDI only
- [ ] Advanced: load CIs through the Identification and Reconciliation Engine
- [ ] Run all test cases and record results
- [ ] Add screenshots and finalise the README

## Deployment

1. System Update Sets > Local Update Sets: create `STU_09` and make it current **before** building.
2. Build. Scripts and tables are captured; test data, users and groups generally are not.
3. Mark Complete, then Export to XML.
4. Review the XML for secrets or personal data before committing it here.

## Demonstration

1. State the business problem.
2. Show the data model.
3. Run one positive test: Query dependants of the database server.
4. Run one negative test: Query unknown CI.
5. Explain one script and one limitation.

## Limitations and future work

- Relationship direction depends on the type chosen
- IRE results depend on identification rules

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
