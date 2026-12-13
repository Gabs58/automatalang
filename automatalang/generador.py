import json


def generar_python(afd):
    lineas = [
        "def acepta(cadena):",
        f"    estado = {afd.inicial!r}",
        f"    finales = {afd.finales!r}",
        f"    transiciones = {afd.delta!r}",
        "    for simbolo in cadena:",
        "        destino = transiciones.get((estado, simbolo))",
        "        if destino is None:",
        "            return False",
        "        estado = destino",
        "    return estado in finales",
    ]

    return "\n".join(lineas)


def generar_javascript(afd):
    transiciones_por_estado = {}

    for (origen, simbolo), destino in afd.delta.items():
        transiciones_por_estado.setdefault(origen, []).append(
            (simbolo, destino)
        )

    entradas = []

    for origen, reglas in transiciones_por_estado.items():
        reglas_js = ", ".join(
            f"[{json.dumps(simbolo)}, {json.dumps(destino)}]"
            for simbolo, destino in reglas
        )

        entradas.append(
            f"[{json.dumps(origen)}, new Map([{reglas_js}])]"
        )

    finales_js = ", ".join(
        json.dumps(estado)
        for estado in afd.estados
        if estado in afd.finales
    )

    lineas = [
        "function acepta(cadena) {",
        f"    const inicial = {json.dumps(afd.inicial)};",
        f"    const finales = new Set([{finales_js}]);",
        "    const transiciones = new Map([",
        *[f"        {entrada}," for entrada in entradas],
        "    ]);",
        "    let estado = inicial;",
        "    for (const simbolo of cadena) {",
        "        const salidas = transiciones.get(estado);",
        "        if (salidas === undefined || !salidas.has(simbolo)) {",
        "            return false;",
        "        }",
        "        estado = salidas.get(simbolo);",
        "    }",
        "    return finales.has(estado);",
        "}",
    ]

    return "\n".join(lineas)


GENERADORES = {
    "python": generar_python,
    "javascript": generar_javascript,
}
