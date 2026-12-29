# Project 13: Role-Based Access Control and ACL Security

Confidential case records must be visible only to the right people.

> **Status:** example code, syntax-checked only. It has **not** been run or tested in a ServiceNow instance. Record your own results.

**MVP:** A custom confidential case table with table and field ACLs and a documented test matrix.

**Capability class:** A (roles, groups, ACLs) + B (table and rules).
(A native, B custom, C licensed, D external. See [the legend](../../docs/common-setup.md).)

## Documents
| File | Content |
|---|---|
| [requirements.md](requirements.md) | Requirements and limitations |
| [architecture.md](architecture.md) | Diagrams |
| [data-model.md](data-model.md) | Tables, fields, relationships |
| [implementation-guide.md](implementation-guide.md) | Build steps and security |
| [test-cases.md](test-cases.md) | Positive and negative tests |
| [interview-questions.md](interview-questions.md) | Practice questions |
| [resume-bullets.md](resume-bullets.md) | Example bullets |
| [screenshots/](screenshots/README.md) | Evidence checklist |

## Demonstration (5 minutes)
1. State the business problem.
2. Show the data model.
3. Run one positive test: Case user opens own case.
4. Run one negative test: Case user opens another case by URL.
5. Explain one script and one limitation.
