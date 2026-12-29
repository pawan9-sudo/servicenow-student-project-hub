# Test cases: Duplicate Incident Detection

Fill in the last two columns yourself.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Enter similar text to an open ticket | Match listed |  |  |
| TC02 | Positive | Link child to parent_incident | Relationship saved |  |  |
| TC03 | Negative | Unrelated text | No message |  |  |
| TC04 | Negative | Fewer than 10 characters | No server call |  |  |
