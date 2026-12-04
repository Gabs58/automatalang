AUTOMATALANG
Lenguaje de proposito especifico para definir, validar, simular y
transformar automatas finitos, automatas de pila y maquinas de Turing.
Proyecto final - Lenguajes de Programacion 2026-2 - Universidad Nacional de Colombia

------------------------------------------------------------------
1. RESUMEN
------------------------------------------------------------------
AutomataLang permite escribir automatas con una notacion cercana a la de
clase, por ejemplo (q0, a) -> q1, y ejecutar comandos sobre ellos.
El procesador tiene cuatro fases:

  1. Analisis lexico y sintactico   ANTLR v4 (grammar/AutomataLang.g4)
  2. Analisis semantico             Visitor con tabla de simbolos
                                    (automatalang/semantica.py)
  3. Representacion intermedia      lista de instrucciones validadas
  4. Interpretacion                 automatalang/interprete.py

Las expresiones regulares tienen su propia gramatica (grammar/Regex.g4) y
un segundo Visitor las convierte en un AFND con la construccion de Thompson.

Tambien admite gramaticas libres de contexto: calcula PRIMEROS,
SIGUIENTES y la tabla LL(1), hace analisis sintactico predictivo paso a
paso, decide pertenencia con el algoritmo de Earley y convierte la
gramatica en un automata de pila.

------------------------------------------------------------------
2. REQUISITOS E INSTALACION
------------------------------------------------------------------
  - Python 3.10 o superior
  - pip install -r requirements.txt     (antlr4-python3-runtime 4.13.2)
  - Opcional: Graphviz (comando "dot"). Si no esta instalado, el reporte
    HTML dibuja los grafos con Viz.js, incluido en automatalang/recursos.

El parser ya viene generado en automatalang/parser. Para regenerarlo:
  - Con el jar oficial: copiar antlr-4.13.2-complete.jar en la raiz y
    ejecutar  sh scripts/generar_parser.sh
  - Sin jar: el mismo script usa "npx antlr-ng" (requiere Node.js).

------------------------------------------------------------------
3. USO
------------------------------------------------------------------
Interfaz web (recomendada para la demo):
  python -m automatalang --servidor
  Abre http://localhost:8000 con un editor, los ejemplos, el boton
  Ejecutar (o Ctrl+Enter), los diagnosticos y los grafos.
  Opciones: --puerto 9000, --no-abrir (no abre el navegador).

Consola:
  python -m automatalang programa.aut
  python -m automatalang programa.aut --html reporte.html
  python -m automatalang programa.aut --grafos carpeta_grafos/

  --html      reporte con diagnosticos, resultados y grafos
  --grafos    guarda cada grafo en .dot (y .svg si hay Graphviz)
  --sin-color salida de consola sin colores

Codigo de salida: 0 si el programa es valido, 1 si tiene errores.

------------------------------------------------------------------
4. EL LENGUAJE
------------------------------------------------------------------
Comentarios con #. Los simbolos son de un solo caracter; los caracteres
especiales van entre comillas simples: '(' ')'.

AFD
  afd Nombre {
      alfabeto: {0, 1}
      estados: {q0, q1}
      inicial: q0
      finales: {q1}
      transiciones {
          (q0, 0) -> q0
          (q0, 1) -> q1
          (q1, {0, 1}) -> q1        # varios simbolos, mismo destino
      }
  }

AFND (con ε)
  afnd N { ... transiciones { (q0, a) -> {q0, q1}   (q1, ε) -> q2 } }
  afnd R = regex "(0|1)*01" sobre {0, 1}       # operadores | * + ? ( ) ε

Automata de pila
  ap P {
      alfabeto: {a, b}  estados: {q0, q1}  inicial: q0  finales: {q1}
      pila: {Z, A}      fondo: Z
      acepta por estado final          # o: acepta por pila vacia
      transiciones { (q0, a, Z) -> (q0, AZ)   (q0, ε, Z) -> (q1, Z) }
  }
  (q, a, X) -> (p, γ): lee a (o ε), desapila X y apila γ (el primer
  simbolo de γ queda en el tope; ε apila nada).

Maquina de Turing
  mt M {
      alfabeto: {0, 1}  cinta: {0, 1, _}  blanco: _
      estados: {s, h}   inicial: s        finales: {h}
      transiciones { (s, 0) -> (s, 1, D)   (s, _) -> (h, _, N) }
  }
  Movimientos: D (derecha), I (izquierda), N (no mover).
  La maquina acepta al llegar a un estado final. Limite: 10000 pasos.

Comandos
  probar X con "cadena1", "cadena2", ""
  traza X con "cadena"
  convertir X en afd como Y          construccion de subconjuntos
  minimizar X como Y                 particion en clases de equivalencia
  equivalentes X, Y                  si no lo son, da la cadena mas corta
                                     que los distingue
  graficar X
  describir X                        definicion formal (Q, Σ, δ, q0, F)

Operaciones entre lenguajes (afd o afnd)
  union A, B como C          interseccion A, B como C
  concatenar A, B como C     complemento A como C     estrella A como C

