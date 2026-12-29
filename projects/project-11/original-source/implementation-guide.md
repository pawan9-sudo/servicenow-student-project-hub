# Implementation guide: REST API Integration Framework

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. System Web Services > Scripted REST APIs: create API `student_integration`, resource POST `/incidents` with the script; keep Requires authentication checked
2. Create a REST API ACL requiring role `u_integration` and apply it to the resource
3. Create table u_integration_log
4. System Web Services > Outbound > REST Message `Partner API`, HTTP method `post_update` with variable ${body}
5. For OAuth: System OAuth > Application Registry; then set the REST Message authentication to OAuth 2.0 with that profile

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [post_incident.js](src/rest/post_incident.js) | Scripted REST Resource ; POST /incidents |
| [PartnerClient.js](src/script-includes/PartnerClient.js) | Script Include ; Name: PartnerClient |
| [sample_request.sh](src/rest/sample_request.sh) | Run from your own computer. Credentials are read from environment variables. |

## Flow Designer
Optional flow or async Business Rule triggers the outbound call when correlation_id is set and state changes.

## Security
Integration user: role `u_integration` plus the minimum needed to create incidents. Enable Web service access only. Never use admin.

## Integration
Inbound: OAuth 2.0 (preferred) or basic authentication for PDI learning. Outbound: REST Message with stored credentials; secrets stay in ServiceNow records, never in code or Git. For a free test endpoint use a mock service you control.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.
