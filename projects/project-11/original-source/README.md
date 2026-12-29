# Project 11: REST API Integration Framework

An external monitoring tool creates incidents, and ServiceNow sends updates back.

> **Status:** example code, syntax-checked only. It has **not** been run or tested in a ServiceNow instance. Record your own results.

**MVP:** Scripted REST API (inbound) with idempotency, and an outbound REST Message with logging.

**Capability class:** A (Table API, REST Message, OAuth) + B (Scripted REST). C: Integration Hub spokes may need a subscription. D: needs an external endpoint.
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
3. Run one positive test: POST new external id.
4. Run one negative test: Omit short_description.
5. Explain one script and one limitation.
