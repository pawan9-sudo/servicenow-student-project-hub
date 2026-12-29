/*
 * Transform Script | When: onAfter | Links the owner by email
 */
(function runTransformScript(source, map, log, target /*undefined onStart*/) {
    var email = String(source.u_owner_email || '').trim().toLowerCase();
    if (!email) {
        return;
    }
    var user = new GlideRecord('sys_user');
    if (user.get('email', email)) {
        target.assigned_to = user.getUniqueValue();
        target.update();
    } else {
        log.warn('Row ' + source.sys_import_row + ': no user for the given email.');
    }
})(source, map, log, target);
