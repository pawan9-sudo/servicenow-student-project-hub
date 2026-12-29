# Step-by-step configuration

Do this in **your** Personal Developer Instance. These steps expand the original implementation guide. They do not prove the application works until you test it.

## Common setup
1. Request a free PDI at https://developer.servicenow.com and sign in as admin.
2. Note your release name. State values and plugin availability can differ by release.
3. These materials use global scope and `u_` names, as the source does.
4. Create update set `STU_13` and make it current before you build.
5. ACL edits need the elevated `security_admin` role.
6. Export your update set often. PDIs hibernate.

## Original implementation guide
# Implementation guide: Role-Based Access Control and ACL Security

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create the table with Create access controls unchecked
2. Create roles and groups; add test users
3. Elevate to security_admin, then create the ACLs below
4. Test each cell of the matrix with Impersonate

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [read_case.js](src/acl/read_case.js) | ACL script ; Table: u_conf_case ; Operations: read, write ; Requires role: u_case_user |
| [before_query.js](src/business-rules/before_query.js) | Business Rule ; Table: u_conf_case ; When: before ; Query ; Keeps lists clean; does not replace ACLs |

## Flow Designer
Not needed.

## Security
Create: (1) u_conf_case read, role u_case_user, script `read_case.js`; (2) u_conf_case create, role u_case_user; (3) u_conf_case write, role u_case_user, same script; (4) u_conf_case delete, role admin; (5) u_conf_case.u_notes_confidential read and write, role u_case_manager. u_case_manager contains u_case_user. Also check the table has no broader `*` rule granting access.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.


## Copy-paste script examples
Paste each script into the record type named in its header. After pasting, save the record and run the test cases. If your release rejects a field name or state value, record the difference. Do not invent a passing result.

### `src/acl/read_case.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * ACL script | Table: u_conf_case | Operations: read, write | Requires role: u_case_user
 */
answer = gs.hasRole('u_case_manager') ||
    current.getValue('u_opened_for') === gs.getUserID() ||
    current.getValue('u_assignee') === gs.getUserID();
```

### `src/business-rules/before_query.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Business Rule | Table: u_conf_case | When: before | Query | Keeps lists clean; does not replace ACLs
 */
(function executeRule(current, previous) {
    if (gs.getSession().isInteractive() && !gs.hasRole('u_case_manager')) {
        var me = gs.getUserID();
        var q = current.addQuery('u_opened_for', me);
        q.addOrCondition('u_assignee', me);
    }
})(current, previous);
```


## Sample data
Load sample files only after the referenced groups, users or CIs exist in your instance. The sample files use fictitious values.

## What you must do yourself
- Create the records in the instance
- Confirm each positive and negative test
- Capture screenshots
- Write what failed and what you changed
