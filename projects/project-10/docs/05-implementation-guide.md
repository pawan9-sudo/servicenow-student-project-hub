# Step-by-step configuration

Do this in **your** Personal Developer Instance. These steps expand the original implementation guide. They do not prove the application works until you test it.

## Common setup
1. Request a free PDI at https://developer.servicenow.com and sign in as admin.
2. Note your release name. State values and plugin availability can differ by release.
3. These materials use global scope and `u_` names, as the source does.
4. Create update set `STU_10` and make it current before you build.
5. ACL edits need the elevated `security_admin` role.
6. Export your update set often. PDIs hibernate.

## Original implementation guide
# Implementation guide: Hardware and Software Asset Management

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create a hardware model and model category
2. Create assets through Asset > Portfolios > Hardware Assets
3. Create u_software_entitlement
4. Add the Business Rules and scheduled job; register event `asset.warranty.expiring`

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [require_owner.js](src/business-rules/require_owner.js) | Business Rule ; Table: alm_hardware ; When: before ; Insert, Update ; Condition: State is In use (install_status = 1) |
| [check_compliance.js](src/business-rules/check_compliance.js) | Business Rule ; Table: u_software_entitlement ; When: before ; Insert, Update |
| [warranty_job.js](src/scripts/warranty_job.js) | Scheduled Script Execution ; Daily |

## Flow Designer
Optional flow: on offboarding task (project 4), look up assets assigned to the employee and create a recovery task.

## Security
Use native `asset` role for assets. u_software_entitlement: read and write for `asset`.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.


## Copy-paste script examples
Paste each script into the record type named in its header. After pasting, save the record and run the test cases. If your release rejects a field name or state value, record the difference. Do not invent a passing result.

### `src/business-rules/check_compliance.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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

### `src/business-rules/require_owner.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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

### `src/scripts/warranty_job.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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


## Sample data
Load sample files only after the referenced groups, users or CIs exist in your instance. The sample files use fictitious values.

## What you must do yourself
- Create the records in the instance
- Confirm each positive and negative test
- Capture screenshots
- Write what failed and what you changed
