/*
 * Advanced, Scripts - Background. Verify the discovery source value exists on your instance.
 */
var payload = {
    items: [{
        className: 'cmdb_ci_linux_server',
        values: { name: 'demo-app-01', serial_number: 'DEMO-SN-001' }
    }]
};
var result = sn_cmdb.IdentificationEngine.createOrUpdateCI('ServiceNow', JSON.stringify(payload));
gs.info(result);
