/*
 * Scheduled Script Execution | Daily
 */
(function() {
    var asset = new GlideRecord('alm_hardware');
    asset.addQuery('warranty_expiration', '>=', gs.daysAgoStart(0));
    asset.addQuery('warranty_expiration', '<=', gs.daysAgoEnd(-30));
    asset.addNotNullQuery('assigned_to');
    asset.query();
    while (asset.next()) {
        gs.eventQueue('asset.warranty.expiring', asset, asset.getValue('assigned_to'), asset.getValue('warranty_expiration'));
    }
})();
