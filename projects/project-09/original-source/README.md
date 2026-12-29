# Project 09: CMDB and CI Relationship Management

Teams need to know which business services fail when a server fails.

> **Status:** example code, syntax-checked only. It has **not** been run or tested in a ServiceNow instance. Record your own results.

**MVP:** Create server and application CIs, relate them, and list upstream dependants of a CI.

**Capability class:** A (CMDB, Dependency Views, IRE) + B (impact walk). C: Discovery and Service Mapping are licensed ITOM products.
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
3. Run one positive test: Query dependants of the database server.
4. Run one negative test: Query unknown CI.
5. Explain one script and one limitation.
