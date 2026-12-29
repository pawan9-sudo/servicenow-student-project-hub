/*
 * Business Rule | Table: sc_req_item | When: before | Insert | Condition: Item is Hardware Request
 */
(function executeRule(current, previous) {
    var qty = String(current.variables.qty);
    if (!/^[1-5]$/.test(qty)) {
        gs.addErrorMessage('Quantity must be between 1 and 5.');
        current.setAbortAction(true);
    }
})(current, previous);
