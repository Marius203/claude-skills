#!/usr/bin/env bash
# download_fonts.sh — grab EB Garamond + Inter Tight TTFs into $FONTS_DIR.
# Run once per sandbox session before composing slides.

set -euo pipefail

FONTS_DIR="${ROMCAROUSEL_FONTS:-/home/claude/fonts}"
mkdir -p "$FONTS_DIR"
cd "$FONTS_DIR"

# EB Garamond — required. Cormorant Garamond misrenders Romanian lowercase î/â,
# EB Garamond handles them correctly.
curl -sL -A "Mozilla/5.0" -o EB-Regular.ttf "https://fonts.gstatic.com/s/ebgaramond/v32/SlGDmQSNjdsmc35JDF1K5E55YMjF_7DPuGi-6_RUAw.ttf"
curl -sL -A "Mozilla/5.0" -o EB-Medium.ttf  "https://fonts.gstatic.com/s/ebgaramond/v32/SlGDmQSNjdsmc35JDF1K5E55YMjF_7DPuGi-2fRUAw.ttf"
curl -sL -A "Mozilla/5.0" -o EB-Italic.ttf  "https://fonts.gstatic.com/s/ebgaramond/v32/SlGFmQSNjdsmc35JDF1K5GRwUjcdlttVFm-rI7e8QI96.ttf"

# Inter Tight — for tracked uppercase labels and the bottom mark
curl -sL -o InterTight-Medium.ttf "https://github.com/google/fonts/raw/main/ofl/intertight/InterTight%5Bwght%5D.ttf"

# Quick sanity check — files must be real TTFs, not HTML error pages
for f in EB-Regular.ttf EB-Medium.ttf EB-Italic.ttf InterTight-Medium.ttf; do
    if ! file "$f" | grep -q "TrueType"; then
        echo "ERROR: $f is not a TTF (probably got an HTML error page). Re-check URLs."
        exit 1
    fi
done

echo "Fonts downloaded to $FONTS_DIR"
ls -la "$FONTS_DIR"/*.ttf
