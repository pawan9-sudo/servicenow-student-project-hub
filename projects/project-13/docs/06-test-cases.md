# Test cases and expected results

Fill **Actual result** and **Pass/Fail** yourself after you run the test in your PDI. Empty cells mean the test has not been run.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Case user opens own case | Visible, notes hidden |  |  |
| TC02 | Positive | Manager opens any case | Visible with notes |  |  |
| TC03 | Negative | Case user opens another case by URL | Denied |  |  |
| TC04 | Negative | User without role queries Table API | No data |  |  |
| TC05 | Negative | Case user tries delete | Not offered / denied |  |  |

## How to record a result
1. Note the instance release.
2. Perform the steps exactly.
3. Write what the instance actually did.
4. If the result differs from the expected result, keep the failure and fix the configuration. Do not rewrite the expected result to match a failure.
