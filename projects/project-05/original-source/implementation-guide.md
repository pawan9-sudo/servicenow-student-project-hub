# Implementation guide: Access Request Approval Automation

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create table `u_business_application`
2. Create catalog item `Application Access` with variables application (Reference), access_level (Select: read, write, admin), justification (Multi-line)
3. Add the catalog client script
4. Build the flow and set it as the item's process
5. Add the self-approval Business Rule

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [justification_required.js](src/client-scripts/justification_required.js) | Catalog Client Script ; Catalog Item: Application Access ; Type: onSubmit ; UI Type: All |
| [block_self_approval.js](src/business-rules/block_self_approval.js) | Business Rule ; Table: sysapproval_approver ; When: before ; Update ; Condition: State changes to Approved ; Note: also applies to other request types |

## Flow Designer
Trigger: Service Catalog. 1) Get Catalog Variables. 2) Ask For Approval: requested_for.manager. 3) If rejected, Update Record stage and End. 4) Ask For Approval: application.u_owner. 5) If approved, Create Catalog Task for the fulfilment group and wait. Test with a requester who has a manager set.

## Security
u_business_application: read for all authenticated users (`snc_internal`), write for `admin`.

## Integration
Advanced stage only: after approval, call a provisioning API with RESTMessageV2 (see project 11).

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.
