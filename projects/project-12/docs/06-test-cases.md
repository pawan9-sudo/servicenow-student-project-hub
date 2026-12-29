# Test cases and expected results

Fill **Actual result** and **Pass/Fail** yourself after you run the test in your PDI. Empty cells mean the test has not been run.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Load and transform sample | 2 inserted, 1 ignored |  |  |
| TC02 | Positive | Run again with a changed name | Updated, not duplicated |  |  |
| TC03 | Negative | Row without serial | Ignored and logged |  |  |
| TC04 | Negative | Unknown email | Record saved, warning logged |  |  |

## How to record a result
1. Note the instance release.
2. Perform the steps exactly.
3. Write what the instance actually did.
4. If the result differs from the expected result, keep the failure and fix the configuration. Do not rewrite the expected result to match a failure.
