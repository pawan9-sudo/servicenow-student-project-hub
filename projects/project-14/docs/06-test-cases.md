# Test cases and expected results

Fill **Actual result** and **Pass/Fail** yourself after you run the test in your PDI. Empty cells mean the test has not been run.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Insert critical finding | Due in 7 days, group from CI |  |  |
| TC02 | Positive | Run job on overdue item | One event, flag true |  |  |
| TC03 | Negative | Close without remediation | Blocked |  |  |
| TC04 | Negative | Run job again | No second event |  |  |

## How to record a result
1. Note the instance release.
2. Perform the steps exactly.
3. Write what the instance actually did.
4. If the result differs from the expected result, keep the failure and fix the configuration. Do not rewrite the expected result to match a failure.
