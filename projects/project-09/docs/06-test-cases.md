# Test cases and expected results

Fill **Actual result** and **Pass/Fail** yourself after you run the test in your PDI. Empty cells mean the test has not been run.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Query dependants of the database server | Application and service listed with depth |  |  |
| TC02 | Positive | Run IRE load twice | One CI, updated not duplicated |  |  |
| TC03 | Negative | Query unknown CI | Message CI not found |  |  |
| TC04 | Negative | Create a circular relationship | Walk ends; no infinite loop |  |  |

## How to record a result
1. Note the instance release.
2. Perform the steps exactly.
3. Write what the instance actually did.
4. If the result differs from the expected result, keep the failure and fix the configuration. Do not rewrite the expected result to match a failure.
