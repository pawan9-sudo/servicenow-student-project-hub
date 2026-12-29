# Functional requirements

## Requirements from the source project
1. POST creates one incident per external id
2. Validate input and return correct status codes
3. Require authentication and an integration role
4. Log outbound failures without exposing secrets

## Limitations stated in the source
- Two simultaneous identical requests could still create duplicates
- No retry queue in the MVP

## Out of scope unless you add a tested extension
- Licensed products named in the capability class
- External systems named as advanced or D-class work
- Any result that you have not observed in your own instance
