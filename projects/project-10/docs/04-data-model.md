# Data model: Hardware and Software Asset Management

| Table | Type | Fields |
|---|---|---|
| `alm_hardware` | Native | asset_tag, serial_number, model, assigned_to, install_status, warranty_expiration |
| `u_software_entitlement` | Custom | u_product (String), u_purchased (Integer), u_installed (Integer), u_compliant (True/False) |

## Relationships
```mermaid
erDiagram
  cmdb_model ||--o{ alm_hardware : "model of"
  sys_user ||--o{ alm_hardware : "assigned"
  cmdb_ci ||--o| alm_hardware : "linked"
```

