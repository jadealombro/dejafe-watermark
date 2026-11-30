#!/bin/sh
# Renders share/og-image.html to public/og-image.png (1200 x 630) with headless Chrome.
# The page loads fonts from vendor/, so it is served from the repo root:
#   python3 -m http.server 8809 --bind 127.0.0.1   (in another terminal, from the repo root)
#   sh share/render.sh
# Then run python3 build.py so the page links the new image's version.
set -e
cd "$(dirname "$0")/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT="${PORT:-8809}"
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
  --window-size=1200,630 --virtual-time-budget=4000 \
  --screenshot="$PWD/public/og-image.png" "http://localhost:$PORT/share/og-image.html" >/dev/null 2>&1
echo "Rendered public/og-image.png"
