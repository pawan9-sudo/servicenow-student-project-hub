# Requirements: Duplicate Incident Detection

## Business use case
One outage produces many similar tickets.

## Functional requirements
1. Check incidents from the last 7 days
2. Suggest matches scoring 0.5 or more
3. Never close or merge automatically
4. Show at most 5 matches

## Advanced extension
Start only after all MVP tests pass. Add one improvement that addresses a limitation below.

## Limitations
- Word overlap misses synonyms
- Only the latest 200 candidates are checked
