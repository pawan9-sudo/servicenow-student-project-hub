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
