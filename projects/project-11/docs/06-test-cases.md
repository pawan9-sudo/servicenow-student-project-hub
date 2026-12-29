# Test cases and expected results

Fill **Actual result** and **Pass/Fail** yourself after you run the test in your PDI. Empty cells mean the test has not been run.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | POST new external id | 201 and incident number |  |  |
| TC02 | Positive | POST same id again | 200, created false, no duplicate |  |  |
| TC03 | Negative | Omit short_description | 400 |  |  |
| TC04 | Negative | No credentials | 401 |  |  |
| TC05 | Negative | Outbound endpoint returns 500 | Log row, returns false |  |  |

## How to record a result
1. Note the instance release.
2. Perform the steps exactly.
3. Write what the instance actually did.
4. If the result differs from the expected result, keep the failure and fix the configuration. Do not rewrite the expected result to match a failure.
