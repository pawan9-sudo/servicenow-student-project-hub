/*
 * Business Rule | Table: change_request | When: before | Insert, Update | Order: 100
 */
(function executeRule(current, previous) {
    var result = new ChangeRiskCalculator().calculate(current);
    current.setValue('u_risk_score', result.score);
    current.setValue('u_risk_reasons', result.reasons);
})(current, previous);
