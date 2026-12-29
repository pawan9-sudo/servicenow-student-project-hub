# Requirements: Data Import and Transformation Engine

## Business use case
User and asset data arrives as spreadsheets with errors.

## Functional requirements
1. Load CSV to a staging table
2. Coalesce on serial number
3. Skip rows without serial number or name
4. Normalise text
5. Report inserted, updated, ignored

## Advanced extension
Start only after all MVP tests pass. Add one improvement that addresses a limitation below.

## Limitations
- Email matching takes the first user found
- Direct CMDB transforms skip IRE identification
