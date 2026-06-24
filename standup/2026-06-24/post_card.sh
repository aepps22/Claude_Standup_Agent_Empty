#!/usr/bin/env bash
# Post the June 24 standup card to the Teams Power Automate webhook.
# Run manually if the scheduled agent's POST was blocked by egress policy.
#
# Usage: bash standup/2026-06-24/post_card.sh

set -euo pipefail

WEBHOOK_URL="https://defaultabb4cdb71b7e483ea1437ebfd1184b.9e.environment.api.powerplatform.com:443/powerautomate/automations/direct/workflows/93c7f8ccae5d497ab5c3d46e60a0cc7f/triggers/manual/paths/invoke?api-version=1&sp=%2Ftriggers%2Fmanual%2Frun&sv=1.0&sig=dtqnNdgNURO7QfQCSpybYJEq3HqvLCSpGKxk0Cxu6bw"
PAYLOAD_FILE="$(dirname "$0")/card_payload.json"

echo "Posting standup card to Teams..."
HTTP_STATUS=$(curl -s -o /dev/null -w "%{http_code}" \
  -X POST \
  -H "Content-Type: application/json" \
  --data-binary "@${PAYLOAD_FILE}" \
  "${WEBHOOK_URL}")

echo "HTTP status: ${HTTP_STATUS}"
if [[ "${HTTP_STATUS}" == 2* ]]; then
  echo "SUCCESS: card posted to Teams."
else
  echo "ERROR: unexpected HTTP status ${HTTP_STATUS}"
  exit 1
fi
