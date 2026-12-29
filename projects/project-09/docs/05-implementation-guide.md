# Step-by-step configuration

Do this in **your** Personal Developer Instance. These steps expand the original implementation guide. They do not prove the application works until you test it.

## Common setup
1. Request a free PDI at https://developer.servicenow.com and sign in as admin.
2. Note your release name. State values and plugin availability can differ by release.
3. These materials use global scope and `u_` names, as the source does.
4. Create update set `STU_09` and make it current before you build.
5. ACL edits need the elevated `security_admin` role.
6. Export your update set often. PDIs hibernate.

## Original implementation guide
# Implementation guide: CMDB and CI Relationship Management

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create CIs from sample data
2. Add relationships with type `Depends on::Used by` (parent depends on child)
3. Create the Script Include; run the test script in Scripts - Background on a PDI only
4. Advanced: load CIs through the Identification and Reconciliation Engine

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [CIImpact.js](src/script-includes/CIImpact.js) | Script Include ; Name: CIImpact |
| [test_impact.js](src/scripts/test_impact.js) | Scripts - Background (PDI only). Replace the CI name with yours. |
| [ire_load.js](src/scripts/ire_load.js) | Advanced, Scripts - Background. Verify the discovery source value exists on your instance. |

## Flow Designer
Not needed for the MVP.

## Security
Keep native CMDB roles (for example `itil` to read). Restrict relationship edits to CMDB administrators.

## Integration
Advanced stage: import CI data using project 12, then pass it to IRE rather than inserting directly.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.


## Copy-paste script examples
Paste each script into the record type named in its header. After pasting, save the record and run the test cases. If your release rejects a field name or state value, record the difference. Do not invent a passing result.

### `src/script-includes/CIImpact.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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

### `src/scripts/ire_load.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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

### `src/scripts/test_impact.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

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


## Sample data
Load sample files only after the referenced groups, users or CIs exist in your instance. The sample files use fictitious values.

## What you must do yourself
- Create the records in the instance
- Confirm each positive and negative test
- Capture screenshots
- Write what failed and what you changed
