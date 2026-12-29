# Project 10: Hardware and Software Asset Management

The organisation must know who holds each device and whether software installs exceed entitlements.

> **Status:** example code, syntax-checked only. It has **not** been run or tested in a ServiceNow instance. Record your own results.

**MVP:** Hardware assets on native tables with warranty alerts; simple software entitlement table with compliance check.

**Capability class:** A (alm_asset, alm_hardware) + B (entitlement table). C: Hardware and Software Asset Management Pro are licensed.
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
3. Run one positive test: Assign asset and set In use.
4. Run one negative test: Set In use without owner.
5. Explain one script and one limitation.
