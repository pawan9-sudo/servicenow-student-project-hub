# Implementation guide: Duplicate Incident Detection

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create the Script Includes (matcher first, then Ajax wrapper)
2. Create the onChange client script on short_description

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [DuplicateMatcher.js](src/script-includes/DuplicateMatcher.js) | Script Include ; Name: DuplicateMatcher |
| [DuplicateIncidentAjax.js](src/script-includes/DuplicateIncidentAjax.js) | Script Include ; Name: DuplicateIncidentAjax ; Client callable: true |
| [show_duplicates.js](src/client-scripts/show_duplicates.js) | Client Script ; Table: incident ; Type: onChange ; Field: short_description |

## Flow Designer
Not needed for the MVP.

## Security
The Ajax class uses GlideRecordSecure so users only see incidents they may read.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.
