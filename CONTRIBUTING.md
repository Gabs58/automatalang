# Cómo trabajar en el proyecto

## 1. Preparar el entorno (una sola vez)

```bash
git clone https://github.com/Gabs58/automatalang.git
cd automatalang
python -m venv .venv
```

**`INSTRUCCIONES_EQUIPO.txt`**
- Línea 109: `  cd automatalang` → **pon el cursor al inicio de esta línea**, escribe la línea nueva y presiona Enter.

Debe quedar así, con dos espacios al inicio de cada línea:
Si todo está bien, la última línea dice `OK (skipped=8)`. Las pruebas omitidas son las de las tareas pendientes.

Para ver la interfaz web: `python -m automatalang --servidor` y abre http://localhost:8000.

## 2. Flujo de trabajo

**Nadie hace push directo a `main`.** Cada tarea va en su propia rama y entra por Pull Request.

```bash
git checkout main
git pull
git checkout -b tarea/chequeos             # o tarea/generador
# ... trabajar ...
python -m unittest discover -s pruebas -t .
git add automatalang/chequeos.py pruebas/test_tareas.py
git commit -m "Detecta estados equivalentes en AFD"
git push -u origin tarea/chequeos
```

Después, en GitHub, abre el Pull Request hacia `main`, enlaza el issue (`Cierra #1`) y pide revisión a otro integrante.

**Mantén tu rama al día** cuando otro PR entre a `main`:

```bash
git checkout main && git pull
git checkout tarea/chequeos
git merge main
```

## 3. Reglas del código

- Código **sin comentarios**: los nombres de variables y funciones deben explicar qué hacen.
- Nombres en español, como el resto del proyecto (`estado_inicial`, `construir_producto`).
- Funciones cortas, con una sola responsabilidad.
- Todo cambio nuevo lleva su prueba en `pruebas/`.
- Antes del PR, todas las pruebas deben pasar. La integración continua de GitHub las corre de nuevo en cada push.

## 4. Mensajes de commit

En presente y diciendo qué cambia:

- ✅ `Detecta AP deterministas`
- ✅ `Genera la tabla de transiciones en JavaScript`
- ❌ `cambios`, `arreglos`, `asdf`

## 5. Si cambias la gramática

Solo es necesario para las tareas opcionales que agregan sintaxis nueva.

1. Edita `grammar/AutomataLang.g4`.
2. Regenera el parser:
   - con Java: descarga `antlr-4.13.2-complete.jar` en la raíz y ejecuta `sh scripts/generar_parser.sh`,
   - con Node.js: ejecuta `sh scripts/generar_parser.sh` directamente (usa `npx antlr-ng`).
3. Haz commit de la gramática **y** de los archivos regenerados en `automatalang/parser/`.
4. Avisa en el grupo: si dos ramas cambian la gramática a la vez, habrá conflictos en el parser generado. Lo más fácil es resolver el conflicto en la `.g4` y volver a generar.

## 6. Estructura

| Carpeta / archivo | Qué hay |
|---|---|
| `grammar/` | Gramáticas ANTLR (`AutomataLang.g4`, `Regex.g4`) |
| `automatalang/parser/` | Código generado por ANTLR, **no editar a mano** |
| `automatalang/semantica.py` | Análisis semántico y tabla de símbolos |
| `automatalang/interprete.py` | Ejecución de instrucciones |
| `automatalang/automatas.py` | Modelos AFD, AFND, AP, MT y su simulación |
| `automatalang/algoritmos.py` | Subconjuntos, minimización, equivalencia |
| `automatalang/gramaticas.py` | Gramáticas libres de contexto, LL(1), Earley |
| `automatalang/operaciones.py` | Operaciones entre lenguajes |
| `automatalang/servidor.py`, `automatalang/web/` | Interfaz web local |
| `automatalang/chequeos.py` | **Tarea 2** |
| `automatalang/generador.py` | **Tarea 3** |
| `pruebas/` | Pruebas unitarias |
| `ejemplos/` | Programas `.aut` de ejemplo |
| `docs/TAREAS.md` | Descripción detallada de cada tarea |

## 7. Antes de la entrega

- [ ] Todas las tareas fusionadas en `main` y las pruebas en verde
- [ ] `ejemplos/salida/` regenerado: `sh scripts/regenerar_salidas.sh`
- [ ] Presentación en `docs/`
- [ ] Zip con el nombre `AutomataLang_usuario1_usuario2_usuario3.zip`: `sh scripts/empaquetar.sh usuario1 usuario2 usuario3`
