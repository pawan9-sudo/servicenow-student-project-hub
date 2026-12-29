<p align="center"><img src="images/banner.png" alt="Duplicate Incident Detection" width="900"></p>

# Duplicate Incident Detection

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

A duplicate detection tool that helps agents spot similar tickets raised for the same outage. It compares the short descriptions of active incidents from the last 7 days using word overlap and shows up to 5 likely matches. The agent decides what to do, and no incident is closed or merged automatically.

| Item | Details |
|---|---|
| Project | 08: Duplicate Incident Detection |
| Category | ITSM |
| Level | Intermediate |
| Platform | ServiceNow Personal Developer Instance (PDI) |
| Author | YOUR NAME |
| ServiceNow release | YOUR RELEASE |
| Repository | `servicenow-project-08-duplicate-incident-detection` |

## Business problem

One outage produces many similar tickets.

### Objective

Compare short descriptions of recent active incidents with token overlap and warn the agent.

## Features

1. Check incidents from the last 7 days
2. Suggest matches scoring 0.5 or more
3. Never close or merge automatically
4. Show at most 5 matches

## Technologies

**ServiceNow areas:** Incident Management

**Skills and tools:** Token similarity, GlideAjax, GlideRecordSecure, Client Scripts, ServiceNow Personal Developer Instance, JavaScript, Mermaid, Git and GitHub

**Capability notes:** B (custom matching). C: Predictive Intelligence similarity is a licensed capability and not required.

_A = native platform, B = custom development, C = licensed product, D = external system._

## Architecture

### System architecture

<p align="center"><img src="images/system.png" alt="System architecture" width="849"></p>

### Workflow

<p align="center"><img src="images/workflow.png" alt="Workflow" width="268"></p>

### Data flow

<p align="center"><img src="images/data-flow.png" alt="Data flow" width="830"></p>

## Data model

| Table | Type | Fields |
|---|---|---|
| `incident` | Native | short_description, category, active, parent_incident, sys_created_on |

### Relationships

<p align="center"><img src="images/tables.png" alt="Table relationships" width="344"></p>

## Setup and installation

### Prerequisites

- A ServiceNow PDI from https://developer.servicenow.com with admin access
- The elevated `security_admin` role for any ACL changes
- A GitHub account

### Prepare the instance

1. Sign in to the PDI and note the release name. State values and plugin availability can differ by release.
2. Go to **System Update Sets > Local Update Sets** and create update set `STU_08`.
3. Make `STU_08` the current update set before building. The project uses global scope and `u_` names.

### Build steps

1. Create the Script Includes (matcher first, then Ajax wrapper)
2. Create the onChange client script on short_description

## Implementation

### Components

| File | Where and when it runs |
|---|---|
| [DuplicateMatcher.js](src/script-includes/DuplicateMatcher.js) | Script Include · Name: DuplicateMatcher |
| [DuplicateIncidentAjax.js](src/script-includes/DuplicateIncidentAjax.js) | Script Include · Name: DuplicateIncidentAjax · Client callable: true |
| [show_duplicates.js](src/client-scripts/show_duplicates.js) | Client Script · Table: incident · Type: onChange · Field: short_description |

### Flow Designer

Not needed for the MVP.

### Source code

<details>
<summary><b>src/client-scripts/show_duplicates.js</b></summary>

```javascript
/*
 * Client Script | Table: incident | Type: onChange | Field: short_description
 */
function onChange(control, oldValue, newValue, isLoading) {
    if (isLoading || newValue.length < 10) {
        return;
    }
    g_form.hideFieldMsg('short_description', true);
    var ga = new GlideAjax('DuplicateIncidentAjax');
    ga.addParam('sysparm_name', 'findMatches');
    ga.addParam('sysparm_text', newValue);
    ga.addParam('sysparm_sys_id', g_form.getUniqueValue());
    ga.getXMLAnswer(function(answer) {
        var matches = JSON.parse(answer || '[]');
        if (matches.length === 0) {
            return;
        }
        var numbers = matches.map(function(m) { return m.number; }).join(', ');
        g_form.showFieldMsg('short_description', 'Possible duplicates: ' + numbers, 'info');
    });
}
```

</details>

<details>
<summary><b>src/script-includes/DuplicateIncidentAjax.js</b></summary>

```javascript
/*
 * Script Include | Name: DuplicateIncidentAjax | Client callable: true
 */
var DuplicateIncidentAjax = Class.create();
DuplicateIncidentAjax.prototype = Object.extendsObject(global.AbstractAjaxProcessor, {
    findMatches: function() {
        var text = this.getParameter('sysparm_text');
        var self = this.getParameter('sysparm_sys_id');
        var matcher = new DuplicateMatcher();
        var found = [];
        var inc = new GlideRecordSecure('incident');
        inc.addActiveQuery();
        inc.addQuery('sys_created_on', '>=', gs.daysAgoStart(7));
        inc.addQuery('sys_id', '!=', self);
        inc.orderByDesc('sys_created_on');
        inc.setLimit(200);
        inc.query();
        while (inc.next()) {
            var score = matcher.similarity(text, inc.getValue('short_description'));
            if (score >= 0.5) {
                found.push({ number: inc.getValue('number'), score: score });
            }
        }
        found.sort(function(a, b) { return b.score - a.score; });
        return JSON.stringify(found.slice(0, 5));
    },
    type: 'DuplicateIncidentAjax'
});
```

