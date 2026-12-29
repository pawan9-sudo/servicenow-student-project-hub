# Interview questions and answers

These answers come from the source project materials. Practise explaining them in your own words, using what you observed in your instance.

**REQ, RITM and SCTASK?**  
Order header, requested item, fulfilment task.

**Where are approvals stored?**  
sysapproval_approver.

**Why Flow Designer?**  
Readable, reusable, with execution details for debugging.

**What is segregation of duties?**  
The requester must not approve their own access.

**Client validation enough?**  
No, sensitive rules also need server enforcement.

## Demonstration outline from the source README
1. State the business problem.
2. Show the data model.
3. Run one positive test: Request read access, both approve.
4. Run one negative test: Manager rejects.
5. Explain one script and one limitation.
