# Data model: Duplicate Incident Detection

| Table | Type | Fields |
|---|---|---|
| `incident` | Native | short_description, category, active, parent_incident, sys_created_on |

## Relationships
```mermaid
erDiagram
  incident ||--o{ incident : "parent_incident"
```

