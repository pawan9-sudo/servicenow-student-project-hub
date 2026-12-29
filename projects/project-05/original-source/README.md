# Project 05: Access Request Approval Automation

Access to business applications must be approved and auditable.

> **Status:** example code, syntax-checked only. It has **not** been run or tested in a ServiceNow instance. Record your own results.

**MVP:** Service Catalog item with manager approval then application-owner approval, ending in a fulfilment task.

**Capability class:** A (Catalog, Flow Designer approvals) + B (validation). D: real provisioning needs Integration Hub or an external API.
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
3. Run one positive test: Request read access, both approve.
4. Run one negative test: Manager rejects.
5. Explain one script and one limitation.
