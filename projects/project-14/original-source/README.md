# Project 14: Vulnerability Remediation Management

Security teams must fix vulnerabilities by severity deadlines.

> **Status:** example code, syntax-checked only. It has **not** been run or tested in a ServiceNow instance. Record your own results.

**MVP:** Custom findings table with due dates from severity, owner from the CI, and overdue escalation.

**Capability class:** B (custom learning model). C: Vulnerability Response (SecOps) is licensed. D: real findings come from an external scanner.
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
3. Run one positive test: Insert critical finding.
4. Run one negative test: Close without remediation.
5. Explain one script and one limitation.
