# Implementation guide: Data Import and Transformation Engine

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. System Import Sets > Load Data: upload sample CSV, table u_imp_computer
2. Create Transform Map to cmdb_ci_computer
3. Field maps: u_name to name, u_serial_number to serial_number with Coalesce = true
4. Add the two transform scripts and run Transform
5. For production-style CMDB loads, prefer IRE (project 9); this direct map is for learning

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [transform_onBefore.js](src/scripts/transform_onBefore.js) | Transform Script ; When: onBefore |
| [transform_onAfter.js](src/scripts/transform_onAfter.js) | Transform Script ; When: onAfter ; Links the owner by email |

## Flow Designer
Optional: Scheduled Data Import for a recurring file source.

## Security
Only `admin` or `import_admin` may load and transform. Staging data may contain personal data; delete it after use.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.
