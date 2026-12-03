#!/bin/sh
# Re-render screenshots/chatgpt-cleaner.png: runs the real console script
# against mockserver.py in headless Chromium (412x500 @2x = 824x1000).
# Titles are made up and kept neutral; edit them in mockserver.py.
# Copy the result to baldwinsung/baldwinsung images/chatgpt-cleaner.png too.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/../.." && pwd)
work=$(mktemp -d)
trap 'kill "$pid" 2>/dev/null || true; rm -rf "$work"' EXIT
cp "$repo/browser/chatgpt-cleaner.console.js" "$work/cleaner.js"
cp "$here/index.html" "$work/index.html"
python3 -I "$here/mockserver.py" "$work" & pid=$!
for _ in 1 2 3 4 5 6 7 8 9 10; do
  curl -s --noproxy '*' -o /dev/null http://127.0.0.1:8765/ && break
  sleep 0.5
done
chromium --headless --no-sandbox --disable-gpu --hide-scrollbars --no-proxy-server \
  --force-device-scale-factor=2 --window-size=412,500 --virtual-time-budget=3000 \
  --screenshot="$repo/screenshots/chatgpt-cleaner.png" http://127.0.0.1:8765/index.html
