# Test cases and expected results

Fill **Actual result** and **Pass/Fail** yourself after you run the test in your PDI. Empty cells mean the test has not been run.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Normal change, critical CI, both plans | Score 40 |  |  |
| TC02 | Positive | Emergency, critical CI, no plans | Score 90 |  |  |
| TC03 | Negative | Authorize score 90 without backout plan | Blocked |  |  |
| TC04 | Negative | Change without CI | No error; CI points not added |  |  |

## How to record a result
1. Note the instance release.
2. Perform the steps exactly.
3. Write what the instance actually did.
4. If the result differs from the expected result, keep the failure and fix the configuration. Do not rewrite the expected result to match a failure.
