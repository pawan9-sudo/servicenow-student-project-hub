/*
 * Catalog Client Script | Catalog Item: Application Access | Type: onSubmit | UI Type: All
 */
function onSubmit() {
    var level = g_form.getValue('access_level');
    var reason = g_form.getValue('justification').trim();
    if (level === 'admin' && reason.length < 30) {
        g_form.addErrorMessage('Admin access needs a justification of at least 30 characters.');
        return false;
    }
    return true;
}
