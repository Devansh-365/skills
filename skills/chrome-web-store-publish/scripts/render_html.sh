#!/usr/bin/env bash
# Render an HTML page (or one section of it, chosen by #hash) to a PNG of an exact size.
#
# Usage:
#   render_html.sh <file.html[#hash] | URL> <width> <height> <out.png> [--transparent]
#
# Renders at 2x with headless Chrome for sharp text, then downscales to <width>x<height>.
# Without --transparent the page is rendered on white, so the PNG fits the store's no-alpha
# rule for screenshots and promo tiles. Use --transparent only for the store icon.
# Needs Google Chrome (or Chromium), plus sips (macOS) or ImageMagick for the resize.
# Set CHROME=/path/to/chrome to override the browser it finds.
set -euo pipefail

if [ $# -lt 4 ]; then
  sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'
  exit 2
fi
SRC=$1 W=$2 H=$3 OUT=$4 MODE=${5:-}

find_chrome() {
  if [ -n "${CHROME:-}" ]; then echo "$CHROME"; return; fi
  for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
           "/Applications/Chromium.app/Contents/MacOS/Chromium" \
           google-chrome google-chrome-stable chromium chromium-browser; do
    if [ -x "$c" ] || command -v "$c" >/dev/null 2>&1; then echo "$c"; return; fi
  done
  echo "Chrome not found. Set CHROME=/path/to/chrome." >&2
  exit 1
}

case "$SRC" in
  http://*|https://*|file://*) URL=$SRC ;;
  *) FILE=${SRC%%#*}; HASH=""; [ "$FILE" != "$SRC" ] && HASH="#${SRC#*#}"
     URL="file://$(cd "$(dirname "$FILE")" && pwd)/$(basename "$FILE")$HASH" ;;
esac

BG=ffffffff
[ "$MODE" = "--transparent" ] && BG=00000000
PROFILE=$(mktemp -d)
BIG="$OUT.2x.png"
trap 'rm -rf "$PROFILE" "$BIG"' EXIT

"$(find_chrome)" --headless=new --disable-gpu --hide-scrollbars --no-first-run \
  --user-data-dir="$PROFILE" --force-device-scale-factor=2 --virtual-time-budget=6000 \
  --default-background-color=$BG --window-size="$W,$H" --screenshot="$BIG" "$URL" 2>/dev/null

if [ ! -s "$BIG" ]; then
  echo "Chrome didn't produce a screenshot for $URL" >&2
  exit 1
fi

if command -v magick >/dev/null 2>&1; then
  if [ "$MODE" = "--transparent" ]; then
    magick "$BIG" -resize "${W}x${H}!" "$OUT"
  else
    magick "$BIG" -resize "${W}x${H}!" -background white -alpha remove -alpha off "$OUT"
  fi
elif command -v sips >/dev/null 2>&1; then
  sips -z "$H" "$W" "$BIG" --out "$OUT" >/dev/null
else
  echo "Need ImageMagick (magick) or sips to resize." >&2
  exit 1
fi
echo "$OUT (${W}x${H})"
