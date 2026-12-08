#!/usr/bin/env bash
# Validate an OpenAI-compatible endpoint: models -> chat -> streaming.
# Usage: ./check.sh <base_url> <api_key> [model]
set -u
BASE="${1:-}"; KEY="${2:-}"; MODEL="${3:-}"
if [ -z "$BASE" ] || [ -z "$KEY" ]; then
  echo "usage: $0 <base_url> <api_key> [model]" >&2; exit 2
fi
BASE="${BASE%/}"

echo "== 1/3 list models =="
curl -sS "$BASE/models" -H "Authorization: Bearer $KEY" -o /tmp/_models.json -w "HTTP %{http_code}\n"
head -c 300 /tmp/_models.json; echo

[ -z "$MODEL" ] && { echo "(no model given, skip chat tests)"; exit 0; }

echo "== 2/3 chat completion =="
curl -sS "$BASE/chat/completions" \
  -H "Authorization: Bearer $KEY" -H "Content-Type: application/json" \
  -d "{\"model\":\"$MODEL\",\"max_tokens\":16,\"messages\":[{\"role\":\"user\",\"content\":\"ping\"}]}" \
  -w "\nHTTP %{http_code}\n" | head -c 600
echo

echo "== 3/3 streaming =="
curl -sS -N "$BASE/chat/completions" \
  -H "Authorization: Bearer $KEY" -H "Content-Type: application/json" \
  -d "{\"model\":\"$MODEL\",\"max_tokens\":16,\"stream\":true,\"messages\":[{\"role\":\"user\",\"content\":\"ping\"}]}" \
  | head -c 400
echo
