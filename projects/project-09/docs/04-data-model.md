# Data model: CMDB and CI Relationship Management

| Table | Type | Fields |
|---|---|---|
| `cmdb_ci_server` | Native | name, ip_address, serial_number, owned_by, operational_status |
| `cmdb_ci_appl` | Native | name, version |
| `cmdb_rel_ci` | Native | parent, child, type |
| `cmdb_rel_type` | Native | parent_descriptor, child_descriptor |

## Relationships
```mermaid
erDiagram
  cmdb_ci ||--o{ cmdb_rel_ci : "is parent in"
  cmdb_ci ||--o{ cmdb_rel_ci : "is child in"
  cmdb_rel_type ||--o{ cmdb_rel_ci : "typed by"
```

