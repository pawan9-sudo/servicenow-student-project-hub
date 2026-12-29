/*
 * Business Rule | Table: u_software_entitlement | When: before | Insert, Update
 */
(function executeRule(current, previous) {
    var bought = parseInt(current.getValue('u_purchased'), 10) || 0;
    var used = parseInt(current.getValue('u_installed'), 10) || 0;
    current.setValue('u_compliant', used <= bought);
})(current, previous);
