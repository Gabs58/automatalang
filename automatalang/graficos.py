import shutil
import subprocess


def escapar(texto):
    return texto.replace("\\", "\\\\").replace('"', '\\"')


def a_dot(automata):
    etiquetas = {}
    for origen, etiqueta, destino in automata.transiciones():
        if (origen, destino) not in etiquetas:
            etiquetas[(origen, destino)] = []
        etiquetas[(origen, destino)].append(etiqueta)
    separador = ", "
    if automata.tipo == "ap" or automata.tipo == "mt":
        separador = "\\n"
    lineas = [
        f'digraph "{escapar(automata.nombre)}" {{',
        "  rankdir=LR;",
        '  node [shape=circle, fontname="Helvetica"];',
        '  edge [fontname="Helvetica", fontsize=11];',
        '  __inicio [shape=point, width=0.15];',
    ]
    for estado in automata.estados:
        forma = "circle"
        if estado in automata.finales:
            forma = "doublecircle"
        lineas.append(f'  "{escapar(estado)}" [shape={forma}];')
    lineas.append(f'  __inicio -> "{escapar(automata.inicial)}";')
    for (origen, destino), textos in etiquetas.items():
        escapados = []
        for texto in textos:
            escapados.append(escapar(texto))
        etiqueta = separador.join(escapados)
        lineas.append(f'  "{escapar(origen)}" -> "{escapar(destino)}" [label="{etiqueta}"];')
    lineas.append("}")
    return "\n".join(lineas)


def graphviz_disponible():
    return shutil.which("dot") is not None


def a_svg(dot):
    if not graphviz_disponible():
        return None
    resultado = subprocess.run(["dot", "-Tsvg"], input=dot.encode("utf-8"), capture_output=True, check=False)
    if resultado.returncode != 0:
        return None
    svg = resultado.stdout.decode("utf-8")
    return svg[svg.find("<svg"):]
