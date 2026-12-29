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
