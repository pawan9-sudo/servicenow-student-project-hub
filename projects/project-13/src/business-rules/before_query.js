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
