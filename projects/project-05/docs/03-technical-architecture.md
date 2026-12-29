# Technical architecture

The diagrams below are the architecture diagrams supplied with this project.

# Architecture: Access Request Approval Automation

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
  P --> T[("sc_req_item")]
  T --> R["Lists, reports, notifications"]
```

## Tables
```mermaid
erDiagram
  sc_req_item ||--o{ sysapproval_approver : "needs"
  sc_req_item ||--o{ sc_task : "fulfilled by"
  u_business_application ||--o{ sc_req_item : "requested in"
```

## Workflow
```mermaid
flowchart TD
  S0["Submit catalog item"]
  S1["Manager approval"]
  S2["Owner approval"]
  S3["Create catalog task"]
  S4["Close request"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
```

## Integration
```mermaid
flowchart LR
  F["Approved request"] --> A["Provisioning API (advanced)"] --> D["Target application"]
```


## Modules involved
- Service Catalog
- Flow Designer
- Approvals

## Technologies used
- Service Catalog
- Flow Designer
- Approvals
- Catalog Client Scripts
- ServiceNow Personal Developer Instance
- JavaScript
- Mermaid
- Git and GitHub
