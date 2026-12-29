/*
 * Business Rule | Table: alm_hardware | When: before | Insert, Update | Condition: State is In use (install_status = 1)
 */
(function executeRule(current, previous) {
    if (current.assigned_to.nil()) {
        gs.addErrorMessage('An asset that is In use must have an owner.');
        current.setAbortAction(true);
    }
})(current, previous);
