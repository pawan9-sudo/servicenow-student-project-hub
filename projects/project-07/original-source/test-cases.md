# Test cases: Change Risk Assessment Engine

Fill in the last two columns yourself.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Normal change, critical CI, both plans | Score 40 |  |  |
| TC02 | Positive | Emergency, critical CI, no plans | Score 90 |  |  |
| TC03 | Negative | Authorize score 90 without backout plan | Blocked |  |  |
| TC04 | Negative | Change without CI | No error; CI points not added |  |  |
