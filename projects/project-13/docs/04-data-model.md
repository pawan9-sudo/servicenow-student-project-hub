# Data model: Role-Based Access Control and ACL Security

| Table | Type | Fields |
|---|---|---|
| `u_conf_case` | Custom | u_subject (String), u_opened_for (Reference sys_user), u_assignee (Reference sys_user), u_notes_confidential (String) |
| `sys_user_has_role` | Native | user, role |

## Relationships
```mermaid
erDiagram
  sys_user ||--o{ u_conf_case : "opens"
  sys_user_group ||--o{ sys_group_has_role : "grants"
  sys_user_role ||--o{ sys_group_has_role : "in"
```

