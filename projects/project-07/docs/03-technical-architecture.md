# Technical architecture

The diagrams below are the architecture diagrams supplied with this project.

# Architecture: Change Risk Assessment Engine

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
  P --> T[("change_request")]
  T --> R["Lists, reports, notifications"]
```

## Tables
```mermaid
erDiagram
  cmdb_ci ||--o{ change_request : "affected by"
```

## Workflow
```mermaid
flowchart TD
  S0["Change saved"]
  S1["Gather factors"]
  S2["Add weighted points"]
  S3["Store score and reasons"]
  S4["Gate at Authorize"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
```


## Modules involved
- Change Management
- CMDB

## Technologies used
- Change Management
- Script Includes
- Business Rules
- Custom fields
- ServiceNow Personal Developer Instance
- JavaScript
- Mermaid
- Git and GitHub
