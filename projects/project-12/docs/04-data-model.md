# Data model: Data Import and Transformation Engine

| Table | Type | Fields |
|---|---|---|
| `u_imp_computer` | Import set staging (created by the load) | u_name, u_serial_number, u_owner_email |
| `cmdb_ci_computer` | Native | name, serial_number, assigned_to |

## Relationships
```mermaid
erDiagram
  u_imp_computer }o--o| cmdb_ci_computer : "transforms to"
  sys_user ||--o{ cmdb_ci_computer : "assigned"
```

