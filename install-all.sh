#!/usr/bin/env bash
# Installs every pack listed in .claude-plugin/marketplace.json.
set -uo pipefail
cd "$(dirname "$0")" || exit 1
kit=claude-starter-kit
packs=$(python3 -c 'import json; print(*[p["name"] for p in json.load(open(".claude-plugin/marketplace.json"))["plugins"]])') || exit 1
claude plugin marketplace add "${KIT_SOURCE:-yuvi-atre/$kit}" </dev/null || exit 1
failed=""
for p in $packs; do
  claude plugin install "$p@$kit" </dev/null || failed="$failed $p"
done
if [ -n "$failed" ]; then echo "Failed:$failed"; exit 1; fi
echo "All packs installed. Restart Claude Code."
