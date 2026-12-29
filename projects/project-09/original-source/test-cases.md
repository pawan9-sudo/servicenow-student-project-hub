# Test cases: CMDB and CI Relationship Management

Fill in the last two columns yourself.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Query dependants of the database server | Application and service listed with depth |  |  |
| TC02 | Positive | Run IRE load twice | One CI, updated not duplicated |  |  |
| TC03 | Negative | Query unknown CI | Message CI not found |  |  |
| TC04 | Negative | Create a circular relationship | Walk ends; no infinite loop |  |  |
