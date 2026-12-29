/*
 * Transform Script | When: onBefore
 */
(function runTransformScript(source, map, log, target /*undefined onStart*/) {
    var serial = String(source.u_serial_number || '').trim();
    var name = String(source.u_name || '').trim();
    if (!serial || !name) {
        ignore = true;
        log.warn('Row ' + source.sys_import_row + ' ignored: name and serial number are required.');
        return;
    }
    target.serial_number = serial.toUpperCase();
    target.name = name;
})(source, map, log, target);
