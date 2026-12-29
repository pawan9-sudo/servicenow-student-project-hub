# Requirements: REST API Integration Framework

## Business use case
An external monitoring tool creates incidents, and ServiceNow sends updates back.

## Functional requirements
1. POST creates one incident per external id
2. Validate input and return correct status codes
3. Require authentication and an integration role
4. Log outbound failures without exposing secrets

## Advanced extension
Start only after all MVP tests pass. Add one improvement that addresses a limitation below.

## Limitations
- Two simultaneous identical requests could still create duplicates
- No retry queue in the MVP
