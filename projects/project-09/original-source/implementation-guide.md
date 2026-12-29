# Implementation guide: CMDB and CI Relationship Management

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create CIs from sample data
2. Add relationships with type `Depends on::Used by` (parent depends on child)
3. Create the Script Include; run the test script in Scripts - Background on a PDI only
4. Advanced: load CIs through the Identification and Reconciliation Engine

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [CIImpact.js](src/script-includes/CIImpact.js) | Script Include ; Name: CIImpact |
| [test_impact.js](src/scripts/test_impact.js) | Scripts - Background (PDI only). Replace the CI name with yours. |
| [ire_load.js](src/scripts/ire_load.js) | Advanced, Scripts - Background. Verify the discovery source value exists on your instance. |

## Flow Designer
Not needed for the MVP.

## Security
Keep native CMDB roles (for example `itil` to read). Restrict relationship edits to CMDB administrators.

## Integration
Advanced stage: import CI data using project 12, then pass it to IRE rather than inserting directly.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.
