# Data model: Access Request Approval Automation

| Table | Type | Fields |
|---|---|---|
| `sc_req_item` | Native | requested_for, approval, stage |
| `sysapproval_approver` | Native | approver, state, sysapproval |
| `u_business_application` | Custom | u_name (String, display), u_owner (Reference sys_user), u_active (True/False) |

## Relationships
```mermaid
erDiagram
  sc_req_item ||--o{ sysapproval_approver : "needs"
  sc_req_item ||--o{ sc_task : "fulfilled by"
  u_business_application ||--o{ sc_req_item : "requested in"
```

