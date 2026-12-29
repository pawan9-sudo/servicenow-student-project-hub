# Technical architecture

The diagrams below are the architecture diagrams supplied with this project.

# Architecture: Duplicate Incident Detection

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
  P --> T[("incident")]
  T --> R["Lists, reports, notifications"]
```

## Tables
```mermaid
erDiagram
  incident ||--o{ incident : "parent_incident"
```

## Workflow
```mermaid
flowchart TD
  S0["Agent types description"]
  S1["GlideAjax call"]
  S2["Server scores candidates"]
  S3["Show matches"]
  S4["Agent links parent"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
```


## Modules involved
- Incident Management

## Technologies used
- Token similarity
- GlideAjax
- GlideRecordSecure
- Client Scripts
- ServiceNow Personal Developer Instance
- JavaScript
- Mermaid
- Git and GitHub
