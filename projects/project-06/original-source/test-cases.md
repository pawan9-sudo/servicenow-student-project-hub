# Test cases: Hardware Request Service Catalog

Fill in the last two columns yourself.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Order one laptop | Approval then task |  |  |
| TC02 | Positive | Order two monitors | Task without approval |  |  |
| TC03 | Negative | Enter quantity 9 | Field error and value cleared |  |  |
| TC04 | Negative | Submit without mandatory reason | Submit blocked |  |  |
