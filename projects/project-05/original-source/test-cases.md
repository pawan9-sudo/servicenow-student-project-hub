# Test cases: Access Request Approval Automation

Fill in the last two columns yourself.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Request read access, both approve | Catalog task created |  |  |
| TC02 | Positive | Admin access with full justification | Submits |  |  |
| TC03 | Negative | Manager rejects | No task; request rejected |  |  |
| TC04 | Negative | Admin access with short justification | Submit blocked |  |  |
| TC05 | Negative | Requester tries to approve own request | Update aborted |  |  |
