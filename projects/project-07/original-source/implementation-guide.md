# Implementation guide: Change Risk Assessment Engine

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Add fields u_risk_score and u_risk_reasons to change_request
2. Add a True/False field u_critical to cmdb_ci for the MVP
3. Create the Script Include and two Business Rules

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [ChangeRiskCalculator.js](src/script-includes/ChangeRiskCalculator.js) | Script Include ; Name: ChangeRiskCalculator |
| [calculate_risk.js](src/business-rules/calculate_risk.js) | Business Rule ; Table: change_request ; When: before ; Insert, Update ; Order: 100 |
| [gate_authorize.js](src/business-rules/gate_authorize.js) | Business Rule ; Table: change_request ; When: before ; Update ; Order: 200 ; Condition: State changes to Authorize (check the state value on your instance) |

## Flow Designer
Optional flow: when u_risk_score >= 70, send an approval request to a CAB group.

## Security
Make u_risk_score and u_risk_reasons read-only for users with a field-level write ACL limited to `admin`; Business Rules are not blocked by ACLs.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.
