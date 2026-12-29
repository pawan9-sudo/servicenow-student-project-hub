# Interview questions and answers

These answers come from the source project materials. Practise explaining them in your own words, using what you observed in your instance.

**Coalesce?**  
Field used to match existing records.

**onBefore versus onAfter?**  
Per row before or after the target is written.

**Why a staging table?**  
Isolates and audits raw data.

**What is the risk of coalescing on name?**  
Names are not unique.

**How to check results?**  
Import set rows and transform history.

## Demonstration outline from the source README
1. State the business problem.
2. Show the data model.
3. Run one positive test: Load and transform sample.
4. Run one negative test: Row without serial.
5. Explain one script and one limitation.
