#!/usr/bin/env sh
set -e
if [ "$#" -ne 3 ]; then
  echo "uso: sh scripts/empaquetar.sh usuario1 usuario2 usuario3"
  exit 1
fi
cd "$(dirname "$0")/.."
NOMBRE="AutomataLang_$1_$2_$3"
git archive --format=zip --prefix="$NOMBRE/" -o "$NOMBRE.zip" HEAD
echo "Creado $NOMBRE.zip (contiene el ultimo commit; haz commit antes de empaquetar)"
