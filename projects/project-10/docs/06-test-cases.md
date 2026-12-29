# Test cases and expected results

Fill **Actual result** and **Pass/Fail** yourself after you run the test in your PDI. Empty cells mean the test has not been run.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Assign asset and set In use | Saved |  |  |
| TC02 | Positive | Installed 7, purchased 5 | u_compliant false |  |  |
| TC03 | Negative | Set In use without owner | Blocked |  |  |
| TC04 | Negative | Warranty 90 days away | No event |  |  |

## How to record a result
1. Note the instance release.
2. Perform the steps exactly.
3. Write what the instance actually did.
4. If the result differs from the expected result, keep the failure and fix the configuration. Do not rewrite the expected result to match a failure.
