#!/usr/bin/env sh
set -e
cd "$(dirname "$0")/.."
SALIDA=automatalang/parser
if [ -f antlr-4.13.2-complete.jar ]; then
  java -jar antlr-4.13.2-complete.jar -Dlanguage=Python3 -visitor -o "$SALIDA" -Xexact-output-dir grammar/AutomataLang.g4 grammar/Regex.g4
else
  npx --yes antlr-ng -Dlanguage=Python3 --generate-visitor -o "$SALIDA" grammar/AutomataLang.g4 grammar/Regex.g4
fi
touch "$SALIDA/__init__.py"
echo "Parser generado en $SALIDA"
