# Tareas del equipo

| Tarea | Estado | Responsable |
|---|---|---|
| Lenguaje base: AFD, AFND, AP, MT, regex, comandos, semántico | ✅ hecha | Gabriel Bustos Moreno |
| Gramáticas libres de contexto (LL(1), Earley, GLC → AP) | ✅ hecha | Gabriel Bustos Moreno |
| Tarea 1: operaciones entre lenguajes | ✅ hecha | Gabriel Bustos Moreno |
| Interfaz web en localhost | ✅ hecha | Gabriel Bustos Moreno |
| **Tarea 2: chequeos semánticos inteligentes** | ✅ hecha | Keynes Stephens Watson |
| **Tarea 3: traductor a Python y JavaScript** | ✅ hecha | Diego Esteban Jiménez Gutiérrez |
| Presentación y demo | ✅ hecha | todos |

Las tareas 2 y 3 se repartieron con esto ya preparado:

- la gramática y el parser (no hay que instalar ANTLR),
- la conexión con el análisis semántico y el intérprete,
- un archivo con funciones vacías para implementar,
- pruebas en `pruebas/test_tareas.py`, desactivadas con `@unittest.skip`.

**Cómo saber que terminaste:** borra la línea `@unittest.skip(...)` de tu clase de pruebas y ejecuta:

```
python -m unittest discover -s pruebas -t .
```

Cuando todo pase (la línea final dice `OK`), abre el Pull Request.

---

## Tarea 2 — Chequeos semánticos inteligentes

**Rama:** `tarea/chequeos` · **Archivo:** `automatalang/chequeos.py` · **Pruebas:** `PruebasTarea2Chequeos`

Las funciones ya se llaman desde `semantica.py`. Por ahora devuelven resultados vacíos, así que no muestran nada. Solo hay que llenarlas.

| Función | Debe devolver | Mensaje que aparece |
|---|---|---|
| `pares_de_estados_equivalentes(afd)` | lista de pares `(p, q)` equivalentes, en el orden de `afd.estados` | advertencia "los estados p y q son equivalentes; puedes minimizar" |
| `ap_es_determinista(ap)` | `True` si en cada configuración hay como máximo una transición posible | nota "el AP es determinista" |
| `estados_que_nunca_se_detienen(mt)` | estados no finales con la transición `(q, blanco) -> (q, blanco, D)` | advertencia "nunca se detiene" |
| `cadenas_repetidas(cadenas)` | cadenas que aparecen más de una vez, sin repetir, en orden de aparición | advertencia en `probar` |

**Pistas:**
- Para los estados equivalentes, `minimizar(afd, nombre)` de `algoritmos.py` ya devuelve las clases de equivalencia: un diccionario `{nombre_de_clase: [estados]}`. Toda clase con dos o más estados da pares equivalentes. Ignora el estado sumidero `∅` que agrega la minimización.
- `ap.delta` es un diccionario `{(estado, lectura, tope): [(destino, apilar), ...]}`. La lectura `None` significa ε. Un AP **no** es determinista si:
  - alguna clave tiene más de una opción en su lista, o
  - para el mismo `(estado, tope)` hay una transición con `None` **y** otra que lee un símbolo.
- `mt.delta` es `{(estado, leido): (destino, escrito, movimiento)}` y el blanco está en `mt.blanco`.

**Para la sustentación:** agrega tus casos a `ejemplos/06_errores_semanticos.aut` y explica cada chequeo como parte del análisis semántico.

---

## Tarea 3 — Traductor a código

**Rama:** `tarea/generador` · **Archivo:** `automatalang/generador.py` · **Pruebas:** `PruebasTarea3Generador` · **Ejemplo:** `ejemplos/08_generar_codigo.aut`

```
generar ParUnos en python
generar ParUnos en javascript archivo "par_unos.js"
```

Se programa **en Python**. Cada función recibe un `AFD` y devuelve un **string** con código fuente que define `acepta(cadena)`. Si el autómata es un AFND, el intérprete ya lo convierte en AFD antes de llamarte.

Datos del AFD que vas a necesitar (ver `automatas.py`):
- `afd.inicial`: nombre del estado inicial
- `afd.finales`: conjunto de estados finales
- `afd.delta`: diccionario `{(estado, simbolo): destino}`

Requisitos que verifican las pruebas:
- El código generado se comporta igual que el autómata en todas las cadenas.
- Un símbolo fuera del alfabeto devuelve `False`, no lanza una excepción.
- La prueba de JavaScript se ejecuta con Node.js si está instalado; si no, se omite.

**Sugerencia:** arma el código línea por línea en una lista y al final únelas con `"\n".join(lineas)`. Genera una tabla (diccionario en Python, objeto en JavaScript) con la función de transición y un ciclo que la recorra.

**Para la sustentación:** esto convierte el proyecto en **intérprete y traductor**, los dos tipos de procesador del curso.

---

## Tareas opcionales (si sobra tiempo)

| Tarea | Descripción | Dificultad |
|---|---|---|
| Traza animada | En la interfaz web: botones anterior y siguiente que resaltan el estado activo en el grafo | Media |
| AFD → regex | Comando `regex de X` con eliminación de estados | Media |
| Lema de bombeo | Comando `bombear X con "cadena"`: descompone en x·y·z y muestra x·yⁱ·z | Media |
| Exportar a JFLAP | Generar el XML `.jff` | Baja |

Las opcionales que necesitan sintaxis nueva requieren regenerar el parser: ver `CONTRIBUTING.md`.