</details>

<details>
<summary><b>src/script-includes/DuplicateMatcher.js</b></summary>

```javascript
/*
 * Script Include | Name: DuplicateMatcher
 */
var DuplicateMatcher = Class.create();
DuplicateMatcher.prototype = {
    initialize: function() {
        this.stopWords = ['the', 'and', 'not', 'for', 'with', 'is', 'my', 'on', 'in', 'to'];
    },

    tokens: function(text) {
        var words = String(text || '').toLowerCase().split(/[^a-z0-9]+/);
        var out = {};
        for (var i = 0; i < words.length; i++) {
            if (words[i].length > 1 && this.stopWords.indexOf(words[i]) === -1) {
                out[words[i]] = true;
            }
        }
        return out;
    },

    similarity: function(a, b) {
        var x = this.tokens(a);
        var y = this.tokens(b);
        var shared = 0;
        var total = Object.keys(x).length;
        for (var k in y) {
            if (x[k]) {
                shared++;
            } else {
                total++;
            }
        }
        return total === 0 ? 0 : shared / total;
    },

    type: 'DuplicateMatcher'
};
```

</details>

## Security

The Ajax class uses GlideRecordSecure so users only see incidents they may read.

## Sample data

Fictitious data. Create any referenced users, groups or CIs before loading it.

`sample-data/duplicates.csv`

| short_description | expected |
|---|---|
| VPN not connecting from home | base record |
| Home VPN is not connecting | match |
| Printer out of toner | no match |

## Testing and results

The expected results describe the intended behaviour. Fill in the actual result and status after running each test in the PDI.

| ID | Type | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC01 | Positive | Enter similar text to an open ticket | Match listed | _To be filled after testing_ | Not run |
| TC02 | Positive | Link child to parent_incident | Relationship saved | _To be filled after testing_ | Not run |
| TC03 | Negative | Unrelated text | No message | _To be filled after testing_ | Not run |
| TC04 | Negative | Fewer than 10 characters | No server call | _To be filled after testing_ | Not run |

### Results summary

| Total tests | Passed | Failed | Not run |
|---|---|---|---|
| 4 | 0 | 0 | 4 |

### Expected outcome

When all tests pass, the solution should meet these goals:

- Check incidents from the last 7 days
- Suggest matches scoring 0.5 or more
- Never close or merge automatically
- Show at most 5 matches

**My observed outcome:** _Write two or three lines about what you saw in your instance._

## Screenshots

Screens to capture in the PDI. In the GitHub editor, drag each image under its caption.

**1. Update set `STU_08`**

_Screenshot to be added (`01-update-set.png`)_

**2. List of similar test incidents**

_Screenshot to be added (`02-configuration.png`)_

**3. `DuplicateMatcher` Script Include**

_Screenshot to be added (`03-script.png`)_

**4. `DuplicateIncidentAjax` using GlideRecordSecure**

_Screenshot to be added (`04-security.png`)_

**5. TC01: Enter similar text to an open ticket**

_Screenshot to be added (`05-positive-test.png`)_

**6. TC03: Unrelated text**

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
| Changes are missing from the update set | `STU_08` was not current | Make it current and move or redo the changes |

### Where to look

Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.

### Key challenges and solutions

| # | Challenge | Cause | Solution |
|---|---|---|---|
| 1 | No matches appear | `DuplicateIncidentAjax` is not client callable | Tick Client callable and create `DuplicateMatcher` first |
| 2 | Demo incidents are not matched | Only active incidents from the last 7 days are checked | Create fresh test incidents |
| 3 | Common words inflate similarity | Words such as the and with appear in many tickets | The matcher ignores a list of common words |

## Project tasks

These tasks can also be created as GitHub Issues.

- [ ] Set up the PDI and update set
- [ ] Create the Script Includes (matcher first, then Ajax wrapper)
- [ ] Create the onChange client script on short_description
- [ ] Run all test cases and record results
- [ ] Add screenshots and finalise the README

## Deployment

1. System Update Sets > Local Update Sets: create `STU_08` and make it current **before** building.
2. Build. Scripts and tables are captured; test data, users and groups generally are not.
3. Mark Complete, then Export to XML.
4. Review the XML for secrets or personal data before committing it here.

## Demonstration

1. State the business problem.
2. Show the data model.
3. Run one positive test: Enter similar text to an open ticket.
4. Run one negative test: Unrelated text.
5. Explain one script and one limitation.

## Limitations and future work

- Word overlap misses synonyms
- Only the latest 200 candidates are checked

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
