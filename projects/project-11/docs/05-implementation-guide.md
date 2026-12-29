# Step-by-step configuration

Do this in **your** Personal Developer Instance. These steps expand the original implementation guide. They do not prove the application works until you test it.

## Common setup
1. Request a free PDI at https://developer.servicenow.com and sign in as admin.
2. Note your release name. State values and plugin availability can differ by release.
3. These materials use global scope and `u_` names, as the source does.
4. Create update set `STU_11` and make it current before you build.
5. ACL edits need the elevated `security_admin` role.
6. Export your update set often. PDIs hibernate.

## Original implementation guide
# Implementation guide: REST API Integration Framework

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. System Web Services > Scripted REST APIs: create API `student_integration`, resource POST `/incidents` with the script; keep Requires authentication checked
2. Create a REST API ACL requiring role `u_integration` and apply it to the resource
3. Create table u_integration_log
4. System Web Services > Outbound > REST Message `Partner API`, HTTP method `post_update` with variable ${body}
5. For OAuth: System OAuth > Application Registry; then set the REST Message authentication to OAuth 2.0 with that profile

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [post_incident.js](src/rest/post_incident.js) | Scripted REST Resource ; POST /incidents |
| [PartnerClient.js](src/script-includes/PartnerClient.js) | Script Include ; Name: PartnerClient |
| [sample_request.sh](src/rest/sample_request.sh) | Run from your own computer. Credentials are read from environment variables. |

## Flow Designer
Optional flow or async Business Rule triggers the outbound call when correlation_id is set and state changes.

## Security
Integration user: role `u_integration` plus the minimum needed to create incidents. Enable Web service access only. Never use admin.

## Integration
Inbound: OAuth 2.0 (preferred) or basic authentication for PDI learning. Outbound: REST Message with stored credentials; secrets stay in ServiceNow records, never in code or Git. For a free test endpoint use a mock service you control.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.


## Copy-paste script examples
Paste each script into the record type named in its header. After pasting, save the record and run the test cases. If your release rejects a field name or state value, record the difference. Do not invent a passing result.

### `src/rest/post_incident.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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

### `src/rest/sample_request.sh`

```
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

### `src/script-includes/PartnerClient.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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


## Sample data
Load sample files only after the referenced groups, users or CIs exist in your instance. The sample files use fictitious values.

## What you must do yourself
- Create the records in the instance
- Confirm each positive and negative test
- Capture screenshots
- Write what failed and what you changed
