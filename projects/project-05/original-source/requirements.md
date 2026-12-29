# Requirements: Access Request Approval Automation

## Business use case
Access to business applications must be approved and auditable.

## Functional requirements
1. Requester selects application, access level and justification
2. Manager approves first, then application owner
3. Requester cannot approve their own request
4. Rejection stops fulfilment

## Advanced extension
Start only after all MVP tests pass. Add one improvement that addresses a limitation below.

## Limitations
- No automatic revocation or expiry
- A requester without a manager needs a fallback approver branch
