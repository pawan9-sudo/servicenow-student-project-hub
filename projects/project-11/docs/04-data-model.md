# Data model: REST API Integration Framework

| Table | Type | Fields |
|---|---|---|
| `incident` | Native | correlation_id, correlation_display, short_description |
| `u_integration_log` | Custom | u_source (String), u_status (Integer), u_message (String 1000) |

## Relationships
```mermaid
erDiagram
  incident ||--o{ u_integration_log : "traced by"
```

