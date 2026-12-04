#!/usr/bin/env bash
set -euo pipefail
if [[ $# -lt 3 || $# -gt 4 ]]; then
  echo 'Usage: finalize.sh shirt|pants COMPOSED FINAL [--no-logo]' >&2; exit 2
fi
mode=$1; input=$2; output=$3
case "$mode" in shirt|pants) ;; *) echo 'Mode must be shirt or pants' >&2; exit 2;; esac
if [[ $# == 4 && $4 != --no-logo ]]; then echo 'Unknown option' >&2; exit 2; fi
script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
skill_dir=$(dirname -- "$script_dir")
[[ $(magick identify -format '%wx%h' "$input") == 585x559 ]] || { echo 'Assemble native585x559first' >&2; exit 2; }
logo=()
if [[ ${4:-} != --no-logo ]]; then
  logo=(-font "${ROBLOX_CLOTHING_FONT:-DejaVu-Sans-Bold}" -pointsize 29 -fill '#161616' -stroke none -draw "text 40,210 '2.94'")
fi
magick "$input" -colorspace sRGB "${logo[@]}" "$skill_dir/assets/$mode-alpha.png" -alpha off -compose CopyOpacity -composite -depth 8 -define png:color-type=6 -strip "$output"
echo "Wrote $output. Validate the selected mode and inspect the native artwork."
