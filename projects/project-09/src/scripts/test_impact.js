/*
 * Scripts - Background (PDI only). Replace the CI name with yours.
 */
var ci = new GlideRecord('cmdb_ci');
if (ci.get('name', 'demo-db-01')) {
    gs.info(JSON.stringify(new CIImpact().dependants(ci.getUniqueValue(), 3)));
} else {
    gs.info('CI not found');
}
