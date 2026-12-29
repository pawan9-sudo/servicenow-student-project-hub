# Step-by-step configuration

Do this in **your** Personal Developer Instance. These steps expand the original implementation guide. They do not prove the application works until you test it.

## Common setup
1. Request a free PDI at https://developer.servicenow.com and sign in as admin.
2. Note your release name. State values and plugin availability can differ by release.
3. These materials use global scope and `u_` names, as the source does.
4. Create update set `STU_14` and make it current before you build.
5. ACL edits need the elevated `security_admin` role.
6. Export your update set often. PDIs hibernate.

## Original implementation guide
# Implementation guide: Vulnerability Remediation Management

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create u_vuln_finding extending Task
2. Set Support group on test CIs
3. Create the Business Rules and daily job
4. Register event `vuln.finding.overdue`
5. Use fictitious CVE ids such as CVE-0000-0001 in sample data

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [set_due_and_group.js](src/business-rules/set_due_and_group.js) | Business Rule ; Table: u_vuln_finding ; When: before ; Insert |
| [require_evidence.js](src/business-rules/require_evidence.js) | Business Rule ; Table: u_vuln_finding ; When: before ; Update ; Condition: State changes to 3 (Closed Complete) |
| [overdue_job.js](src/scripts/overdue_job.js) | Scheduled Script Execution ; Daily |

## Flow Designer
Optional: flow requests risk-acceptance approval from a security manager instead of remediation.

## Security
Create role `u_vuln_analyst`; restrict read and write to it and the assigned group. Vulnerability data is sensitive.

## Integration
Advanced: receive scanner results through the Scripted REST pattern in project 11.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.


## Copy-paste script examples
Paste each script into the record type named in its header. After pasting, save the record and run the test cases. If your release rejects a field name or state value, record the difference. Do not invent a passing result.

### `src/business-rules/require_evidence.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Business Rule | Table: u_vuln_finding | When: before | Update | Condition: State changes to 3 (Closed Complete)
 */
(function executeRule(current, previous) {
    if (!current.getValue('u_remediation')) {
        gs.addErrorMessage('Record the remediation before closing.');
        current.setAbortAction(true);
    }
})(current, previous);
```

### `src/business-rules/set_due_and_group.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Business Rule | Table: u_vuln_finding | When: before | Insert
 */
(function executeRule(current, previous) {
    var days = { critical: 7, high: 30, medium: 60, low: 90 }[current.getValue('u_severity')];
    if (!days) {
        gs.addErrorMessage('Select a severity.');
        current.setAbortAction(true);
        return;
    }
    var due = new GlideDateTime();
    due.addDaysUTC(days);
    current.setValue('due_date', due);
    if (current.assignment_group.nil() && !current.cmdb_ci.nil()) {
        current.setValue('assignment_group', current.cmdb_ci.support_group.toString());
    }
})(current, previous);
```

### `src/scripts/overdue_job.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Scheduled Script Execution | Daily
 */
(function() {
    var f = new GlideRecord('u_vuln_finding');
    f.addActiveQuery();
    f.addQuery('due_date', '<', new GlideDateTime());
    f.addQuery('u_escalated', false);
    f.query();
    while (f.next()) {
        gs.eventQueue('vuln.finding.overdue', f, f.getValue('assignment_group'), f.getValue('u_severity'));
        f.setValue('u_escalated', true);
        f.update();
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