Gramaticas libres de contexto
  gramatica Expr {
      E  -> T E2
      E2 -> '+' T E2 | ε
      T  -> '(' E ')' | i
  }
  Los no terminales son los que aparecen a la izquierda de "->"; el
  primero es el simbolo inicial. Todo lo demas es terminal (un caracter).

  ll1 G                         anulables, PRIMEROS, SIGUIENTES, tabla LL(1)
                                y conflictos
  analizar G con "cadena"       analisis predictivo con la pila paso a paso
                                (solo si G es LL(1))
  probar G con "a", "b"         pertenencia con el algoritmo de Earley
                                (sirve para cualquier gramatica)
  convertir G en ap como P      construccion estandar GLC -> AP
  describir G                   G = (V, T, P, S)

En desarrollo (ver docs/TAREAS.md):
  generar X en python           generar X en javascript archivo "x.js"

------------------------------------------------------------------
5. ANALISIS SEMANTICO
------------------------------------------------------------------
Errores (el programa no se ejecuta):
  - automata usado antes de declararse o declarado dos veces
    (con sugerencia del nombre mas parecido)
  - propiedades faltantes, repetidas o que no aplican al tipo
  - estados no declarados (inicial, finales, transiciones)
  - simbolos fuera del alfabeto, de la pila o de la cinta
  - simbolos de mas de un caracter
  - AFD con ε, con varios destinos o no determinista
  - transicion con la forma de otro tipo de automata
  - MT: alfabeto no contenido en la cinta, blanco en el alfabeto de
    entrada, movimiento invalido, no determinismo
  - AP sin finales que acepta por estado final
  - comando sobre un tipo incorrecto (p. ej. minimizar un afnd)
  - cadenas de prueba con simbolos fuera del alfabeto
  - errores dentro de la expresion regular
  - gramaticas: simbolos de varios caracteres que no son no terminales
    (con sugerencia), analizar sobre una gramatica que no es LL(1)
    (indica la celda en conflicto), equivalentes entre gramaticas
    (indecidible), traza o graficar sobre una gramatica
Advertencias y notas:
  - AFD incompleto, estados inalcanzables, estados sin camino a un final,
    lenguaje vacio, transiciones repetidas, transiciones desde estados
    finales de una MT, AFND que podria ser AFD, alfabetos distintos al
    comparar equivalencia.
  - gramaticas: no terminales inutiles o inalcanzables, lenguaje vacio,
    recursion izquierda directa o indirecta, producciones repetidas.
Los errores sintacticos de ANTLR se traducen al espanol.

------------------------------------------------------------------
6. EJEMPLOS
------------------------------------------------------------------
  ejemplos/01_afd_basico.aut          AFD, describir, probar, traza
  ejemplos/02_afnd_a_afd_minimo.aut   subconjuntos, minimizacion,
                                      equivalencia
  ejemplos/03_regex_thompson.aut      regex -> AFND -> AFD -> minimo
  ejemplos/04_automata_pila.aut       a^n b^n y parentesis balanceados
  ejemplos/05_maquina_turing.aut      incremento binario
  ejemplos/06_errores_semanticos.aut  programa con errores a proposito
  ejemplos/07_operaciones.aut         union, interseccion, complemento...
  ejemplos/08_generar_codigo.aut      traductor (pendiente)
  ejemplos/09_gramaticas.aut          LL(1), analisis predictivo, Earley,
                                      GLC -> AP
  ejemplos/salida/                    salida de consola (.txt) y
                                      reporte (.html) de cada ejemplo

------------------------------------------------------------------
7. PRUEBAS
------------------------------------------------------------------
  python -m unittest discover -s pruebas -t .

------------------------------------------------------------------
8. ESTRUCTURA
------------------------------------------------------------------
  grammar/                       AutomataLang.g4 y Regex.g4
  automatalang/parser/           codigo generado por ANTLR
  automatalang/semantica.py      Visitor semantico y tabla de simbolos
  automatalang/regex.py          Visitor de Thompson
  automatalang/gramaticas.py     gramaticas: LL(1), Earley, GLC -> AP
  automatalang/operaciones.py    union, interseccion, complemento, ...
  automatalang/chequeos.py       chequeos semanticos extra (pendiente)
  automatalang/generador.py      traductor a Python/JS (pendiente)
  automatalang/servidor.py       servidor web local
  automatalang/web/index.html    interfaz web
  automatalang/automatas.py      modelos AFD, AFND, AP, MT y simulacion
  automatalang/algoritmos.py     subconjuntos, minimizacion, equivalencia
  automatalang/interprete.py     ejecucion de las instrucciones
  automatalang/compilador.py     une las fases
  automatalang/errores.py        diagnosticos y traduccion de errores
  automatalang/graficos.py       generacion de Graphviz DOT y SVG
  automatalang/reporte.py        salida de consola y HTML
  automatalang/recursos/         Viz.js 3.11.0 (licencia MIT)
