/*
 * ACL script | Table: u_conf_case | Operations: read, write | Requires role: u_case_user
 */
answer = gs.hasRole('u_case_manager') ||
    current.getValue('u_opened_for') === gs.getUserID() ||
    current.getValue('u_assignee') === gs.getUserID();
