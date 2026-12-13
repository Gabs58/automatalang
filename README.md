# AutómataLang

AutómataLang es un lenguaje creado para trabajar con autómatas y gramáticas usando una escritura parecida a la que vemos en clase. La idea es poder definir un modelo, probar cadenas y revisar qué ocurre en cada paso sin tener que programar desde cero un simulador distinto para cada caso.

Es el proyecto final de **Lenguajes de Programación 2026-2** de la **Universidad Nacional de Colombia**.

## Un ejemplo

El siguiente programa define un AFD que acepta cadenas binarias con una cantidad par de unos:

```text
afd ParUnos {
    alfabeto: {0, 1}
    estados: {par, impar}
    inicial: par
    finales: {par}
    transiciones {
        (par, 0) -> par
        (par, 1) -> impar
        (impar, 0) -> impar
        (impar, 1) -> par
    }
}

probar ParUnos con "", "11", "101"
traza ParUnos con "1011"
graficar ParUnos
```

## Qué permite hacer

- Definir AFD, AFND (incluidas transiciones ε), autómatas de pila y máquinas de Turing.
- Escribir expresiones regulares y convertirlas en AFND mediante la construcción de Thompson.
- Definir gramáticas libres de contexto y calcular anulables, PRIMEROS, SIGUIENTES y tablas LL(1).
- Analizar cadenas con el procedimiento predictivo cuando la gramática es LL(1), o comprobar pertenencia con el algoritmo de Earley.
- Convertir gramáticas a autómatas de pila.
- Probar cadenas, consultar trazas, graficar y describir autómatas.
- Convertir AFND a AFD, minimizar autómatas y comparar si dos autómatas son equivalentes.
- Aplicar unión, intersección, complemento, concatenación y estrella de Kleene.
- Revisar errores semánticos y recibir diagnósticos en español.
- Generar código Python o JavaScript a partir de un AFD.

El proyecto incluye una interfaz web local, ejecución desde la terminal y generación de reportes HTML.

## Requisitos

- Python 3.10 o superior.
- Git para clonar el repositorio.
- Graphviz es opcional. Cuando no está instalado, los reportes HTML pueden usar Viz.js, incluido en el proyecto.

El parser de ANTLR ya está generado y guardado en el repositorio; no hace falta instalar ANTLR ni Java para ejecutar el proyecto.

## Instalación

Clona el repositorio y entra en la carpeta:

```bash
git clone https://github.com/Gabs58/automatalang.git
cd automatalang
```

Crea y activa un entorno virtual.

En Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

Instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecutar el programa

### Interfaz web

```bash
python -m automatalang --servidor
```

Abre [http://localhost:8000](http://localhost:8000). Desde allí puedes editar un programa, cargar los ejemplos incluidos y ejecutarlos. También puedes usar `Ctrl + Enter` para ejecutar el contenido del editor.

Si el puerto 8000 está ocupado, puedes elegir otro:

```bash
python -m automatalang --servidor --puerto 9000
```

### Desde la terminal

Ejecuta un archivo `.aut` directamente:

```bash
python -m automatalang ejemplos/01_afd_basico.aut
```

Para generar un reporte HTML:

```bash
python -m automatalang ejemplos/09_gramaticas.aut --html reporte.html
```

También puedes guardar los grafos por separado:

```bash
python -m automatalang ejemplos/01_afd_basico.aut --grafos salida_grafos/
```

## Ejemplos incluidos

La carpeta `ejemplos/` contiene programas que muestran las distintas partes del lenguaje:

| Archivo | Contenido |
|---|---|
| `01_afd_basico.aut` | Definición, prueba y traza de un AFD. |
| `02_afnd_a_afd_minimo.aut` | Conversión por subconjuntos, minimización y equivalencia. |
| `03_regex_thompson.aut` | Conversión de expresiones regulares a autómatas. |
| `04_automata_pila.aut` | Autómatas de pila. |
| `05_maquina_turing.aut` | Máquina de Turing. |
| `06_errores_semanticos.aut` | Ejemplos de errores y advertencias semánticas. |
| `07_operaciones.aut` | Operaciones entre lenguajes. |
| `08_generar_codigo.aut` | Generación de código Python y JavaScript. |
| `09_gramaticas.aut` | Gramáticas, análisis LL(1) y Earley. |

## Pruebas

Para ejecutar las pruebas automáticas desde la raíz del proyecto:

```bash
python -m unittest discover -s pruebas -t .
```

## Organización del código

- `grammar/`: gramáticas de AutómataLang y de expresiones regulares.
- `automatalang/parser/`: archivos generados por ANTLR.
- `automatalang/automatas.py`: modelos y simulación de los autómatas.
- `automatalang/semantica.py`: análisis semántico y tabla de símbolos.
- `automatalang/interprete.py`: ejecución de las instrucciones.
- `automatalang/algoritmos.py`: conversión, minimización y equivalencia.
- `automatalang/gramaticas.py`: operaciones sobre gramáticas libres de contexto.
- `automatalang/operaciones.py`: operaciones entre lenguajes.
- `automatalang/regex.py`: construcción de Thompson.
- `automatalang/generador.py`: generación de código Python y JavaScript.
- `automatalang/servidor.py` y `automatalang/web/`: interfaz web.
- `ejemplos/`: programas de muestra.
- `pruebas/`: pruebas automáticas.

La referencia de sintaxis y comandos está en [`README.txt`](README.txt). Para información sobre cómo proponer cambios al repositorio, consulta [`CONTRIBUTING.md`](CONTRIBUTING.md).
