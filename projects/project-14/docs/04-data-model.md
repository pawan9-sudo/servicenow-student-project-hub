# Data model: Vulnerability Remediation Management

| Table | Type | Fields |
|---|---|---|
| `u_vuln_finding` | Custom, extends task | u_cve (String), u_severity (Choice: critical, high, medium, low), u_remediation (String), u_escalated (True/False), cmdb_ci (inherited) |

## Relationships
```mermaid
erDiagram
  cmdb_ci ||--o{ u_vuln_finding : "has"
  sys_user_group ||--o{ u_vuln_finding : "fixes"
```

