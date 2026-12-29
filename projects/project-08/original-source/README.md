# Project 08: Duplicate Incident Detection

One outage produces many similar tickets.

> **Status:** example code, syntax-checked only. It has **not** been run or tested in a ServiceNow instance. Record your own results.

**MVP:** Compare short descriptions of recent active incidents with token overlap and warn the agent.

**Capability class:** B (custom matching). C: Predictive Intelligence similarity is a licensed capability and not required.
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
3. Run one positive test: Enter similar text to an open ticket.
4. Run one negative test: Unrelated text.
5. Explain one script and one limitation.
