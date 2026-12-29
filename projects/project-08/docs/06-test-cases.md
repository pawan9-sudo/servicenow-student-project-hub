# Test cases and expected results

Fill **Actual result** and **Pass/Fail** yourself after you run the test in your PDI. Empty cells mean the test has not been run.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Enter similar text to an open ticket | Match listed |  |  |
| TC02 | Positive | Link child to parent_incident | Relationship saved |  |  |
| TC03 | Negative | Unrelated text | No message |  |  |
| TC04 | Negative | Fewer than 10 characters | No server call |  |  |

## How to record a result
1. Note the instance release.
2. Perform the steps exactly.
3. Write what the instance actually did.
4. If the result differs from the expected result, keep the failure and fix the configuration. Do not rewrite the expected result to match a failure.
