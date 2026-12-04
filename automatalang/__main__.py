import argparse
import sys
from pathlib import Path

from .compilador import compilar_y_ejecutar
from .graficos import a_svg
from .reporte import texto_consola, texto_html
from .servidor import iniciar_servidor

PUERTO_POR_DEFECTO = 8000


def construir_argumentos():
    analizador = argparse.ArgumentParser(prog="automatalang", description="Interprete de AutómataLang: autómatas finitos, de pila y maquinas de Turing")
    analizador.add_argument("programa", type=Path, nargs="?", help="archivo .aut")
    analizador.add_argument("--servidor", action="store_true", help="abre la interfaz web en http://localhost")
    analizador.add_argument("--puerto", type=int, default=PUERTO_POR_DEFECTO)
    analizador.add_argument("--no-abrir", action="store_true", help="no abre el navegador automaticamente")
    analizador.add_argument("--html", type=Path, metavar="ARCHIVO", help="genera un reporte HTML con los grafos")
    analizador.add_argument("--grafos", type=Path, metavar="DIRECTORIO", help="guarda cada grafo en .dot (y .svg si Graphviz esta instalado)")
    analizador.add_argument("--sin-color", action="store_true")
    return analizador


def guardar_grafos(resultado, directorio):
    directorio.mkdir(parents=True, exist_ok=True)
    for numero, bloque in enumerate(resultado.bloques, start=1):
        if not bloque.dot:
            continue
        base = directorio / f"{numero:02d}_{bloque.titulo.split()[-1]}"
        base.with_suffix(".dot").write_text(bloque.dot, encoding="utf-8")
        svg = a_svg(bloque.dot)
        if svg:
            base.with_suffix(".svg").write_text(svg, encoding="utf-8")


def main():
    analizador = construir_argumentos()
    argumentos = analizador.parse_args()
    if argumentos.servidor:
        iniciar_servidor(argumentos.puerto, abrir_navegador=not argumentos.no_abrir)
        return 0
    if argumentos.programa is None:
        analizador.error("indica un archivo .aut o usa --servidor")
    if not argumentos.programa.exists():
        print(f"No existe el archivo: {argumentos.programa}", file=sys.stderr)
        return 2
    fuente = argumentos.programa.read_text(encoding="utf-8")
    resultado = compilar_y_ejecutar(fuente)
    print(texto_consola(resultado, argumentos.programa.name, colores=not argumentos.sin_color))
    if argumentos.html:
        argumentos.html.write_text(texto_html(resultado, argumentos.programa.name, fuente), encoding="utf-8")
    if argumentos.grafos and not resultado.tiene_errores:
        guardar_grafos(resultado, argumentos.grafos)
    return 1 if resultado.tiene_errores else 0


if __name__ == "__main__":
    sys.exit(main())
