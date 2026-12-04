from .algoritmos import a_afd_completo, como_afnd
from .automatas import AFD, AFND

ESTADO_INICIAL_DE_ESTRELLA = "inicio*"


def unir_alfabetos(primero, segundo):
    alfabeto = list(primero.alfabeto)
    for simbolo in segundo.alfabeto:
        if simbolo not in alfabeto:
            alfabeto.append(simbolo)
    return alfabeto


def nombre_de_par(estado_a, estado_b):
    return f"({estado_a},{estado_b})"


def construccion_producto(primero, segundo, nombre, final_si_ambos):
    alfabeto = unir_alfabetos(primero, segundo)
    afd_a = a_afd_completo(primero, alfabeto)
    afd_b = a_afd_completo(segundo, alfabeto)
    par_inicial = (afd_a.inicial, afd_b.inicial)
    descubiertos = [par_inicial]
    pendientes = [par_inicial]
    delta = {}
    while pendientes:
        estado_a, estado_b = pendientes.pop(0)
        for simbolo in alfabeto:
            siguiente = (afd_a.delta[(estado_a, simbolo)], afd_b.delta[(estado_b, simbolo)])
            if siguiente not in descubiertos:
                descubiertos.append(siguiente)
                pendientes.append(siguiente)
            delta[(nombre_de_par(estado_a, estado_b), simbolo)] = nombre_de_par(siguiente[0], siguiente[1])
    estados = []
    finales = set()
    for estado_a, estado_b in descubiertos:
        nombre_estado = nombre_de_par(estado_a, estado_b)
        estados.append(nombre_estado)
        a_es_final = estado_a in afd_a.finales
        b_es_final = estado_b in afd_b.finales
        if final_si_ambos and a_es_final and b_es_final:
            finales.add(nombre_estado)
        if not final_si_ambos and (a_es_final or b_es_final):
            finales.add(nombre_estado)
    return AFD(nombre, alfabeto, estados, nombre_de_par(par_inicial[0], par_inicial[1]), finales, delta)


def union(primero, segundo, nombre):
    return construccion_producto(primero, segundo, nombre, final_si_ambos=False)


def interseccion(primero, segundo, nombre):
    return construccion_producto(primero, segundo, nombre, final_si_ambos=True)


def complemento(automata, nombre):
    completo = a_afd_completo(automata, automata.alfabeto)
    finales = set()
    for estado in completo.estados:
        if estado not in completo.finales:
            finales.add(estado)
    return AFD(nombre, list(completo.alfabeto), list(completo.estados), completo.inicial, finales, dict(completo.delta))


def copiar_con_prefijo(automata, prefijo):
    afnd = como_afnd(automata)
    estados = []
    for estado in afnd.estados:
        estados.append(prefijo + estado)
    finales = set()
    for estado in afnd.finales:
        finales.add(prefijo + estado)
    delta = {}
    for (origen, simbolo), destinos in afnd.delta.items():
        nuevos_destinos = set()
        for destino in destinos:
            nuevos_destinos.add(prefijo + destino)
        delta[(prefijo + origen, simbolo)] = nuevos_destinos
    return estados, prefijo + afnd.inicial, finales, delta


def agregar_epsilon(delta, origen, destino):
    clave = (origen, None)
    if clave not in delta:
        delta[clave] = set()
    delta[clave].add(destino)


def concatenar(primero, segundo, nombre):
    estados_a, inicial_a, finales_a, delta_a = copiar_con_prefijo(primero, "1.")
    estados_b, inicial_b, finales_b, delta_b = copiar_con_prefijo(segundo, "2.")
    delta = {}
    delta.update(delta_a)
    delta.update(delta_b)
    for final in finales_a:
        agregar_epsilon(delta, final, inicial_b)
    alfabeto = unir_alfabetos(primero, segundo)
    return AFND(nombre, alfabeto, estados_a + estados_b, inicial_a, finales_b, delta)


def estrella(automata, nombre):
    estados, inicial, finales, delta = copiar_con_prefijo(automata, "1.")
    nuevo_inicial = ESTADO_INICIAL_DE_ESTRELLA
    agregar_epsilon(delta, nuevo_inicial, inicial)
    for final in finales:
        agregar_epsilon(delta, final, nuevo_inicial)
    return AFND(nombre, list(automata.alfabeto), [nuevo_inicial] + estados, nuevo_inicial, {nuevo_inicial}, delta)


OPERACIONES = {
    "union": union,
    "interseccion": interseccion,
    "concatenar": concatenar,
    "complemento": complemento,
    "estrella": estrella,
}

TIPO_RESULTANTE = {
    "union": "afd",
    "interseccion": "afd",
    "complemento": "afd",
    "concatenar": "afnd",
    "estrella": "afnd",
}
