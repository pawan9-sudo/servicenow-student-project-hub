# Step-by-step configuration

Do this in **your** Personal Developer Instance. These steps expand the original implementation guide. They do not prove the application works until you test it.

## Common setup
1. Request a free PDI at https://developer.servicenow.com and sign in as admin.
2. Note your release name. State values and plugin availability can differ by release.
3. These materials use global scope and `u_` names, as the source does.
4. Create update set `STU_07` and make it current before you build.
5. ACL edits need the elevated `security_admin` role.
6. Export your update set often. PDIs hibernate.

## Original implementation guide
# Implementation guide: Change Risk Assessment Engine

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Add fields u_risk_score and u_risk_reasons to change_request
2. Add a True/False field u_critical to cmdb_ci for the MVP
3. Create the Script Include and two Business Rules

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [ChangeRiskCalculator.js](src/script-includes/ChangeRiskCalculator.js) | Script Include ; Name: ChangeRiskCalculator |
| [calculate_risk.js](src/business-rules/calculate_risk.js) | Business Rule ; Table: change_request ; When: before ; Insert, Update ; Order: 100 |
| [gate_authorize.js](src/business-rules/gate_authorize.js) | Business Rule ; Table: change_request ; When: before ; Update ; Order: 200 ; Condition: State changes to Authorize (check the state value on your instance) |

## Flow Designer
Optional flow: when u_risk_score >= 70, send an approval request to a CAB group.

## Security
Make u_risk_score and u_risk_reasons read-only for users with a field-level write ACL limited to `admin`; Business Rules are not blocked by ACLs.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.


## Copy-paste script examples
Paste each script into the record type named in its header. After pasting, save the record and run the test cases. If your release rejects a field name or state value, record the difference. Do not invent a passing result.

### `src/business-rules/calculate_risk.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Business Rule | Table: change_request | When: before | Insert, Update | Order: 100
 */
(function executeRule(current, previous) {
    var result = new ChangeRiskCalculator().calculate(current);
    current.setValue('u_risk_score', result.score);
    current.setValue('u_risk_reasons', result.reasons);
})(current, previous);
```

### `src/business-rules/gate_authorize.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Business Rule | Table: change_request | When: before | Update | Order: 200 | Condition: State changes to Authorize (check the state value on your instance)
 */
(function executeRule(current, previous) {
    var score = parseInt(current.getValue('u_risk_score'), 10) || 0;
    if (score >= 70 && !current.getValue('backout_plan')) {
        gs.addErrorMessage('High-risk change needs a backout plan before authorization.');
        current.setAbortAction(true);
    }
})(current, previous);
```

### `src/script-includes/ChangeRiskCalculator.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Script Include | Name: ChangeRiskCalculator
 */
var ChangeRiskCalculator = Class.create();
ChangeRiskCalculator.prototype = {
    initialize: function() {},

    calculate: function(change) {
        var score = 0;
        var reasons = [];
        function add(points, why) {
            score += points;
            reasons.push('+' + points + ' ' + why);
        }
        var type = change.getValue('type');
        if (type === 'emergency') {
            add(30, 'emergency change');
        } else if (type === 'normal') {
            add(15, 'normal change');
        }
        if (!change.cmdb_ci.nil() && change.cmdb_ci.u_critical.toString() === 'true') {
            add(25, 'critical CI');
        }
        if (!change.getValue('test_plan')) {
            add(15, 'no test plan');
        }
        if (!change.getValue('backout_plan')) {
            add(20, 'no backout plan');
        }
        if (this._hasFailedHistory(change)) {
            add(10, 'earlier unsuccessful change on this CI');
        }
        return { score: Math.min(score, 100), reasons: reasons.join('; ') };
    },

    _hasFailedHistory: function(change) {
        if (change.cmdb_ci.nil()) {
            return false;
        }
        var past = new GlideRecord('change_request');
        past.addQuery('cmdb_ci', change.getValue('cmdb_ci'));
        past.addQuery('close_code', 'unsuccessful');
        past.addQuery('sys_created_on', '>=', gs.daysAgoStart(180));
        past.setLimit(1);
        past.query();
        return past.hasNext();
    },

    type: 'ChangeRiskCalculator'
};
```


## Sample data
Load sample files only after the referenced groups, users or CIs exist in your instance. The sample files use fictitious values.

## What you must do yourself
- Create the records in the instance
- Confirm each positive and negative test
- Capture screenshots
- Write what failed and what you changed
