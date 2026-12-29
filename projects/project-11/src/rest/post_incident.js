/*
 * Scripted REST Resource | POST /incidents
 */
(function process(/*RESTAPIRequest*/ request, /*RESTAPIResponse*/ response) {
    var body = request.body.data || {};
    var externalId = String(body.external_id || '').trim();
    var summary = String(body.short_description || '').trim();
    if (!externalId || !summary || externalId.length > 100) {
        response.setError(new sn_ws_err.BadRequestError('external_id and short_description are required.'));
        return;
    }
    var inc = new GlideRecordSecure('incident');
    inc.addQuery('correlation_display', 'student_integration');
    inc.addQuery('correlation_id', externalId);
    inc.setLimit(1);
    inc.query();
    if (inc.next()) {
        response.setStatus(200);
        return { number: inc.getValue('number'), created: false };
    }
    inc.initialize();
    inc.setValue('short_description', summary.substring(0, 160));
    inc.setValue('correlation_id', externalId);
    inc.setValue('correlation_display', 'student_integration');
    if (!inc.insert()) {
        var err = new sn_ws_err.ServiceError();
        err.setStatus(403);
        err.setMessage('Incident could not be created.');
        response.setError(err);
        return;
    }
    response.setStatus(201);
    return { number: inc.getValue('number'), created: true };
})(request, response);
