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
