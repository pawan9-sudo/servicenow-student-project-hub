# Interview questions and answers

These answers come from the source project materials. Practise explaining them in your own words, using what you observed in your instance.

**Change types?**  
Standard, normal, emergency.

**Why keep reasons?**  
Scores must be explainable and auditable.

**What does CAB do?**  
Reviews and advises on higher-risk changes.

**Why not overwrite native risk?**  
Avoids conflicting with native risk calculation.

**What is dot-walking?**  
Reading fields through a reference.

## Demonstration outline from the source README
1. State the business problem.
2. Show the data model.
3. Run one positive test: Normal change, critical CI, both plans.
4. Run one negative test: Authorize score 90 without backout plan.
5. Explain one script and one limitation.
