#!/usr/bin/env bash
# Makes to-sign.pdf: the two pages to sign by hand (blue pen), unsigned and
# exactly as they appear in the thesis:
#   page 1 = thesis page 5, task sheet (feladatkiírás): sign above your name
#   page 2 = thesis page 6, declaration (nyilatkozat): sign above
#            "szigorló hallgató"
# Print at 100% (no "fit to page"), sign, scan in colour at 300 dpi, and save
# the scans as one-page A4 PDFs:
#   include/feladatkiiras-signed.pdf
#   include/nyilatkozat-signed.pdf
# Then rebuild with "latexmk -g -lualatex thesis.tex" (-g: latexmk does not
# notice newly added scans by itself). To split a two-page scan:
#   pdfjam --outfile include/feladatkiiras-signed.pdf scan.pdf 1
#   pdfjam --outfile include/nyilatkozat-signed.pdf scan.pdf 2
# From phone photos (JPG):
#   nix shell nixpkgs#img2pdf -c img2pdf --pagesize A4 photo.jpg \
#     -o include/nyilatkozat-signed.pdf
set -euo pipefail
cd "$(dirname "$0")"

out=pdf/to-sign
mkdir -p "$out/chapters" "$out/appendices"
# Separate build that ignores any existing scans (\ignorescans).
latexmk -lualatex -silent -outdir="$out" -jobname=to-sign \
	-usepretex='\def\ignorescans{}' thesis.tex
pdfjam --quiet --outfile to-sign.pdf "$out/to-sign.pdf" 5,6
echo "Wrote to-sign.pdf (task sheet + declaration)."
