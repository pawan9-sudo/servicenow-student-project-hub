# Project descriptions

## Project 01: Enterprise ITSM Incident Management

An incident management solution on the standard ServiceNow Incident table that helps a service desk log, prioritise and resolve tickets consistently. Priority comes from the native impact and urgency lookup. Validation rules require a resolution code and at least 20 characters of resolution notes before an incident can be resolved, and agents see a warning when the caller is a VIP.

## Project 02: Automated Incident Assignment

An automated assignment engine that reduces manual triage by routing new incidents to the right team. Admins maintain rules that map each category to an assignment group, and the engine picks the active group member with the fewest open incidents. Existing group assignments are kept, and incidents with no matching rule stay unassigned and are logged.

## Project 03: SLA Monitoring and Escalation

An SLA monitoring and escalation solution that warns managers before resolution targets are missed. It defines resolution SLAs for P1 and P2 incidents and pauses them while an incident is On Hold. A scheduled job raises a single escalation event when 75 percent of the SLA time has passed, so the assignment group manager can be notified.

## Project 04: Employee Onboarding and Offboarding

An employee lifecycle solution that coordinates HR, IT and Facilities when someone joins or leaves. HR raises a request with the employee, request type, date and manager, and tasks are generated from templates for that type. The request can close only after all tasks are closed, and offboarding never deletes user records.

## Project 05: Access Request Approval Automation

A Service Catalog workflow that makes access to business applications approved and auditable. Employees choose an application and access level and give a justification. The manager approves first, followed by the application owner, before a fulfilment task is created. Requesters cannot approve their own requests, and a rejection stops fulfilment.

## Project 06: Hardware Request Service Catalog

A Service Catalog item that gives employees one place to request laptops and accessories. Users select the hardware type, a quantity from 1 to 5 and a reason, and a developer laptop option appears only for laptops. Laptop requests need manager approval, and approved requests move on to a fulfilment task.

## Project 07: Change Risk Assessment Engine

A change risk engine that gives change managers a consistent, explainable score from 0 to 100. The score considers change type, CI criticality, the test and backout plans, and recent failed changes on the same CI. The score and its reasons are stored in custom fields, and a high-risk change cannot move to Authorize without a backout plan.

## Project 08: Duplicate Incident Detection

A duplicate detection tool that helps agents spot similar tickets raised for the same outage. It compares the short descriptions of active incidents from the last 7 days using word overlap and shows up to 5 likely matches. The agent decides what to do, and no incident is closed or merged automatically.

## Project 09: CMDB and CI Relationship Management

A CMDB solution that shows which applications and services are affected when a server fails. It models server and application configuration items (CIs) and their relationships, and finds dependants up to three levels. It also helps avoid duplicate CIs and reports CIs that have no owner.

## Project 10: Hardware and Software Asset Management

An IT asset management solution that tracks who holds each device and whether software use stays within purchased entitlements. It records the assignment and state of hardware assets, requires an owner for assets in use, and lists warranties ending within 30 days. A compliance check flags software with more installations than purchased licences.

## Project 11: REST API Integration Framework

A REST integration framework that lets an external monitoring tool create ServiceNow incidents and lets ServiceNow send updates back. An authenticated inbound API validates input, returns suitable status codes and creates only one incident per external ID. Outbound calls go through a REST Message, and failures are logged without exposing secrets.

## Project 12: Data Import and Transformation Engine

A data import solution that loads computer records from a CSV file into ServiceNow using an Import Set and a Transform Map. It matches records on serial number to avoid duplicates, skips rows missing a serial number or name, and cleans up text values. The import reports how many rows were inserted, updated or ignored.

## Project 13: Role-Based Access Control and ACL Security

A role-based security model that keeps confidential case records visible only to the right people. Table and field ACLs let users see only the cases they opened or are assigned, restrict confidential notes to managers, and allow only admins to delete records. Roles are granted through groups, and access is checked against a documented test matrix.

## Project 14: Vulnerability Remediation Management

A custom vulnerability tracking solution that helps security teams fix findings before their deadlines. Due dates depend on severity, from 7 days for critical findings to 90 days for low ones, and each finding goes to the affected CI's support group. Closing a finding requires remediation notes, and overdue items are escalated once.

## Project 15: AI-Powered Incident Resolution Assistant

An assistant that helps service desk agents find how similar problems were solved. Its core version uses rule-based search to suggest up to three similar resolved incidents and three published knowledge articles that the user is allowed to read. An optional advanced extension can draft a suggestion with an external AI model after masking personal data, and a person reviews it before anything is saved.
