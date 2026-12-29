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
