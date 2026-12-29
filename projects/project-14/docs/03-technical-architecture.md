# Technical architecture

The diagrams below are the architecture diagrams supplied with this project.

# Architecture: Vulnerability Remediation Management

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
  P --> T[("u_vuln_finding")]
  T --> R["Lists, reports, notifications"]
```

## Tables
```mermaid
erDiagram
  cmdb_ci ||--o{ u_vuln_finding : "has"
  sys_user_group ||--o{ u_vuln_finding : "fixes"
```

## Workflow
```mermaid
flowchart TD
  S0["Finding recorded"]
  S1["Due date and group set"]
  S2["Team remediates"]
  S3["Overdue?"]
  S4["Escalate"]
  S5["Close with evidence"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S4 --> S5
```

## Integration
```mermaid
flowchart LR
  SC["External scanner (advanced)"] --> API["Scripted REST API"] --> F[("u_vuln_finding")]
```


## Modules involved
- Custom applications
- CMDB

## Technologies used
- Custom tables
- Business Rules
- Scheduled jobs
- CMDB ownership
- ServiceNow Personal Developer Instance
- JavaScript
- Mermaid
- Git and GitHub
