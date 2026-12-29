# Test cases: Data Import and Transformation Engine

Fill in the last two columns yourself.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Load and transform sample | 2 inserted, 1 ignored |  |  |
| TC02 | Positive | Run again with a changed name | Updated, not duplicated |  |  |
| TC03 | Negative | Row without serial | Ignored and logged |  |  |
| TC04 | Negative | Unknown email | Record saved, warning logged |  |  |
