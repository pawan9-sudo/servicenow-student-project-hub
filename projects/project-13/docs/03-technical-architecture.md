# Technical architecture

The diagrams below are the architecture diagrams supplied with this project.

# Architecture: Role-Based Access Control and ACL Security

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
  P --> T[("u_conf_case")]
  T --> R["Lists, reports, notifications"]
```

## Tables
```mermaid
erDiagram
  sys_user ||--o{ u_conf_case : "opens"
  sys_user_group ||--o{ sys_group_has_role : "grants"
  sys_user_role ||--o{ sys_group_has_role : "in"
```

## Workflow
```mermaid
flowchart TD
  S0["User requests record"]
  S1["Table ACL checked"]
  S2["Field ACL checked"]
  S3["Allow or deny"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
```


## Modules involved
- Access Control
- Custom tables

## Technologies used
- Roles
- Table ACLs
- Field ACLs
- Impersonation testing
- ServiceNow Personal Developer Instance
- JavaScript
- Mermaid
- Git and GitHub
