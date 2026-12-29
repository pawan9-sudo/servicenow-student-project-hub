<p align="center"><img src="images/banner.png" alt="Change Risk Assessment Engine" width="900"></p>

# Change Risk Assessment Engine

![ServiceNow](https://img.shields.io/badge/Platform-ServiceNow-0b1f3a) ![ITSM](https://img.shields.io/badge/Category-ITSM-e87722) ![Intermediate](https://img.shields.io/badge/Level-Intermediate-1c3d66)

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

A change risk engine that gives change managers a consistent, explainable score from 0 to 100. The score considers change type, CI criticality, the test and backout plans, and recent failed changes on the same CI. The score and its reasons are stored in custom fields, and a high-risk change cannot move to Authorize without a backout plan.

| Item | Details |
|---|---|
| Project | 07: Change Risk Assessment Engine |
| Category | ITSM |
| Level | Intermediate |
| Platform | ServiceNow Personal Developer Instance (PDI) |
| Author | YOUR NAME |
| ServiceNow release | YOUR RELEASE |
| Repository | `servicenow-project-07-change-risk-assessment` |

## Business problem

Change managers want a consistent, explainable risk score.

### Objective

Score 0-100 from change type, CI criticality, test plan, backout plan and recent failed changes on the same CI.

## Features

1. Calculate score when key fields change
2. Store score and reasons in custom fields
3. Do not overwrite the native Risk field
4. High score blocks moving to Authorize without a backout plan

## Technologies

**ServiceNow areas:** Change Management, CMDB

**Skills and tools:** Change Management, Script Includes, Business Rules, Custom fields, ServiceNow Personal Developer Instance, JavaScript, Mermaid, Git and GitHub

**Capability notes:** A (Change Management has native Risk Assessment and risk conditions) + B (custom score kept separately).

_A = native platform, B = custom development, C = licensed product, D = external system._

## Architecture

### System architecture

<p align="center"><img src="images/system.png" alt="System architecture" width="849"></p>

### Workflow

<p align="center"><img src="images/workflow.png" alt="Workflow" width="262"></p>

### Data flow

<p align="center"><img src="images/data-flow.png" alt="Data flow" width="890"></p>

## Data model

| Table | Type | Fields |
|---|---|---|
| `change_request` | Native, with custom fields | u_risk_score (Integer), u_risk_reasons (String 1000), type, cmdb_ci, test_plan, backout_plan, close_code |
| `cmdb_ci` | Native | busines_criticality or your own u_critical (True/False) |

### Relationships

<p align="center"><img src="images/tables.png" alt="Table relationships" width="227"></p>

## Setup and installation

### Prerequisites

- A ServiceNow PDI from https://developer.servicenow.com with admin access
- The elevated `security_admin` role for any ACL changes
- A GitHub account

### Prepare the instance

1. Sign in to the PDI and note the release name. State values and plugin availability can differ by release.
2. Go to **System Update Sets > Local Update Sets** and create update set `STU_07`.
3. Make `STU_07` the current update set before building. The project uses global scope and `u_` names.

### Build steps

1. Add fields u_risk_score and u_risk_reasons to change_request
2. Add a True/False field u_critical to cmdb_ci for the MVP
3. Create the Script Include and two Business Rules

## Implementation

### Components

| File | Where and when it runs |
|---|---|
| [ChangeRiskCalculator.js](src/script-includes/ChangeRiskCalculator.js) | Script Include · Name: ChangeRiskCalculator |
| [calculate_risk.js](src/business-rules/calculate_risk.js) | Business Rule · Table: change_request · When: before · Insert, Update · Order: 100 |
| [gate_authorize.js](src/business-rules/gate_authorize.js) | Business Rule · Table: change_request · When: before · Update · Order: 200 · Condition: State changes to Authorize (check the state value on your instance) |

### Flow Designer

Optional flow: when u_risk_score >= 70, send an approval request to a CAB group.

### Source code

<details>
<summary><b>src/business-rules/calculate_risk.js</b></summary>

```javascript
/*
 * Business Rule | Table: change_request | When: before | Insert, Update | Order: 100
 */
(function executeRule(current, previous) {
    var result = new ChangeRiskCalculator().calculate(current);
    current.setValue('u_risk_score', result.score);
    current.setValue('u_risk_reasons', result.reasons);
})(current, previous);
```

</details>

<details>
<summary><b>src/business-rules/gate_authorize.js</b></summary>

```javascript
/*
 * Business Rule | Table: change_request | When: before | Update | Order: 200 | Condition: State changes to Authorize (check the state value on your instance)
 */
(function executeRule(current, previous) {
    var score = parseInt(current.getValue('u_risk_score'), 10) || 0;
    if (score >= 70 && !current.getValue('backout_plan')) {
        gs.addErrorMessage('High-risk change needs a backout plan before authorization.');
        current.setAbortAction(true);
    }
})(current, previous);
```

</details>

<details>
<summary><b>src/script-includes/ChangeRiskCalculator.js</b></summary>

```javascript
/*
 * Script Include | Name: ChangeRiskCalculator
 */
var ChangeRiskCalculator = Class.create();
ChangeRiskCalculator.prototype = {
    initialize: function() {},

    calculate: function(change) {
        var score = 0;
        var reasons = [];
        function add(points, why) {
            score += points;
            reasons.push('+' + points + ' ' + why);
        }
        var type = change.getValue('type');
        if (type === 'emergency') {
            add(30, 'emergency change');
        } else if (type === 'normal') {
            add(15, 'normal change');
        }
        if (!change.cmdb_ci.nil() && change.cmdb_ci.u_critical.toString() === 'true') {
            add(25, 'critical CI');
        }
        if (!change.getValue('test_plan')) {
            add(15, 'no test plan');
        }
        if (!change.getValue('backout_plan')) {
            add(20, 'no backout plan');
        }
        if (this._hasFailedHistory(change)) {
            add(10, 'earlier unsuccessful change on this CI');
        }
        return { score: Math.min(score, 100), reasons: reasons.join('; ') };
    },

    _hasFailedHistory: function(change) {
        if (change.cmdb_ci.nil()) {
            return false;
        }
        var past = new GlideRecord('change_request');
        past.addQuery('cmdb_ci', change.getValue('cmdb_ci'));
        past.addQuery('close_code', 'unsuccessful');
        past.addQuery('sys_created_on', '>=', gs.daysAgoStart(180));
        past.setLimit(1);
        past.query();
        return past.hasNext();
    },

    type: 'ChangeRiskCalculator'
};
```

</details>

## Security

Make u_risk_score and u_risk_reasons read-only for users with a field-level write ACL limited to `admin`; Business Rules are not blocked by ACLs.

## Sample data

Fictitious data. Create any referenced users, groups or CIs before loading it.

`sample-data/changes.csv`

| type | u_critical | test_plan | backout_plan | expected_score |
|---|---|---|---|---|
| standard | false | yes | yes | 0 |
| normal | true | yes | yes | 40 |
| emergency | true | no | no | 90 |

## Testing and results

The expected results describe the intended behaviour. Fill in the actual result and status after running each test in the PDI.

| ID | Type | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC01 | Positive | Normal change, critical CI, both plans | Score 40 | _To be filled after testing_ | Not run |
| TC02 | Positive | Emergency, critical CI, no plans | Score 90 | _To be filled after testing_ | Not run |
| TC03 | Negative | Authorize score 90 without backout plan | Blocked | _To be filled after testing_ | Not run |
| TC04 | Negative | Change without CI | No error; CI points not added | _To be filled after testing_ | Not run |

### Results summary

| Total tests | Passed | Failed | Not run |
|---|---|---|---|
| 4 | 0 | 0 | 4 |

### Expected outcome

When all tests pass, the solution should meet these goals:

- Calculate score when key fields change
- Store score and reasons in custom fields
- Do not overwrite the native Risk field
- High score blocks moving to Authorize without a backout plan

**My observed outcome:** _Write two or three lines about what you saw in your instance._

## Screenshots

Screens to capture in the PDI. In the GitHub editor, drag each image under its caption.

**1. Update set `STU_07`**

_Screenshot to be added (`01-update-set.png`)_

**2. Change form showing risk score and reasons**

_Screenshot to be added (`02-configuration.png`)_

**3. `ChangeRiskCalculator` Script Include**

_Screenshot to be added (`03-script.png`)_

**4. Field-level ACL on `u_risk_score`**

_Screenshot to be added (`04-security.png`)_

**5. TC01: Normal change, critical CI, both plans**

_Screenshot to be added (`05-positive-test.png`)_

**6. TC03: Authorize score 90 without backout plan**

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
| Changes are missing from the update set | `STU_07` was not current | Make it current and move or redo the changes |

### Where to look

Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.

### Key challenges and solutions

| # | Challenge | Cause | Solution |
|---|---|---|---|
| 1 | A high-risk change is not blocked | The Authorize state value differs, or the check runs before scoring | Confirm the state value and keep scoring at order 100 and the check at order 200 |
| 2 | Scores are higher than expected during testing | An earlier unsuccessful change exists on the same CI | Test with a CI that has no failed changes |
| 3 | Users could edit the score | Custom fields are editable by default | Restrict write access to the score fields with a field-level ACL |

## Project tasks

These tasks can also be created as GitHub Issues.

- [ ] Set up the PDI and update set
- [ ] Add fields u_risk_score and u_risk_reasons to change_request
- [ ] Add a True/False field u_critical to cmdb_ci for the MVP
- [ ] Create the Script Include and two Business Rules
- [ ] Run all test cases and record results
- [ ] Add screenshots and finalise the README

## Deployment

1. System Update Sets > Local Update Sets: create `STU_07` and make it current **before** building.
2. Build. Scripts and tables are captured; test data, users and groups generally are not.
3. Mark Complete, then Export to XML.
4. Review the XML for secrets or personal data before committing it here.

## Demonstration

1. State the business problem.
2. Show the data model.
3. Run one positive test: Normal change, critical CI, both plans.
4. Run one negative test: Authorize score 90 without backout plan.
5. Explain one script and one limitation.

## Limitations and future work

- Weights are teaching assumptions, not an industry standard
- State model and close codes vary; verify values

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
