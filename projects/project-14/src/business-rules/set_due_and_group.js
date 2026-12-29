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
