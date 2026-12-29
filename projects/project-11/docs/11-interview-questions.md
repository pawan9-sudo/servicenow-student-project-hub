# Interview questions and answers

These answers come from the source project materials. Practise explaining them in your own words, using what you observed in your instance.

**Idempotency?**  
Repeating a request has no extra effect.

**401 versus 403?**  
Not authenticated versus not allowed.

**OAuth 2.0 grant for machine to machine?**  
Client credentials, where the release supports and enables it.

**Table API versus Scripted REST?**  
Generic CRUD versus a controlled contract.

**What is a MID Server?**  
Relays connections to systems inside a private network.

## Demonstration outline from the source README
1. State the business problem.
2. Show the data model.
3. Run one positive test: POST new external id.
4. Run one negative test: Omit short_description.
5. Explain one script and one limitation.
