<p align="center"><img src="images/banner.png" alt="REST API Integration Framework" width="900"></p>

# REST API Integration Framework

![ServiceNow](https://img.shields.io/badge/Platform-ServiceNow-0b1f3a) ![Integration](https://img.shields.io/badge/Category-Integration-e87722) ![Advanced](https://img.shields.io/badge/Level-Advanced-1c3d66)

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

A REST integration framework that lets an external monitoring tool create ServiceNow incidents and lets ServiceNow send updates back. An authenticated inbound API validates input, returns suitable status codes and creates only one incident per external ID. Outbound calls go through a REST Message, and failures are logged without exposing secrets.

| Item | Details |
|---|---|
| Project | 11: REST API Integration Framework |
| Category | Integration |
| Level | Advanced |
| Platform | ServiceNow Personal Developer Instance (PDI) |
| Author | YOUR NAME |
| ServiceNow release | YOUR RELEASE |
| Repository | `servicenow-project-11-rest-api-integration` |

## Business problem

An external monitoring tool creates incidents, and ServiceNow sends updates back.

### Objective

Scripted REST API (inbound) with idempotency, and an outbound REST Message with logging.

## Features

1. POST creates one incident per external id
2. Validate input and return correct status codes
3. Require authentication and an integration role
4. Log outbound failures without exposing secrets

## Technologies

**ServiceNow areas:** Scripted REST APIs, Outbound REST, Incident

**Skills and tools:** Scripted REST, REST Message, OAuth concepts, Idempotency, ServiceNow Personal Developer Instance, JavaScript, Mermaid, Git and GitHub

**Capability notes:** A (Table API, REST Message, OAuth) + B (Scripted REST). C: Integration Hub spokes may need a subscription. D: needs an external endpoint.

_A = native platform, B = custom development, C = licensed product, D = external system._

## Architecture

### System architecture

<p align="center"><img src="images/system.png" alt="System architecture" width="840"></p>

### Workflow

<p align="center"><img src="images/workflow.png" alt="Workflow" width="296"></p>

### Data flow

<p align="center"><img src="images/data-flow.png" alt="Data flow" width="830"></p>

### Integration flow

<p align="center"><img src="images/integration.png" alt="Integration flow" width="650"></p>

## Data model

| Table | Type | Fields |
|---|---|---|
| `incident` | Native | correlation_id, correlation_display, short_description |
| `u_integration_log` | Custom | u_source (String), u_status (Integer), u_message (String 1000) |

### Relationships

<p align="center"><img src="images/tables.png" alt="Table relationships" width="234"></p>

## Setup and installation

### Prerequisites

- A ServiceNow PDI from https://developer.servicenow.com with admin access
- The elevated `security_admin` role for any ACL changes
- A GitHub account

### Prepare the instance

1. Sign in to the PDI and note the release name. State values and plugin availability can differ by release.
2. Go to **System Update Sets > Local Update Sets** and create update set `STU_11`.
3. Make `STU_11` the current update set before building. The project uses global scope and `u_` names.

### Build steps

1. System Web Services > Scripted REST APIs: create API `student_integration`, resource POST `/incidents` with the script; keep Requires authentication checked
2. Create a REST API ACL requiring role `u_integration` and apply it to the resource
3. Create table u_integration_log
4. System Web Services > Outbound > REST Message `Partner API`, HTTP method `post_update` with variable ${body}
5. For OAuth: System OAuth > Application Registry; then set the REST Message authentication to OAuth 2.0 with that profile

## Implementation

### Components

| File | Where and when it runs |
|---|---|
| [post_incident.js](src/rest/post_incident.js) | Scripted REST Resource · POST /incidents |
| [PartnerClient.js](src/script-includes/PartnerClient.js) | Script Include · Name: PartnerClient |
| [sample_request.sh](src/rest/sample_request.sh) | Run from your own computer. Credentials are read from environment variables. |

### Flow Designer

Optional flow or async Business Rule triggers the outbound call when correlation_id is set and state changes.

### Integration

Inbound: OAuth 2.0 (preferred) or basic authentication for PDI learning. Outbound: REST Message with stored credentials; secrets stay in ServiceNow records, never in code or Git. For a free test endpoint use a mock service you control.

### Source code

<details>
<summary><b>src/rest/post_incident.js</b></summary>

```javascript
/*
 * Scripted REST Resource | POST /incidents
 */
(function process(/*RESTAPIRequest*/ request, /*RESTAPIResponse*/ response) {
    var body = request.body.data || {};
    var externalId = String(body.external_id || '').trim();
    var summary = String(body.short_description || '').trim();
    if (!externalId || !summary || externalId.length > 100) {
        response.setError(new sn_ws_err.BadRequestError('external_id and short_description are required.'));
        return;
    }
    var inc = new GlideRecordSecure('incident');
    inc.addQuery('correlation_display', 'student_integration');
    inc.addQuery('correlation_id', externalId);
    inc.setLimit(1);
    inc.query();
    if (inc.next()) {
        response.setStatus(200);
        return { number: inc.getValue('number'), created: false };
    }
    inc.initialize();
    inc.setValue('short_description', summary.substring(0, 160));
    inc.setValue('correlation_id', externalId);
    inc.setValue('correlation_display', 'student_integration');
    if (!inc.insert()) {
        var err = new sn_ws_err.ServiceError();
        err.setStatus(403);
        err.setMessage('Incident could not be created.');
        response.setError(err);
        return;
    }
    response.setStatus(201);
    return { number: inc.getValue('number'), created: true };
})(request, response);
```

</details>

<details>
<summary><b>src/rest/sample_request.sh</b></summary>

```bash
#!/usr/bin/env bash
# Run from your own computer. Credentials are read from environment variables.
# Usage: SN_INSTANCE=devXXXXX SN_TOKEN=... bash sample_request.sh
# Copy the exact resource path from your Scripted REST API record.
: "${SN_INSTANCE:?set SN_INSTANCE}"
: "${SN_TOKEN:?set SN_TOKEN}"
: "${SN_API_PATH:?set SN_API_PATH, e.g. /api/<namespace>/student_integration/incidents}"
curl -sS -X POST "https://${SN_INSTANCE}.service-now.com${SN_API_PATH}" \
  -H "Authorization: Bearer ${SN_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"external_id":"MON-1001","short_description":"Disk usage high on demo-db-01"}'
```

</details>

<details>
<summary><b>src/script-includes/PartnerClient.js</b></summary>

```javascript
/*
 * Script Include | Name: PartnerClient
 */
var PartnerClient = Class.create();
PartnerClient.prototype = {
    initialize: function() {},

    sendUpdate: function(payload) {
        try {
            var msg = new sn_ws.RESTMessageV2('Partner API', 'post_update');
            msg.setStringParameterNoEscape('body', JSON.stringify(payload));
            msg.setHttpTimeout(10000);
            var res = msg.execute();
            var status = res.getStatusCode();
            var ok = status >= 200 && status < 300;
            if (!ok) {
                this._log(status, res.haveError() ? res.getErrorMessage() : 'Unexpected status');
            }
            return ok;
        } catch (e) {
            this._log(0, e.message);
            return false;
        }
    },

    _log: function(status, message) {
        var log = new GlideRecord('u_integration_log');
        log.initialize();
        log.setValue('u_source', 'PartnerClient');
        log.setValue('u_status', status);
        log.setValue('u_message', String(message).substring(0, 1000));
        log.insert();
    },

    type: 'PartnerClient'
};
```

</details>

## Security

Integration user: role `u_integration` plus the minimum needed to create incidents. Enable Web service access only. Never use admin.

## Sample data

Fictitious data. Create any referenced users, groups or CIs before loading it.

`sample-data/request.json`

```json
{"external_id": "MON-1001", "short_description": "Disk usage high on demo-db-01"}
```

## Testing and results

The expected results describe the intended behaviour. Fill in the actual result and status after running each test in the PDI.

| ID | Type | Test steps | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TC01 | Positive | POST new external id | 201 and incident number | _To be filled after testing_ | Not run |
| TC02 | Positive | POST same id again | 200, created false, no duplicate | _To be filled after testing_ | Not run |
| TC03 | Negative | Omit short_description | 400 | _To be filled after testing_ | Not run |
| TC04 | Negative | No credentials | 401 | _To be filled after testing_ | Not run |
| TC05 | Negative | Outbound endpoint returns 500 | Log row, returns false | _To be filled after testing_ | Not run |

### Results summary

| Total tests | Passed | Failed | Not run |
|---|---|---|---|
| 5 | 0 | 0 | 5 |

### Expected outcome

When all tests pass, the solution should meet these goals:

- POST creates one incident per external id
- Validate input and return correct status codes
- Require authentication and an integration role
- Log outbound failures without exposing secrets

**My observed outcome:** _Write two or three lines about what you saw in your instance._

## Screenshots

Screens to capture in the PDI. In the GitHub editor, drag each image under its caption.

**1. Update set `STU_11`**

_Screenshot to be added (`01-update-set.png`)_

**2. Scripted REST API resource**

_Screenshot to be added (`02-configuration.png`)_

**3. `PartnerClient` Script Include**

_Screenshot to be added (`03-script.png`)_

**4. REST API ACL requiring `u_integration`**

_Screenshot to be added (`04-security.png`)_

**5. TC01: POST new external id**

_Screenshot to be added (`05-positive-test.png`)_

**6. TC03: Omit short_description**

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
| Changes are missing from the update set | `STU_11` was not current | Make it current and move or redo the changes |

### Where to look

Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.

### Key challenges and solutions

| # | Challenge | Cause | Solution |
|---|---|---|---|
| 1 | The API returns 403 | The integration user cannot create incidents | Give the user `u_integration` and the minimum access needed to create incidents |
| 2 | Retries could create duplicate incidents | Monitoring tools resend requests | The API looks up `correlation_id` and returns the existing incident |
| 3 | Outbound calls fail | The REST Message or method name differs from the script | Name them exactly `Partner API` and `post_update` |

## Project tasks

These tasks can also be created as GitHub Issues.

- [ ] Set up the PDI and update set
- [ ] System Web Services > Scripted REST APIs: create API `student_integration`, resource POST `/incidents` with the script; keep Requires authentication checked
- [ ] Create a REST API ACL requiring role `u_integration` and apply it to the resource
- [ ] Create table u_integration_log
- [ ] System Web Services > Outbound > REST Message `Partner API`, HTTP method `post_update` with variable ${body}
- [ ] For OAuth: System OAuth > Application Registry; then set the REST Message authentication to OAuth 2.0 with that profile
- [ ] Run all test cases and record results
- [ ] Add screenshots and finalise the README

## Deployment

1. System Update Sets > Local Update Sets: create `STU_11` and make it current **before** building.
2. Build. Scripts and tables are captured; test data, users and groups generally are not.
3. Mark Complete, then Export to XML.
4. Review the XML for secrets or personal data before committing it here.

## Demonstration

1. State the business problem.
2. Show the data model.
3. Run one positive test: POST new external id.
4. Run one negative test: Omit short_description.
5. Explain one script and one limitation.

## Limitations and future work

- Two simultaneous identical requests could still create duplicates
- No retry queue in the MVP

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
