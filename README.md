# AutómataLang

![pruebas](https://github.com/USUARIO/automatalang/actions/workflows/pruebas.yml/badge.svg)

Lenguaje de propósito específico para **definir, validar, simular y transformar** autómatas finitos, autómatas de pila y máquinas de Turing, con la notación que se usa en clase.

Proyecto final de **Lenguajes de Programación 2026-2**, Universidad Nacional de Colombia.

```
afd ParUnos {
    alfabeto: {0, 1}
    estados: {par, impar}
    inicial: par
    finales: {par}
    transiciones {
        (par, 0) -> par     (par, 1) -> impar
        (impar, 0) -> impar (impar, 1) -> par
    }
}

probar ParUnos con "", "11", "101"
traza ParUnos con "1011"
graficar ParUnos
```

## Inicio rápido

```bash
pip install -r requirements.txt
python -m automatalang --servidor          # interfaz web en http://localhost:8000
python -m automatalang ejemplos/01_afd_basico.aut
python -m automatalang ejemplos/09_gramaticas.aut --html reporte.html
```

## Qué incluye

- **Tipos:** `afd`, `afnd` (con ε), `ap` (autómata de pila), `mt` (máquina de Turing) y `gramatica` (libre de contexto)
- **Gramáticas:** PRIMEROS, SIGUIENTES y tabla LL(1) con conflictos (`ll1 G`), análisis predictivo paso a paso (`analizar G con "..."`), pertenencia con el algoritmo de Earley y conversión a autómata de pila
- **Operaciones:** `union`, `interseccion`, `complemento`, `concatenar`, `estrella`
- **Expresiones regulares:** `afnd R = regex "(0|1)*01" sobre {0, 1}`, con construcción de Thompson
- **Comandos:** `probar`, `traza`, `convertir` (subconjuntos), `minimizar`, `equivalentes` (con la cadena más corta que los distingue), `graficar`, `describir`
- **Análisis semántico** con tabla de símbolos y errores en español (ver `ejemplos/06_errores_semanticos.aut`)
- **Interfaz web local** con editor, ejemplos, diagnósticos clicables y grafos
- **Reporte HTML** con los grafos (con Graphviz o Viz.js incluido)

## Arquitectura

```
programa.aut ─► Léxico/Sintáctico (ANTLR) ─► Análisis semántico (Visitor + tabla de símbolos)
                                                     │
                                                     ▼
                     Reporte ◄─ Intérprete ◄─ Instrucciones validadas
```

## Equipo y tareas

| Integrante | Parte | Estado |
|---|---|---|
| _nombre_ | Lenguaje base, gramáticas libres de contexto, operaciones e interfaz web | ✅ |
| _nombre_ | Tarea 2: chequeos semánticos inteligentes | ⏳ |
| _nombre_ | Tarea 3: traductor a Python y JavaScript | ⏳ |

La descripción de cada tarea está en [`docs/TAREAS.md`](docs/TAREAS.md) y la forma de trabajar en [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Pruebas

```bash
python -m unittest discover -s pruebas -t .
```

La documentación completa del lenguaje está en `README.txt`, que es el formato que pide la entrega.
