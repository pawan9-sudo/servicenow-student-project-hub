# Implementation guide: Hardware and Software Asset Management

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create a hardware model and model category
2. Create assets through Asset > Portfolios > Hardware Assets
3. Create u_software_entitlement
4. Add the Business Rules and scheduled job; register event `asset.warranty.expiring`

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [require_owner.js](src/business-rules/require_owner.js) | Business Rule ; Table: alm_hardware ; When: before ; Insert, Update ; Condition: State is In use (install_status = 1) |
| [check_compliance.js](src/business-rules/check_compliance.js) | Business Rule ; Table: u_software_entitlement ; When: before ; Insert, Update |
| [warranty_job.js](src/scripts/warranty_job.js) | Scheduled Script Execution ; Daily |

## Flow Designer
Optional flow: on offboarding task (project 4), look up assets assigned to the employee and create a recovery task.

## Security
Use native `asset` role for assets. u_software_entitlement: read and write for `asset`.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.
