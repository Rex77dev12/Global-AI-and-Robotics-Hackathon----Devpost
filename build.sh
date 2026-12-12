#!/usr/bin/env sh
# Rebuild the report PDF. Needs pdflatex and bibtex with the IEEEtran class
# (Debian/Ubuntu: texlive-latex-base texlive-latex-recommended texlive-latex-extra
#  texlive-publishers texlive-fonts-recommended). Overleaf also works: upload report/.
set -e
cd "$(dirname "$0")/report"
pdflatex -interaction=nonstopmode main.tex >/dev/null
bibtex main >/dev/null
pdflatex -interaction=nonstopmode main.tex >/dev/null
pdflatex -interaction=nonstopmode main.tex >/dev/null
cp main.pdf ../LANTERN_report.pdf
rm -f main.aux main.bbl main.blg main.log main.out
echo "Built LANTERN_report.pdf"
