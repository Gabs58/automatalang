#!/usr/bin/env sh
cd "$(dirname "$0")/.."
mkdir -p ejemplos/salida
for programa in ejemplos/*.aut; do
  nombre=$(basename "$programa" .aut)
  python -m automatalang "$programa" --sin-color --html "ejemplos/salida/$nombre.html" > "ejemplos/salida/$nombre.txt"
  echo "$nombre"
done
