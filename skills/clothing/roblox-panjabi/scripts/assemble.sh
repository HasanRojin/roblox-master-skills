#!/usr/bin/env bash
set -euo pipefail
if [[ $# -lt 4 || $# -gt 5 ]]; then
  echo 'Usage: assemble.sh shirt|pants FRONT-or-unused CLOTH COMPOSED [585x559-overlay.png]' >&2; exit 2
fi
mode=$1; front=$2; cloth=$3; output=$4; overlay=${5:-}
case "$mode" in shirt|pants) ;; *) echo 'Mode must be shirt or pants' >&2; exit 2;; esac
script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
skill_dir=$(dirname -- "$script_dir")
tmp=$(mktemp -d /tmp/roblox-clothing-assemble.XXXXXX)
trap 'rm -rf -- "$tmp"' EXIT
magick "$cloth" -colorspace sRGB -alpha off -resize 128x128! "$tmp/cloth.png"
if [[ $mode == shirt ]]; then
  magick -size 585x559 xc:white -colorspace sRGB -tile-offset +231+74 -fill "tile:$tmp/cloth.png" -stroke none -draw 'rectangle 164,73 555,202 rectangle 230,7 359,73 rectangle 230,203 359,268 rectangle 18,354 281,483 rectangle 216,288 281,354 rectangle 307,354 570,483 rectangle 307,288 372,354' "$tmp/base.png"
  magick "$front" -colorspace sRGB -resize 128x128! "$tmp/front.png"
  magick "$tmp/base.png" "$tmp/front.png" -geometry +231+74 -compose Over -composite "$tmp/base.png"
else
  magick -size 585x559 xc:white -colorspace sRGB -tile-offset +19+355 -fill "tile:$tmp/cloth.png" -stroke none -draw 'rectangle 18,354 281,474 rectangle 216,288 281,354 rectangle 307,354 570,474 rectangle 307,288 372,354' "$tmp/base.png"
  # Reuse the approved opaque shoe/sole pixels; a supplied overlay may deliberately replace them.
  shoe="$skill_dir/assets/pants-white-approved.png"
  for spec in '264x9+18+475' '264x9+307+475' '66x66+216+484' '66x66+307+484'; do
    magick "$shoe" -crop "$spec" +repage "$tmp/part.png"
    position=+${spec#*+}
    magick "$tmp/base.png" -define compose:outside-overlay=false "$tmp/part.png" -geometry "$position" -compose Src -composite "$tmp/base.png"
  done
fi
if [[ -n $overlay ]]; then
  [[ $(magick identify -format '%wx%h' "$overlay") == 585x559 ]] || { echo 'Overlay must be585x559' >&2; exit 2; }
  magick "$tmp/base.png" -colorspace sRGB "$overlay" -geometry +0+0 -compose Over -composite "$tmp/base.png"
fi
magick "$tmp/base.png" -depth 8 -define png:color-type=6 -strip "$output"
echo "Prepared $output; author/check native details, then finalize alpha and branding."
