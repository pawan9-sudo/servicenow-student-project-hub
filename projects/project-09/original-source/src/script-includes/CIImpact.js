/*
 * Script Include | Name: CIImpact
 */
var CIImpact = Class.create();
CIImpact.prototype = {
    initialize: function() {},

    dependants: function(ciId, maxDepth) {
        var seen = {};
        seen[ciId] = true;
        var level = [ciId];
        var result = [];
        for (var depth = 1; depth <= (maxDepth || 3) && level.length; depth++) {
            var next = [];
            var rel = new GlideRecord('cmdb_rel_ci');
            rel.addQuery('child', 'IN', level.join(','));
            rel.query();
            while (rel.next()) {
                var parentId = rel.getValue('parent');
                if (!seen[parentId]) {
                    seen[parentId] = true;
                    next.push(parentId);
                    result.push({ name: rel.parent.getDisplayValue(), depth: depth });
                }
            }
            level = next;
        }
        return result;
    },

    type: 'CIImpact'
};
