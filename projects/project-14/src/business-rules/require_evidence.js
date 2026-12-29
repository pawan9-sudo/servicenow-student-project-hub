/*
 * Business Rule | Table: u_vuln_finding | When: before | Update | Condition: State changes to 3 (Closed Complete)
 */
(function executeRule(current, previous) {
    if (!current.getValue('u_remediation')) {
        gs.addErrorMessage('Record the remediation before closing.');
        current.setAbortAction(true);
    }
})(current, previous);
