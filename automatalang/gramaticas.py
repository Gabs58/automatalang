from dataclasses import dataclass, field

from .automatas import AP, Ejecucion

EPSILON = "ε"
FIN_DE_CADENA = "$"
INICIO_AUMENTADO = "__inicio"


@dataclass
class Gramatica:
    nombre: str
    no_terminales: list
    terminales: list
    inicial: str
    producciones: dict = field(default_factory=dict)
    tipo = "gramatica"

    @property
    def alfabeto(self):
        return self.terminales

    def es_no_terminal(self, simbolo):
        return simbolo in self.producciones

    def todas_las_producciones(self):
        lista = []
        for cabeza in self.no_terminales:
            for cuerpo in self.producciones[cabeza]:
                lista.append((cabeza, cuerpo))
        return lista

    def ejecutar(self, cadena):
        if pertenece(self, cadena):
            return Ejecucion(True, [], "la gramatica genera la cadena")
        return Ejecucion(False, [], "la gramatica no genera la cadena")


def texto_cuerpo(cuerpo):
    if len(cuerpo) == 0:
        return EPSILON
    return " ".join(cuerpo)


def texto_produccion(cabeza, cuerpo):
    return f"{cabeza} -> {texto_cuerpo(cuerpo)}"


def calcular_anulables(gramatica):
    anulables = set()
    hubo_cambios = True
    while hubo_cambios:
        hubo_cambios = False
        for cabeza, cuerpo in gramatica.todas_las_producciones():
            if cabeza in anulables:
                continue
            todos_anulables = True
            for simbolo in cuerpo:
                if simbolo not in anulables:
                    todos_anulables = False
                    break
            if todos_anulables:
                anulables.add(cabeza)
                hubo_cambios = True
    return anulables


def calcular_generadores(gramatica):
    generadores = set()
    hubo_cambios = True
    while hubo_cambios:
        hubo_cambios = False
        for cabeza, cuerpo in gramatica.todas_las_producciones():
            if cabeza in generadores:
                continue
            todos_generan = True
            for simbolo in cuerpo:
                if gramatica.es_no_terminal(simbolo) and simbolo not in generadores:
                    todos_generan = False
                    break
            if todos_generan:
                generadores.add(cabeza)
                hubo_cambios = True
    return generadores


def calcular_alcanzables(gramatica):
    alcanzables = {gramatica.inicial}
    pendientes = [gramatica.inicial]
    while pendientes:
        actual = pendientes.pop()
        for cuerpo in gramatica.producciones[actual]:
            for simbolo in cuerpo:
                if gramatica.es_no_terminal(simbolo) and simbolo not in alcanzables:
                    alcanzables.add(simbolo)
                    pendientes.append(simbolo)
    return alcanzables


def no_terminales_con_recursion_izquierda(gramatica):
    anulables = calcular_anulables(gramatica)
    vecinos_por_la_izquierda = {}
    for cabeza in gramatica.no_terminales:
        vecinos_por_la_izquierda[cabeza] = set()
    for cabeza, cuerpo in gramatica.todas_las_producciones():
        for simbolo in cuerpo:
            if gramatica.es_no_terminal(simbolo):
                vecinos_por_la_izquierda[cabeza].add(simbolo)
            if simbolo not in anulables:
                break
    recursivos = []
    for no_terminal in gramatica.no_terminales:
        if puede_llegar_a(no_terminal, no_terminal, vecinos_por_la_izquierda):
            recursivos.append(no_terminal)
    return recursivos


def puede_llegar_a(origen, objetivo, vecinos):
    visitados = set()
    pendientes = list(vecinos[origen])
    while pendientes:
        actual = pendientes.pop()
        if actual == objetivo:
            return True
        if actual in visitados:
            continue
        visitados.add(actual)
        for siguiente in vecinos[actual]:
            pendientes.append(siguiente)
    return False


def primeros_de_secuencia(secuencia, primeros, gramatica):
    resultado = set()
    for simbolo in secuencia:
        if not gramatica.es_no_terminal(simbolo):
            resultado.add(simbolo)
            return resultado
        for terminal in primeros[simbolo]:
            if terminal != EPSILON:
                resultado.add(terminal)
        if EPSILON not in primeros[simbolo]:
            return resultado
    resultado.add(EPSILON)
    return resultado


def calcular_primeros(gramatica):
    primeros = {}
    for no_terminal in gramatica.no_terminales:
        primeros[no_terminal] = set()
    hubo_cambios = True
    while hubo_cambios:
        hubo_cambios = False
        for cabeza, cuerpo in gramatica.todas_las_producciones():
            nuevos = primeros_de_secuencia(cuerpo, primeros, gramatica)
            if not nuevos.issubset(primeros[cabeza]):
                primeros[cabeza].update(nuevos)
                hubo_cambios = True
    return primeros


def calcular_siguientes(gramatica, primeros):
    siguientes = {}
    for no_terminal in gramatica.no_terminales:
        siguientes[no_terminal] = set()
    siguientes[gramatica.inicial].add(FIN_DE_CADENA)
    hubo_cambios = True
    while hubo_cambios:
        hubo_cambios = False
        for cabeza, cuerpo in gramatica.todas_las_producciones():
            for posicion, simbolo in enumerate(cuerpo):
                if not gramatica.es_no_terminal(simbolo):
                    continue
                resto = cuerpo[posicion + 1:]
                primeros_del_resto = primeros_de_secuencia(resto, primeros, gramatica)
                nuevos = primeros_del_resto - {EPSILON}
                if EPSILON in primeros_del_resto:
                    nuevos = nuevos | siguientes[cabeza]
                if not nuevos.issubset(siguientes[simbolo]):
                    siguientes[simbolo].update(nuevos)
                    hubo_cambios = True
    return siguientes


