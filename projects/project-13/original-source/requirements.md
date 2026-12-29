# Requirements: Role-Based Access Control and ACL Security

## Business use case
Confidential case records must be visible only to the right people.

## Functional requirements
1. Roles u_case_user and u_case_manager
2. Users see cases they opened or are assigned
3. Only managers see u_notes_confidential
4. Only admin deletes
5. Grant roles to groups, not individuals

## Advanced extension
Start only after all MVP tests pass. Add one improvement that addresses a limitation below.

## Limitations
- Admin override applies to ACLs by default
- Before-query rule shown only limits interactive sessions; ACLs protect APIs
