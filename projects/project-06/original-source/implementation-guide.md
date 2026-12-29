# Implementation guide: Hardware Request Service Catalog

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Service Catalog > Maintain Items: create `Hardware Request`
2. Variables: hardware_type (Select Box: laptop, monitor, keyboard), developer_spec (CheckBox), qty (Single Line Text), reason (Multi-line)
3. Catalog UI Policy: hardware_type is laptop shows developer_spec
4. Add client script, flow and Business Rule

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [validate_quantity.js](src/client-scripts/validate_quantity.js) | Catalog Client Script ; Item: Hardware Request ; Type: onChange ; Variable: qty |
| [enforce_quantity.js](src/business-rules/enforce_quantity.js) | Business Rule ; Table: sc_req_item ; When: before ; Insert ; Condition: Item is Hardware Request |

## Flow Designer
Trigger Service Catalog; Get Catalog Variables; If hardware_type is laptop then Ask For Approval (manager); Create Catalog Task assigned to the Hardware group.

## Security
Use User Criteria on the catalog item (Available For) to control who may order.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.
