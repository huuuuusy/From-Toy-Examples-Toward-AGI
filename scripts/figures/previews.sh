#!/bin/sh
# Render a PNG preview (1600 px wide) of every PDF in figures/ into figures/png/. Requires pdftoppm (poppler).
# Usage: sh scripts/figures/previews.sh
cd "$(dirname "$0")/../../figures" || exit 1
mkdir -p png
for f in *.pdf; do
  pdftoppm -png -singlefile -scale-to-x 1600 -scale-to-y -1 "$f" "png/${f%.pdf}"
done
