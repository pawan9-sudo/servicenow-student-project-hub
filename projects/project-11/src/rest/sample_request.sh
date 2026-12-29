#!/usr/bin/env bash
# Run from your own computer. Credentials are read from environment variables.
# Usage: SN_INSTANCE=devXXXXX SN_TOKEN=... bash sample_request.sh
# Copy the exact resource path from your Scripted REST API record.
: "${SN_INSTANCE:?set SN_INSTANCE}"
: "${SN_TOKEN:?set SN_TOKEN}"
: "${SN_API_PATH:?set SN_API_PATH, e.g. /api/<namespace>/student_integration/incidents}"
curl -sS -X POST "https://${SN_INSTANCE}.service-now.com${SN_API_PATH}" \
  -H "Authorization: Bearer ${SN_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"external_id":"MON-1001","short_description":"Disk usage high on demo-db-01"}'
