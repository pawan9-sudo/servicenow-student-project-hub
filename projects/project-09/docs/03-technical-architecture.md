# Technical architecture

The diagrams below are the architecture diagrams supplied with this project.

# Architecture: CMDB and CI Relationship Management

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
  P --> T[("cmdb_ci_server")]
  T --> R["Lists, reports, notifications"]
```

## Tables
```mermaid
erDiagram
  cmdb_ci ||--o{ cmdb_rel_ci : "is parent in"
  cmdb_ci ||--o{ cmdb_rel_ci : "is child in"
  cmdb_rel_type ||--o{ cmdb_rel_ci : "typed by"
```

## Workflow
```mermaid
flowchart TD
  S0["Load CI data"]
  S1["Identify and reconcile"]
  S2["Create relationships"]
  S3["Query dependants"]
  S4["Assess impact"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
```


## Modules involved
- CMDB
- Dependency views

## Technologies used
- CMDB
- CI relationships
- Script Includes
- IRE concepts
- ServiceNow Personal Developer Instance
- JavaScript
- Mermaid
- Git and GitHub
