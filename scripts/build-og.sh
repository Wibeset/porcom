#!/bin/sh
# Renders the Open Graph covers (scripts/og.html) to assets/og-<lang>.png, 1200 × 630, with headless Chrome.
# Run after changing the design, the copy or the home screen capture:   scripts/build-og.sh
set -eu
cd "$(dirname "$0")/.."
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
for lang in en fr es; do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --allow-file-access-from-files --virtual-time-budget=3000 --window-size=1200,630 \
    --screenshot="assets/og-$lang.png" "file://$PWD/scripts/og.html?lang=$lang" 2>/dev/null
  echo "assets/og-$lang.png"
done
