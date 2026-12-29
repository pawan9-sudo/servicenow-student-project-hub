# Step-by-step configuration

Do this in **your** Personal Developer Instance. These steps expand the original implementation guide. They do not prove the application works until you test it.

## Common setup
1. Request a free PDI at https://developer.servicenow.com and sign in as admin.
2. Note your release name. State values and plugin availability can differ by release.
3. These materials use global scope and `u_` names, as the source does.
4. Create update set `STU_06` and make it current before you build.
5. ACL edits need the elevated `security_admin` role.
6. Export your update set often. PDIs hibernate.

## Original implementation guide
# Implementation guide: Hardware Request Service Catalog

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Service Catalog > Maintain Items: create `Hardware Request`
2. Variables: hardware_type (Select Box: laptop, monitor, keyboard), developer_spec (CheckBox), qty (Single Line Text), reason (Multi-line)
3. Catalog UI Policy: hardware_type is laptop shows developer_spec
4. Add client script, flow and Business Rule

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [validate_quantity.js](src/client-scripts/validate_quantity.js) | Catalog Client Script ; Item: Hardware Request ; Type: onChange ; Variable: qty |
| [enforce_quantity.js](src/business-rules/enforce_quantity.js) | Business Rule ; Table: sc_req_item ; When: before ; Insert ; Condition: Item is Hardware Request |

## Flow Designer
Trigger Service Catalog; Get Catalog Variables; If hardware_type is laptop then Ask For Approval (manager); Create Catalog Task assigned to the Hardware group.

## Security
Use User Criteria on the catalog item (Available For) to control who may order.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.


## Copy-paste script examples
Paste each script into the record type named in its header. After pasting, save the record and run the test cases. If your release rejects a field name or state value, record the difference. Do not invent a passing result.

### `src/business-rules/enforce_quantity.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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

### `src/client-scripts/validate_quantity.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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


## Sample data
Load sample files only after the referenced groups, users or CIs exist in your instance. The sample files use fictitious values.

## What you must do yourself
- Create the records in the instance
- Confirm each positive and negative test
- Capture screenshots
- Write what failed and what you changed
