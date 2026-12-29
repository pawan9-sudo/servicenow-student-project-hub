# Test cases: Role-Based Access Control and ACL Security

Fill in the last two columns yourself.

| ID | Type | Steps | Expected result | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC01 | Positive | Case user opens own case | Visible, notes hidden |  |  |
| TC02 | Positive | Manager opens any case | Visible with notes |  |  |
| TC03 | Negative | Case user opens another case by URL | Denied |  |  |
| TC04 | Negative | User without role queries Table API | No data |  |  |
| TC05 | Negative | Case user tries delete | Not offered / denied |  |  |
