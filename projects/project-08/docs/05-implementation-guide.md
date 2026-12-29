# Step-by-step configuration

Do this in **your** Personal Developer Instance. These steps expand the original implementation guide. They do not prove the application works until you test it.

## Common setup
1. Request a free PDI at https://developer.servicenow.com and sign in as admin.
2. Note your release name. State values and plugin availability can differ by release.
3. These materials use global scope and `u_` names, as the source does.
4. Create update set `STU_08` and make it current before you build.
5. ACL edits need the elevated `security_admin` role.
6. Export your update set often. PDIs hibernate.

## Original implementation guide
# Implementation guide: Duplicate Incident Detection

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create the Script Includes (matcher first, then Ajax wrapper)
2. Create the onChange client script on short_description

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [DuplicateMatcher.js](src/script-includes/DuplicateMatcher.js) | Script Include ; Name: DuplicateMatcher |
| [DuplicateIncidentAjax.js](src/script-includes/DuplicateIncidentAjax.js) | Script Include ; Name: DuplicateIncidentAjax ; Client callable: true |
| [show_duplicates.js](src/client-scripts/show_duplicates.js) | Client Script ; Table: incident ; Type: onChange ; Field: short_description |

## Flow Designer
Not needed for the MVP.

## Security
The Ajax class uses GlideRecordSecure so users only see incidents they may read.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.


## Copy-paste script examples
Paste each script into the record type named in its header. After pasting, save the record and run the test cases. If your release rejects a field name or state value, record the difference. Do not invent a passing result.

### `src/client-scripts/show_duplicates.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Client Script | Table: incident | Type: onChange | Field: short_description
 */
function onChange(control, oldValue, newValue, isLoading) {
    if (isLoading || newValue.length < 10) {
        return;
    }
    g_form.hideFieldMsg('short_description', true);
    var ga = new GlideAjax('DuplicateIncidentAjax');
    ga.addParam('sysparm_name', 'findMatches');
    ga.addParam('sysparm_text', newValue);
    ga.addParam('sysparm_sys_id', g_form.getUniqueValue());
    ga.getXMLAnswer(function(answer) {
        var matches = JSON.parse(answer || '[]');
        if (matches.length === 0) {
            return;
        }
        var numbers = matches.map(function(m) { return m.number; }).join(', ');
        g_form.showFieldMsg('short_description', 'Possible duplicates: ' + numbers, 'info');
    });
}
```

### `src/script-includes/DuplicateIncidentAjax.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Script Include | Name: DuplicateIncidentAjax | Client callable: true
 */
var DuplicateIncidentAjax = Class.create();
DuplicateIncidentAjax.prototype = Object.extendsObject(global.AbstractAjaxProcessor, {
    findMatches: function() {
        var text = this.getParameter('sysparm_text');
        var self = this.getParameter('sysparm_sys_id');
        var matcher = new DuplicateMatcher();
        var found = [];
        var inc = new GlideRecordSecure('incident');
        inc.addActiveQuery();
        inc.addQuery('sys_created_on', '>=', gs.daysAgoStart(7));
        inc.addQuery('sys_id', '!=', self);
        inc.orderByDesc('sys_created_on');
        inc.setLimit(200);
        inc.query();
        while (inc.next()) {
            var score = matcher.similarity(text, inc.getValue('short_description'));
            if (score >= 0.5) {
                found.push({ number: inc.getValue('number'), score: score });
            }
        }
        found.sort(function(a, b) { return b.score - a.score; });
        return JSON.stringify(found.slice(0, 5));
    },
    type: 'DuplicateIncidentAjax'
});
```

### `src/script-includes/DuplicateMatcher.js`

Copy this source into the ServiceNow record named in the file header. Syntax was checked. It has not been run in a ServiceNow instance.

```javascript
/*
 * Script Include | Name: DuplicateMatcher
 */
var DuplicateMatcher = Class.create();
DuplicateMatcher.prototype = {
    initialize: function() {
        this.stopWords = ['the', 'and', 'not', 'for', 'with', 'is', 'my', 'on', 'in', 'to'];
    },

    tokens: function(text) {
        var words = String(text || '').toLowerCase().split(/[^a-z0-9]+/);
        var out = {};
        for (var i = 0; i < words.length; i++) {
            if (words[i].length > 1 && this.stopWords.indexOf(words[i]) === -1) {
                out[words[i]] = true;
            }
        }
        return out;
    },

    similarity: function(a, b) {
        var x = this.tokens(a);
        var y = this.tokens(b);
        var shared = 0;
        var total = Object.keys(x).length;
        for (var k in y) {
            if (x[k]) {
                shared++;
            } else {
                total++;
            }
        }
        return total === 0 ? 0 : shared / total;
    },

    type: 'DuplicateMatcher'
};
```


## Sample data
Load sample files only after the referenced groups, users or CIs exist in your instance. The sample files use fictitious values.

## What you must do yourself
- Create the records in the instance
- Confirm each positive and negative test
- Capture screenshots
- Write what failed and what you changed
