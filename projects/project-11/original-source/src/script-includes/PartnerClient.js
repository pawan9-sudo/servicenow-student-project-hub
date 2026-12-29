/*
 * Script Include | Name: PartnerClient
 */
var PartnerClient = Class.create();
PartnerClient.prototype = {
    initialize: function() {},

    sendUpdate: function(payload) {
        try {
            var msg = new sn_ws.RESTMessageV2('Partner API', 'post_update');
            msg.setStringParameterNoEscape('body', JSON.stringify(payload));
            msg.setHttpTimeout(10000);
            var res = msg.execute();
            var status = res.getStatusCode();
            var ok = status >= 200 && status < 300;
            if (!ok) {
                this._log(status, res.haveError() ? res.getErrorMessage() : 'Unexpected status');
            }
            return ok;
        } catch (e) {
            this._log(0, e.message);
            return false;
        }
    },

    _log: function(status, message) {
        var log = new GlideRecord('u_integration_log');
        log.initialize();
        log.setValue('u_source', 'PartnerClient');
        log.setValue('u_status', status);
        log.setValue('u_message', String(message).substring(0, 1000));
        log.insert();
    },

    type: 'PartnerClient'
};
