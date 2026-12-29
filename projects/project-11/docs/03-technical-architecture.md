# Technical architecture

The diagrams below are the architecture diagrams supplied with this project.

# Architecture: REST API Integration Framework

## System
```mermaid
flowchart LR
  U["External system"] --> UI["Scripted REST API"]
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
  P --> T[("incident")]
  T --> R["Lists, reports, notifications"]
```

## Tables
```mermaid
erDiagram
  incident ||--o{ u_integration_log : "traced by"
```

## Workflow
```mermaid
flowchart TD
  S0["External system sends POST"]
  S1["Authenticate and check role"]
  S2["Validate"]
  S3["Already exists?"]
  S4["Create or return incident"]
  S5["Respond"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S4 --> S5
```

## Integration
```mermaid
sequenceDiagram
  participant E as External system
  participant S as ServiceNow
  E->>S: POST /incidents with OAuth token
  S->>S: Validate and check external id
  S-->>E: 201 or 200 with number
  S->>E: Outbound update
  E-->>S: Status code
```


## Modules involved
- Scripted REST APIs
- Outbound REST
- Incident

## Technologies used
- Scripted REST
- REST Message
- OAuth concepts
- Idempotency
- ServiceNow Personal Developer Instance
- JavaScript
- Mermaid
- Git and GitHub
