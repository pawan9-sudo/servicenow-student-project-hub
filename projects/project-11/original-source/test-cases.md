# Test cases: REST API Integration Framework

Fill in the last two columns yourself.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | POST new external id | 201 and incident number |  |  |
| TC02 | Positive | POST same id again | 200, created false, no duplicate |  |  |
| TC03 | Negative | Omit short_description | 400 |  |  |
| TC04 | Negative | No credentials | 401 |  |  |
| TC05 | Negative | Outbound endpoint returns 500 | Log row, returns false |  |  |
