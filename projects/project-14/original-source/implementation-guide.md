# Implementation guide: Vulnerability Remediation Management

Do the [common setup](../../docs/common-setup.md) first.

## Steps
1. Create u_vuln_finding extending Task
2. Set Support group on test CIs
3. Create the Business Rules and daily job
4. Register event `vuln.finding.overdue`
5. Use fictitious CVE ids such as CVE-0000-0001 in sample data

## Components: where to create them
| File | Where and when it runs |
|---|---|
| [set_due_and_group.js](src/business-rules/set_due_and_group.js) | Business Rule ; Table: u_vuln_finding ; When: before ; Insert |
| [require_evidence.js](src/business-rules/require_evidence.js) | Business Rule ; Table: u_vuln_finding ; When: before ; Update ; Condition: State changes to 3 (Closed Complete) |
| [overdue_job.js](src/scripts/overdue_job.js) | Scheduled Script Execution ; Daily |

## Flow Designer
Optional: flow requests risk-acceptance approval from a security manager instead of remediation.

## Security
Create role `u_vuln_analyst`; restrict read and write to it and the assigned group. Vulnerability data is sensitive.

## Integration
Advanced: receive scanner results through the Scripted REST pattern in project 11.

## Error handling
Read messages shown on the form, then System Logs > System Log > All. Use Script Debugger for server scripts and the browser console for client scripts.
