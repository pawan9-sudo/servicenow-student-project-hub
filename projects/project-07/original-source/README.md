# Project 07: Change Risk Assessment Engine

Change managers want a consistent, explainable risk score.

> **Status:** example code, syntax-checked only. It has **not** been run or tested in a ServiceNow instance. Record your own results.

**MVP:** Score 0-100 from change type, CI criticality, test plan, backout plan and recent failed changes on the same CI.

**Capability class:** A (Change Management has native Risk Assessment and risk conditions) + B (custom score kept separately).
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
3. Run one positive test: Normal change, critical CI, both plans.
4. Run one negative test: Authorize score 90 without backout plan.
5. Explain one script and one limitation.
