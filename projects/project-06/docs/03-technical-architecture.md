# Technical architecture

The diagrams below are the architecture diagrams supplied with this project.

# Architecture: Hardware Request Service Catalog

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
  P --> T[("sc_cat_item")]
  T --> R["Lists, reports, notifications"]
```

## Tables
```mermaid
erDiagram
  sc_cat_item ||--o{ sc_req_item : "ordered as"
  sc_request ||--o{ sc_req_item : "contains"
  sc_req_item ||--o{ sc_task : "fulfilled by"
```

## Workflow
```mermaid
flowchart TD
  S0["Open catalog item"]
  S1["Fill variables"]
  S2["Submit"]
  S3["Laptop?"]
  S4["Manager approval"]
  S5["Fulfilment task"]
  S6["Delivered"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S4 --> S5
  S5 --> S6
```


## Modules involved
- Service Catalog
- Flow Designer

## Technologies used
- Catalog items
- Variables
- Catalog UI Policy
- Flow Designer
- ServiceNow Personal Developer Instance
- JavaScript
- Mermaid
- Git and GitHub
