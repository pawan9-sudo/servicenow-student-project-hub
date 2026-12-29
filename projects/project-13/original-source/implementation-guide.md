# Implementation guide: Role-Based Access Control and ACL Security

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create the table with Create access controls unchecked
2. Create roles and groups; add test users
3. Elevate to security_admin, then create the ACLs below
4. Test each cell of the matrix with Impersonate

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [read_case.js](src/acl/read_case.js) | ACL script ; Table: u_conf_case ; Operations: read, write ; Requires role: u_case_user |
| [before_query.js](src/business-rules/before_query.js) | Business Rule ; Table: u_conf_case ; When: before ; Query ; Keeps lists clean; does not replace ACLs |

## Flow Designer
Not needed.

## Security
Create: (1) u_conf_case read, role u_case_user, script `read_case.js`; (2) u_conf_case create, role u_case_user; (3) u_conf_case write, role u_case_user, same script; (4) u_conf_case delete, role admin; (5) u_conf_case.u_notes_confidential read and write, role u_case_manager. u_case_manager contains u_case_user. Also check the table has no broader `*` rule granting access.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.