@dataclass
class AnalisisLL1:
    anulables: set
    primeros: dict
    siguientes: dict
    tabla: dict
    conflictos: list

    @property
    def es_ll1(self):
        return len(self.conflictos) == 0


def analizar_ll1(gramatica):
    primeros = calcular_primeros(gramatica)
    siguientes = calcular_siguientes(gramatica, primeros)
    tabla = {}
    for cabeza, cuerpo in gramatica.todas_las_producciones():
        primeros_del_cuerpo = primeros_de_secuencia(cuerpo, primeros, gramatica)
        columnas = primeros_del_cuerpo - {EPSILON}
        if EPSILON in primeros_del_cuerpo:
            columnas = columnas | siguientes[cabeza]
        for terminal in columnas:
            if (cabeza, terminal) not in tabla:
                tabla[(cabeza, terminal)] = []
            if cuerpo not in tabla[(cabeza, terminal)]:
                tabla[(cabeza, terminal)].append(cuerpo)
    conflictos = []
    for (cabeza, terminal), cuerpos in tabla.items():
        if len(cuerpos) > 1:
            conflictos.append((cabeza, terminal, cuerpos))
    return AnalisisLL1(calcular_anulables(gramatica), primeros, siguientes, tabla, conflictos)


def analizar_predictivo(gramatica, tabla, cadena):
    entrada = list(cadena) + [FIN_DE_CADENA]
    pila = [FIN_DE_CADENA, gramatica.inicial]
    posicion = 0
    pasos = []
    while True:
        tope = pila[-1]
        actual = entrada[posicion]
        estado = f"{' '.join(pila):<24} {''.join(entrada[posicion:]):>12}   "
        if tope == FIN_DE_CADENA and actual == FIN_DE_CADENA:
            pasos.append(estado + "aceptar")
            return Ejecucion(True, pasos, "la cadena es valida segun la tabla LL(1)")
        if not gramatica.es_no_terminal(tope):
            if tope == actual:
                pasos.append(estado + f"coincide '{actual}'")
                pila.pop()
                posicion += 1
                continue
            pasos.append(estado + f"error: se esperaba '{tope}'")
            return Ejecucion(False, pasos, f"se esperaba '{tope}' en la posicion {posicion} y llego '{actual}'")
        cuerpos = tabla.get((tope, actual))
        if not cuerpos:
            pasos.append(estado + f"error: M[{tope}, {actual}] esta vacia")
            return Ejecucion(False, pasos, f"no hay produccion de {tope} que empiece con '{actual}' (posicion {posicion})")
        cuerpo = cuerpos[0]
        pasos.append(estado + texto_produccion(tope, cuerpo))
        pila.pop()
        for simbolo in reversed(cuerpo):
            pila.append(simbolo)


def pertenece(gramatica, cadena):
    anulables = calcular_anulables(gramatica)
    columnas = []
    vistos = []
    for _ in range(len(cadena) + 1):
        columnas.append([])
        vistos.append(set())

    def agregar(indice, item):
        if item not in vistos[indice]:
            vistos[indice].add(item)
            columnas[indice].append(item)

    item_inicial = (INICIO_AUMENTADO, (gramatica.inicial,), 0, 0)
    agregar(0, item_inicial)
    for indice in range(len(cadena) + 1):
        revisados = 0
        while revisados < len(columnas[indice]):
            cabeza, cuerpo, punto, origen = columnas[indice][revisados]
            revisados += 1
            if punto < len(cuerpo):
                siguiente = cuerpo[punto]
                if gramatica.es_no_terminal(siguiente):
                    for alternativa in gramatica.producciones[siguiente]:
                        agregar(indice, (siguiente, alternativa, 0, indice))
                    if siguiente in anulables:
                        agregar(indice, (cabeza, cuerpo, punto + 1, origen))
                elif indice < len(cadena) and cadena[indice] == siguiente:
                    agregar(indice + 1, (cabeza, cuerpo, punto + 1, origen))
            else:
                for anterior in list(columnas[origen]):
                    cabeza_anterior, cuerpo_anterior, punto_anterior, origen_anterior = anterior
                    if punto_anterior < len(cuerpo_anterior) and cuerpo_anterior[punto_anterior] == cabeza:
                        agregar(indice, (cabeza_anterior, cuerpo_anterior, punto_anterior + 1, origen_anterior))
    item_final = (INICIO_AUMENTADO, (gramatica.inicial,), 1, 0)
    return item_final in vistos[len(cadena)]


def a_automata_de_pila(gramatica, nombre):
    fondo = "Z0"
    pila = [fondo] + gramatica.no_terminales + gramatica.terminales
    delta = {}
    delta[("inicio", None, fondo)] = [("ciclo", (gramatica.inicial, fondo))]
    for cabeza, cuerpo in gramatica.todas_las_producciones():
        clave = ("ciclo", None, cabeza)
        if clave not in delta:
            delta[clave] = []
        delta[clave].append(("ciclo", tuple(cuerpo)))
    for terminal in gramatica.terminales:
        delta[("ciclo", terminal, terminal)] = [("ciclo", ())]
    delta[("ciclo", None, fondo)] = [("fin", (fondo,))]
    estados = ["inicio", "ciclo", "fin"]
    return AP(nombre, list(gramatica.terminales), estados, "inicio", {"fin"}, pila, fondo, False, delta)
