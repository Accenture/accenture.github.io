#!/usr/bin/env bash
# Take full-page-ish screenshots of every page type at desktop and mobile width.
# Usage: .claude/skills/check-site/scripts/screenshots.sh [OUTPUT_DIR]
# Needs Hugo and Google Chrome or Chromium. Prints the screenshot paths; open them to review.
set -euo pipefail

repo="$(cd "$(dirname "$0")/../../../.." && pwd)"
out="${1:-$(mktemp -d -t site-shots-XXXX)}"
mkdir -p "$out"
port=1319

chrome=""
for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
         "/Applications/Chromium.app/Contents/MacOS/Chromium" \
         "$(command -v google-chrome || true)" "$(command -v chromium || true)" "$(command -v chromium-browser || true)"; do
  if [ -n "$c" ] && [ -x "$c" ]; then chrome="$c"; break; fi
done
[ -n "$chrome" ] || { echo "Chrome/Chromium not found" >&2; exit 1; }

hugo server --source "$repo" --port "$port" --bind 127.0.0.1 --renderToMemory --disableLiveReload >/dev/null 2>&1 &
server=$!
trap 'kill "$server" 2>/dev/null || true' EXIT
for _ in $(seq 1 50); do
  curl -s -o /dev/null "http://127.0.0.1:$port/" && break
  sleep 0.2
done

# page-name|path|desktop height
pages=(
  "about|/|1700"
  "projects|/projects/|1400"
  "inclusivity|/inclusivity/|2300"
  "archive|/archive/|1100"
  "blog|/archive/blog/|2000"
  "post|/blog/2021/03/10/docker-behind-the-scenes.html|2200"
  "post-toc|/blog/2016/05/09/trying-out-kubernetes-1-2.html|1600"
  "category|/archive/blog/categories/docker/|1400"
  "conferences|/archive/conferences/|1500"
  "authors|/archive/authors/|1600"
  "contact|/contact/|1000"
  "404|/404.html|800"
)
for entry in "${pages[@]}"; do
  IFS='|' read -r name path height <<<"$entry"
  # Headless Chrome on macOS will not go narrower than ~500px, so 500 is the "mobile" width.
  "$chrome" --headless=new --disable-gpu --hide-scrollbars --window-size="1440,$height" \
    --screenshot="$out/$name-desktop.png" "http://127.0.0.1:$port$path" >/dev/null 2>&1
  "$chrome" --headless=new --disable-gpu --hide-scrollbars --window-size="500,1600" \
    --screenshot="$out/$name-mobile.png" "http://127.0.0.1:$port$path" >/dev/null 2>&1
done
ls -1 "$out"/*.png
