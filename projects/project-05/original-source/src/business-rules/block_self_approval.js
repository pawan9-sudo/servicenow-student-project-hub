/*
 * Business Rule | Table: sysapproval_approver | When: before | Update | Condition: State changes to Approved | Note: also applies to other request types
 */
(function executeRule(current, previous) {
    var item = new GlideRecord('sc_req_item');
    if (!item.get(current.getValue('sysapproval'))) {
        return;
    }
    var requestedFor = item.request.requested_for.toString();
    if (current.getValue('approver') === requestedFor) {
        gs.addErrorMessage('You cannot approve access for yourself.');
        current.setAbortAction(true);
    }
})(current, previous);
