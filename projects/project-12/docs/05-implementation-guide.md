# Step-by-step configuration

Do this in **your** Personal Developer Instance. These steps expand the original implementation guide. They do not prove the application works until you test it.

## Common setup
1. Request a free PDI at https://developer.servicenow.com and sign in as admin.
2. Note your release name. State values and plugin availability can differ by release.
3. These materials use global scope and `u_` names, as the source does.
4. Create update set `STU_12` and make it current before you build.
5. ACL edits need the elevated `security_admin` role.
6. Export your update set often. PDIs hibernate.

## Original implementation guide
# Implementation guide: Data Import and Transformation Engine

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. System Import Sets > Load Data: upload sample CSV, table u_imp_computer
2. Create Transform Map to cmdb_ci_computer
3. Field maps: u_name to name, u_serial_number to serial_number with Coalesce = true
4. Add the two transform scripts and run Transform
5. For production-style CMDB loads, prefer IRE (project 9); this direct map is for learning

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [transform_onBefore.js](src/scripts/transform_onBefore.js) | Transform Script ; When: onBefore |
| [transform_onAfter.js](src/scripts/transform_onAfter.js) | Transform Script ; When: onAfter ; Links the owner by email |

## Flow Designer
Optional: Scheduled Data Import for a recurring file source.

## Security
Only `admin` or `import_admin` may load and transform. Staging data may contain personal data; delete it after use.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.


## Copy-paste script examples
Paste each script into the record type named in its header. After pasting, save the record and run the test cases. If your release rejects a field name or state value, record the difference. Do not invent a passing result.

### `src/scripts/transform_onAfter.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Transform Script | When: onAfter | Links the owner by email
 */
(function runTransformScript(source, map, log, target /*undefined onStart*/) {
    var email = String(source.u_owner_email || '').trim().toLowerCase();
    if (!email) {
        return;
    }
    var user = new GlideRecord('sys_user');
    if (user.get('email', email)) {
        target.assigned_to = user.getUniqueValue();
        target.update();
    } else {
        log.warn('Row ' + source.sys_import_row + ': no user for the given email.');
    }
})(source, map, log, target);
```

### `src/scripts/transform_onBefore.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Transform Script | When: onBefore
 */
(function runTransformScript(source, map, log, target /*undefined onStart*/) {
    var serial = String(source.u_serial_number || '').trim();
    var name = String(source.u_name || '').trim();
    if (!serial || !name) {
        ignore = true;
        log.warn('Row ' + source.sys_import_row + ' ignored: name and serial number are required.');
        return;
    }
    target.serial_number = serial.toUpperCase();
    target.name = name;
})(source, map, log, target);
```


## Sample data
Load sample files only after the referenced groups, users or CIs exist in your instance. The sample files use fictitious values.

## What you must do yourself
- Create the records in the instance
- Confirm each positive and negative test
- Capture screenshots
- Write what failed and what you changed
