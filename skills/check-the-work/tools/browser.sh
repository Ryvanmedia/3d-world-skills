#!/usr/bin/env bash
# Starts your built app and one headless browser that stays open, and stops both. Usage: browser.sh start | stop
#
# Settings (environment variables):
#   SERVE_CMD  command that serves your BUILT app, run from the project folder
#              (default: "npx vite preview --host 127.0.0.1 --port 5173 --strictPort")
#   SITE_URL   where that command answers (default: http://127.0.0.1:5173/)
#   CDP_PORT   browser debugging port (default: 9333)
#   CHROME     path to Chromium (default: the one Playwright installed)
#   PROJECT    project folder (default: the current folder)
D="${TMPDIR:-/tmp}/scene-check"; mkdir -p "$D"
SERVE_CMD="${SERVE_CMD:-npx vite preview --host 127.0.0.1 --port 5173 --strictPort}"
SITE_URL="${SITE_URL:-http://127.0.0.1:5173/}"
CDP_PORT="${CDP_PORT:-9333}"
cd "${PROJECT:-.}" || exit 1
stop() { for f in site chrome; do [ -f "$D/$f.pid" ] && kill "$(cat "$D/$f.pid")" 2>/dev/null; rm -f "$D/$f.pid"; done; }
case "$1" in
  stop) stop ;;
  start)
    stop; sleep 0.5
    # An older copy of the app on this port would answer instead, with files that are gone since the last build.
    curl -s -o /dev/null "$SITE_URL" && { echo "Something else already answers at $SITE_URL. Stop it first."; exit 1; }
    nohup bash -c "$SERVE_CMD" > "$D/site.log" 2>&1 & echo $! > "$D/site.pid"
    CHROME="${CHROME:-$(node -e "console.log(require('playwright').chromium.executablePath())" 2>/dev/null)}"
    [ -x "$CHROME" ] || { echo "No Chromium found. Run: npx playwright install chromium, or set CHROME"; stop; exit 1; }
    # swiftshader lets it draw without a graphics card. Slow, but every picture is the same on every machine.
    nohup "$CHROME" --headless=new --no-sandbox --remote-debugging-port="$CDP_PORT" --user-data-dir="$D/profile" \
      --use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist --window-size=960,540 about:blank \
      > "$D/chrome.log" 2>&1 & echo $! > "$D/chrome.pid"
    for _ in $(seq 80); do
      curl -sf -o /dev/null "$SITE_URL" && curl -sf -o /dev/null "http://127.0.0.1:$CDP_PORT/json/version" && { echo ready; exit 0; }
      sleep 0.25
    done
    echo "did not start, see $D"; exit 1 ;;
  *) echo "browser.sh start | stop"; exit 1 ;;
esac
