#!/bin/bash
# Creates a clean public drop zip of the current assets + key docs.
# Usage: ./scripts/package-drop.sh [drop-name]

set -e
DROP_NAME=${1:-orblings-drop-$(date +%Y%m%d)}
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/${DROP_NAME}.zip"

echo "Packaging $DROP_NAME ..."

cd "$ROOT"
zip -r "$OUT" \
  README.md \
  docs/concept.md \
  docs/lore.md \
  docs/visual-style-guide.md \
  docs/strategy.md \
  prompts/ \
  assets/ \
  -x "*.DS_Store" -x "*__pycache__*" -x "assets/placeholders/*"

echo "Created: $OUT"
echo "Ready for handoff or public release."
