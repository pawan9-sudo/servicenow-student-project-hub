/*
 * Catalog Client Script | Item: Hardware Request | Type: onChange | Variable: qty
 */
function onChange(control, oldValue, newValue, isLoading) {
    if (isLoading || newValue === '') {
        return;
    }
    g_form.hideFieldMsg('qty', true);
    if (!/^[1-5]$/.test(newValue)) {
        g_form.showFieldMsg('qty', 'Enter a whole number from 1 to 5.', 'error');
        g_form.setValue('qty', '');
    }
}
