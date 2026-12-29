# Functional requirements

## Requirements from the source project
1. Load CSV to a staging table
2. Coalesce on serial number
3. Skip rows without serial number or name
4. Normalise text
5. Report inserted, updated, ignored

## Limitations stated in the source
- Email matching takes the first user found
- Direct CMDB transforms skip IRE identification

## Out of scope unless you add a tested extension
- Licensed products named in the capability class
- External systems named as advanced or D-class work
- Any result that you have not observed in your own instance
