# Data model: Hardware Request Service Catalog

| Table | Type | Fields |
|---|---|---|
| `sc_cat_item` | Native | name, category, flow_designer_flow |
| `sc_req_item` | Native | quantity, stage |
| `sc_task` | Native | request_item, assignment_group |

## Relationships
```mermaid
erDiagram
  sc_cat_item ||--o{ sc_req_item : "ordered as"
  sc_request ||--o{ sc_req_item : "contains"
  sc_req_item ||--o{ sc_task : "fulfilled by"
```

