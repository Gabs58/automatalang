#!/usr/bin/env sh
set -e
gh label create tarea --color 1d76db --description "Funcionalidad para implementar" 2>/dev/null || true
gh label create opcional --color c5def5 --description "Si sobra tiempo" 2>/dev/null || true
gh label create entrega --color d93f0b --description "Necesario para la entrega" 2>/dev/null || true

gh issue create --label tarea --title "Tarea 2: chequeos semanticos inteligentes" \
  --body "Implementar automatalang/chequeos.py. Detalle en docs/TAREAS.md (Tarea 2). Terminada cuando PruebasTarea2Chequeos pasa sin @unittest.skip. Rama: tarea/chequeos"
gh issue create --label tarea --title "Tarea 3: traductor a Python y JavaScript" \
  --body "Implementar automatalang/generador.py. Detalle en docs/TAREAS.md (Tarea 3). Terminada cuando PruebasTarea3Generador pasa sin @unittest.skip. Rama: tarea/generador"
gh issue create --label entrega --title "Presentacion de 5 minutos y guion de la demo de 3 minutos" \
  --body "Estructura de los lineamientos: introduccion (motivacion, antecedentes, objetivo), propuesta, implementacion, pruebas, conclusiones y referencias. Guardar en docs/."
gh issue create --label entrega --title "Confirmar con el profesor que acepta un DSL propio" \
  --body "Los lineamientos hablan de herramientas sobre la gramatica de un lenguaje existente."
gh issue create --label entrega --title "Empaquetar la entrega" \
  --body "sh scripts/regenerar_salidas.sh, commit y luego sh scripts/empaquetar.sh usuario1 usuario2 usuario3"
gh issue create --label opcional --title "Opcional: traza animada en la interfaz web" --body "Ver docs/TAREAS.md, tareas opcionales."
gh issue create --label opcional --title "Opcional: AFD a expresion regular (eliminacion de estados)" --body "Ver docs/TAREAS.md, tareas opcionales."
gh issue create --label opcional --title "Opcional: lema de bombeo" --body "Ver docs/TAREAS.md, tareas opcionales."
echo "Issues creados"
