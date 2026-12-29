#!/usr/bin/env bash
# Compila as apresentações a partir da raiz. Uso:
#   scripts/compilar.sh                               (todas)
#   scripts/compilar.sh slides/unidade_01/aula_01.tex (uma)
# PDFs em build/pdf, registros em build/logs.
cd "$(dirname "$0")/.." || exit 1
mkdir -p build/pdf build/logs build/aux; falhou=0
[ $# -eq 0 ] && set -- slides/unidade_*/aula_*.tex
for f in "$@"; do
  n=$(basename "$f" .tex)
  if latexmk -g -pdf -interaction=nonstopmode -halt-on-error -outdir=build/aux "$f" > "build/logs/$n.txt" 2>&1; then
    cp "build/aux/$n.pdf" build/pdf/; cp "build/aux/$n.log" build/logs/
    echo "ok     $n  $(pdfinfo build/pdf/$n.pdf 2>/dev/null | awk '/Pages/{print $2}') páginas; caixas altas: $(grep -c 'Overfull .vbox' build/aux/$n.log); citações quebradas: $(grep -ci 'citation.*undefined' build/aux/$n.log)"
  else echo "FALHA  $n (ver build/logs/$n.txt)"; falhou=1; fi
done
exit $falhou
