#!/usr/bin/env bash
# Environment check. Usage: ./check.sh          -> tools + one model call (Chat Completions)
#                           ./check.sh --codex  -> also checks Codex (Responses API)
set -uo pipefail

REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
if [ -f "$REPO_DIR/.env" ]; then set -a; . "$REPO_DIR/.env"; set +a; fi

for tool in git curl rg jq python3 node codex; do
  command -v "$tool" >/dev/null 2>&1 || { echo "missing tool: $tool"; exit 1; }
done

if [ -z "${AZURE_OPENAI_API_KEY:-}" ]; then
  echo "environment ready, key missing"
  exit 1
fi

# Accept the endpoint with or without a trailing /openai/v1 (the infra outputs include it).
ENDPOINT="$(echo "${AZURE_OPENAI_ENDPOINT:-}" | tr -d '[:space:]')"
ENDPOINT="${ENDPOINT%/}"; ENDPOINT="${ENDPOINT%/openai/v1}"; ENDPOINT="${ENDPOINT%/}"
BODY=$(jq -n --arg model "$AZURE_OPENAI_DEPLOYMENT" '{
  model: $model,
  reasoning_effort: "none",
  messages: [{role: "user", content: "Reply with the word OK."}],
  tools: [{type: "function", function: {
    name: "get_secret", description: "Gets the magical secret value",
    parameters: {type: "object", properties: {}}}}]
}')

RESPONSE=$(curl -sS --max-time 30 -w '\n%{http_code}' \
  "$ENDPOINT/openai/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d "$BODY" 2>&1)
STATUS=$(tail -n1 <<<"$RESPONSE")
PAYLOAD=$(sed '$d' <<<"$RESPONSE")

if [ "$STATUS" != "200" ]; then
  MESSAGE=$(jq -r '.error.message // empty' <<<"$PAYLOAD" 2>/dev/null | head -n1)
  echo "model call failed: HTTP $STATUS"
  echo "${MESSAGE:-$(head -n1 <<<"$PAYLOAD")}"
  exit 1
fi
echo "environment OK"

if [ "${1:-}" = "--codex" ]; then
  OUT=$(cd "$REPO_DIR" && timeout 60 codex exec --skip-git-repo-check "Reply with only the word OK" 2>&1)
  if grep -q "OK" <<<"$OUT"; then
    echo "codex OK"
  else
    echo "codex failed"
    tail -n1 <<<"$OUT"
    exit 1
  fi
fi
