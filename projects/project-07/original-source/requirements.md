# Requirements: Change Risk Assessment Engine

## Business use case
Change managers want a consistent, explainable risk score.

## Functional requirements
1. Calculate score when key fields change
2. Store score and reasons in custom fields
3. Do not overwrite the native Risk field
4. High score blocks moving to Authorize without a backout plan

## Advanced extension
Start only after all MVP tests pass. Add one improvement that addresses a limitation below.

## Limitations
- Weights are teaching assumptions, not an industry standard
- State model and close codes vary; verify values
