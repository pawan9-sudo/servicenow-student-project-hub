# Step-by-step configuration

Do this in **your** Personal Developer Instance. These steps expand the original implementation guide. They do not prove the application works until you test it.

## Common setup
1. Request a free PDI at https://developer.servicenow.com and sign in as admin.
2. Note your release name. State values and plugin availability can differ by release.
3. These materials use global scope and `u_` names, as the source does.
4. Create update set `STU_05` and make it current before you build.
5. ACL edits need the elevated `security_admin` role.
6. Export your update set often. PDIs hibernate.

## Original implementation guide
# Implementation guide: Access Request Approval Automation

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create table `u_business_application`
2. Create catalog item `Application Access` with variables application (Reference), access_level (Select: read, write, admin), justification (Multi-line)
3. Add the catalog client script
4. Build the flow and set it as the item's process
5. Add the self-approval Business Rule

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [justification_required.js](src/client-scripts/justification_required.js) | Catalog Client Script ; Catalog Item: Application Access ; Type: onSubmit ; UI Type: All |
| [block_self_approval.js](src/business-rules/block_self_approval.js) | Business Rule ; Table: sysapproval_approver ; When: before ; Update ; Condition: State changes to Approved ; Note: also applies to other request types |

## Flow Designer
Trigger: Service Catalog. 1) Get Catalog Variables. 2) Ask For Approval: requested_for.manager. 3) If rejected, Update Record stage and End. 4) Ask For Approval: application.u_owner. 5) If approved, Create Catalog Task for the fulfilment group and wait. Test with a requester who has a manager set.

## Security
u_business_application: read for all authenticated users (`snc_internal`), write for `admin`.

## Integration
Advanced stage only: after approval, call a provisioning API with RESTMessageV2 (see project 11).

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.


## Copy-paste script examples
Paste each script into the record type named in its header. After pasting, save the record and run the test cases. If your release rejects a field name or state value, record the difference. Do not invent a passing result.

### `src/business-rules/block_self_approval.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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

### `src/client-scripts/justification_required.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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


## Sample data
Load sample files only after the referenced groups, users or CIs exist in your instance. The sample files use fictitious values.

## What you must do yourself
- Create the records in the instance
- Confirm each positive and negative test
- Capture screenshots
- Write what failed and what you changed
