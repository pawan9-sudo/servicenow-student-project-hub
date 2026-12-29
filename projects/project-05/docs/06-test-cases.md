# Test cases and expected results

Fill **Actual result** and **Pass/Fail** yourself after you run the test in your PDI. Empty cells mean the test has not been run.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Request read access, both approve | Catalog task created |  |  |
| TC02 | Positive | Admin access with full justification | Submits |  |  |
| TC03 | Negative | Manager rejects | No task; request rejected |  |  |
| TC04 | Negative | Admin access with short justification | Submit blocked |  |  |
| TC05 | Negative | Requester tries to approve own request | Update aborted |  |  |

## How to record a result
1. Note the instance release.
2. Perform the steps exactly.
3. Write what the instance actually did.
4. If the result differs from the expected result, keep the failure and fix the configuration. Do not rewrite the expected result to match a failure.
