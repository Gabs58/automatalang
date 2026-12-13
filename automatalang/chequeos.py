from .algoritmos import minimizar


def pares_de_estados_equivalentes(afd):
    _, clases = minimizar(afd, afd.nombre)
    orden = {estado: indice for indice, estado in enumerate(afd.estados)}
    pares = []
    for miembros in clases.values():
        estados = sorted((estado for estado in miembros if estado in orden), key=orden.get)
        for indice, primero in enumerate(estados):
            for segundo in estados[indice + 1:]:
                pares.append((primero, segundo))
    return sorted(pares, key=lambda par: (orden[par[0]], orden[par[1]]))


def ap_es_determinista(ap):
    lecturas_por_configuracion = {}
    for (estado, lectura, tope), opciones in ap.delta.items():
        if len(opciones) > 1:
            return False
        lecturas = lecturas_por_configuracion.setdefault((estado, tope), set())
        lecturas.add(lectura)
    for lecturas in lecturas_por_configuracion.values():
        if None in lecturas and any(lectura is not None for lectura in lecturas):
            return False
    return True


def estados_que_nunca_se_detienen(mt):
    return [
        estado
        for estado in mt.estados
        if estado not in mt.finales
        and mt.delta.get((estado, mt.blanco)) == (estado, mt.blanco, "D")
    ]


def cadenas_repetidas(cadenas):
    vistas = set()
    repetidas = set()
    resultado = []
    for cadena in cadenas:
        if cadena in vistas and cadena not in repetidas:
            repetidas.add(cadena)
            resultado.append(cadena)
        vistas.add(cadena)
    return resultado
