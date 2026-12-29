# Technical architecture

The diagrams below are the architecture diagrams supplied with this project.

# Architecture: Data Import and Transformation Engine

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
  P --> T[("u_imp_computer")]
  T --> R["Lists, reports, notifications"]
```

## Tables
```mermaid
erDiagram
  u_imp_computer }o--o| cmdb_ci_computer : "transforms to"
  sys_user ||--o{ cmdb_ci_computer : "assigned"
```

## Workflow
```mermaid
flowchart TD
  S0["Upload CSV"]
  S1["Staging table"]
  S2["onBefore validation"]
  S3["Coalesce match"]
  S4["Insert or update"]
  S5["Review history"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S4 --> S5
```


## Modules involved
- Import Sets
- CMDB computers

## Technologies used
- Import Sets
- Transform Maps
- Coalesce
- Transform scripts
- ServiceNow Personal Developer Instance
- JavaScript
- Mermaid
- Git and GitHub
