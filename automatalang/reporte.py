import html
from pathlib import Path

from .graficos import a_svg

RUTA_VIZ = Path(__file__).resolve().parent / "recursos" / "viz-standalone.js"
COLORES_CONSOLA = {"error": "\033[31m", "advertencia": "\033[33m", "nota": "\033[36m"}
NEGRITA = "\033[1m"
REINICIO = "\033[0m"


def pintar(texto, color, colores):
    if not colores:
        return texto
    return f"{color}{texto}{REINICIO}"


def contar_errores(resultado):
    cantidad = 0
    for diagnostico in resultado.diagnosticos:
        if diagnostico.gravedad == "error":
            cantidad += 1
    return cantidad


def texto_consola(resultado, ruta, colores=True):
    lineas = []
    for diagnostico in resultado.diagnosticos:
        texto = f"{ruta}:{diagnostico.linea}:{diagnostico.columna}: {diagnostico.gravedad}: {diagnostico.mensaje}"
        lineas.append(pintar(texto, COLORES_CONSOLA[diagnostico.gravedad], colores))
    if resultado.tiene_errores:
        lineas.append(pintar(f"\n{contar_errores(resultado)} error(es): el programa no se ejecuto", NEGRITA, colores))
        return "\n".join(lineas)
    if len(lineas) > 0:
        lineas.append("")
    for bloque in resultado.bloques:
        lineas.append(pintar(f"── {bloque.titulo}  (linea {bloque.linea})", NEGRITA, colores))
        for linea in bloque.lineas:
            lineas.append(f"   {linea}")
        lineas.append("")
    return "\n".join(lineas).rstrip()


def grafo_html(dot, indice):
    svg = a_svg(dot)
    if svg is not None:
        return f'<div class="grafo">{svg}</div>'
    dot_seguro = dot.replace("</", "<\\/")
    return f'<div class="grafo" id="grafo{indice}"></div><script type="text/plain" id="dot{indice}">{dot_seguro}</script>'


def lista_de_diagnosticos_html(resultado):
    if len(resultado.diagnosticos) == 0:
        return '<li class="ok">sin errores ni advertencias</li>'
    elementos = ""
    for d in resultado.diagnosticos:
        elementos += f'<li class="{d.gravedad}"><b>{d.gravedad}</b> linea {d.linea}:{d.columna} — {html.escape(d.mensaje)}</li>'
    return elementos


def script_de_viz():
    return f"<script>{RUTA_VIZ.read_text(encoding='utf-8')}</script>" + """
<script>
Viz.instance().then(function (viz) {
  document.querySelectorAll('script[id^="dot"]').forEach(function (fuente) {
    var destino = document.getElementById('grafo' + fuente.id.slice(3));
    destino.appendChild(viz.renderSVGElement(fuente.textContent));
  });
});
</script>"""


def texto_html(resultado, ruta, fuente):
    secciones = ""
    necesita_viz = False
    for indice, bloque in enumerate(resultado.bloques):
        grafo = ""
        if bloque.dot is not None:
            grafo = grafo_html(bloque.dot, indice)
            if 'id="grafo' in grafo:
                necesita_viz = True
        contenido = html.escape("\n".join(bloque.lineas))
        secciones += f'<section><h3>{html.escape(bloque.titulo)} <small>linea {bloque.linea}</small></h3><pre>{contenido}</pre>{grafo}</section>'
    if secciones == "":
        secciones = "<p>(sin resultados)</p>"
    estado = "ejecutado"
    if resultado.tiene_errores:
        estado = "con errores: no se ejecuto"
    script = ""
    if necesita_viz:
        script = script_de_viz()
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>AutómataLang — {html.escape(ruta)}</title>
<style>
body{{font-family:system-ui,sans-serif;max-width:1100px;margin:2rem auto;padding:0 1rem;color:#1d1f23}}
h1{{margin-bottom:0}} .sub{{color:#666;margin-top:.2rem}}
ul.diag{{list-style:none;padding:0}} ul.diag li{{padding:.35rem .6rem;border-left:4px solid;margin:.3rem 0;background:#fafafa}}
li.error{{border-color:#c62828}} li.advertencia{{border-color:#ef8f00}} li.nota{{border-color:#00838f}} li.ok{{border-color:#2e7d32}}
section{{border:1px solid #e3e3e3;border-radius:10px;padding:.4rem 1rem 1rem;margin:1rem 0}}
h3 small{{color:#888;font-weight:normal;font-size:.8rem}}
pre{{background:#f6f7f9;padding:.7rem;border-radius:8px;overflow:auto;font-size:.85rem}}
.grafo{{text-align:center;overflow:auto}} .grafo svg{{max-width:100%;height:auto}}
</style></head><body>
<h1>AutómataLang</h1><p class="sub">{html.escape(ruta)} · {estado}</p>
<h2>Diagnosticos</h2><ul class="diag">{lista_de_diagnosticos_html(resultado)}</ul>
<h2>Resultados</h2>{secciones}
<details><summary>Programa fuente</summary><pre>{html.escape(fuente)}</pre></details>
{script}
</body></html>"""
