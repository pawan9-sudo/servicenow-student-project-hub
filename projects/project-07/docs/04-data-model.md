# Data model: Change Risk Assessment Engine

| Table | Type | Fields |
|---|---|---|
| `change_request` | Native, with custom fields | u_risk_score (Integer), u_risk_reasons (String 1000), type, cmdb_ci, test_plan, backout_plan, close_code |
| `cmdb_ci` | Native | busines_criticality or your own u_critical (True/False) |

## Relationships
```mermaid
erDiagram
  cmdb_ci ||--o{ change_request : "affected by"
```

