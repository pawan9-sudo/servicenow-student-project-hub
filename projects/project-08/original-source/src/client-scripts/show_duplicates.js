/*
 * Client Script | Table: incident | Type: onChange | Field: short_description
 */
function onChange(control, oldValue, newValue, isLoading) {
    if (isLoading || newValue.length < 10) {
        return;
    }
    g_form.hideFieldMsg('short_description', true);
    var ga = new GlideAjax('DuplicateIncidentAjax');
    ga.addParam('sysparm_name', 'findMatches');
    ga.addParam('sysparm_text', newValue);
    ga.addParam('sysparm_sys_id', g_form.getUniqueValue());
    ga.getXMLAnswer(function(answer) {
        var matches = JSON.parse(answer || '[]');
        if (matches.length === 0) {
            return;
        }
        var numbers = matches.map(function(m) { return m.number; }).join(', ');
        g_form.showFieldMsg('short_description', 'Possible duplicates: ' + numbers, 'info');
    });
}
