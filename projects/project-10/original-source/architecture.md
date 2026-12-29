# Architecture: Hardware and Software Asset Management

## System
```mermaid
flowchart LR
  U["User or agent"] --> UI["Form, portal or catalog"]
  UI --> L["Server logic and flows"]
  L --> DB[("ServiceNow tables")]
  L --> N["Notifications and logs"]
  SEC["Roles and ACLs"] -.-> DB
```

## Data Flow
```mermaid
flowchart LR
  I["Input"] --> V["Validate"]
  V -->|valid| P["Process"]
  V -->|invalid| E["Error message"]
  P --> T[("alm_hardware")]
  T --> R["Lists, reports, notifications"]
```

## Tables
```mermaid
erDiagram
  cmdb_model ||--o{ alm_hardware : "model of"
  sys_user ||--o{ alm_hardware : "assigned"
  cmdb_ci ||--o| alm_hardware : "linked"
```

## Workflow
```mermaid
flowchart TD
  S0["Receive asset"]
  S1["In stock"]
  S2["Assign to user"]
  S3["In use"]
  S4["Return"]
  S5["Retire"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S4 --> S5
```
