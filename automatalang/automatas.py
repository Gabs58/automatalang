from collections import deque
from dataclasses import dataclass, field

LIMITE_PASOS_TURING = 10000
PASOS_MOSTRADOS_SI_NO_SE_DETIENE = 50
MOVIMIENTOS_TURING = {"I": -1, "D": 1, "N": 0}


@dataclass
class Ejecucion:
    acepta: bool
    pasos: list = field(default_factory=list)
    detalle: str = ""


def formatear_conjunto(estados, orden):
    if len(estados) == 0:
        return "∅"
    ordenados = sorted(estados, key=orden.index)
    return "{" + ",".join(ordenados) + "}"


@dataclass
class Automata:
    nombre: str
    alfabeto: list
    estados: list
    inicial: str
    finales: set
    tipo = ""


@dataclass
class AFD(Automata):
    delta: dict = field(default_factory=dict)
    tipo = "afd"

    def ejecutar(self, cadena):
        actual = self.inicial
        pasos = [f"inicio en {actual}"]
        for posicion, simbolo in enumerate(cadena):
            siguiente = self.delta.get((actual, simbolo))
            if siguiente is None:
                pasos.append(f"δ({actual}, {simbolo}) no esta definida")
                return Ejecucion(False, pasos, f"se bloquea en {actual} leyendo '{simbolo}' (posicion {posicion})")
            pasos.append(f"δ({actual}, {simbolo}) = {siguiente}")
            actual = siguiente
        if actual in self.finales:
            return Ejecucion(True, pasos, f"termina en {actual}, final")
        return Ejecucion(False, pasos, f"termina en {actual}, no final")

    def transiciones(self):
        lista = []
        for (origen, simbolo), destino in self.delta.items():
            lista.append((origen, simbolo, destino))
        return lista


@dataclass
class AFND(Automata):
    delta: dict = field(default_factory=dict)
    tipo = "afnd"

    def clausura(self, estados):
        clausura = set(estados)
        pendientes = list(estados)
        while pendientes:
            estado = pendientes.pop()
            for destino in self.delta.get((estado, None), set()):
                if destino not in clausura:
                    clausura.add(destino)
                    pendientes.append(destino)
        return clausura

    def mover(self, estados, simbolo):
        destinos = set()
        for estado in estados:
            destinos.update(self.delta.get((estado, simbolo), set()))
        return destinos

    def ejecutar(self, cadena):
        actuales = self.clausura({self.inicial})
        pasos = [f"inicio: clausura-ε({self.inicial}) = {formatear_conjunto(actuales, self.estados)}"]
        for simbolo in cadena:
            actuales = self.clausura(self.mover(actuales, simbolo))
            pasos.append(f"leer '{simbolo}' -> {formatear_conjunto(actuales, self.estados)}")
            if len(actuales) == 0:
                return Ejecucion(False, pasos, "no quedan estados activos")
        alcanzados = actuales & self.finales
        if len(alcanzados) > 0:
            return Ejecucion(True, pasos, f"estados finales alcanzados: {formatear_conjunto(alcanzados, self.estados)}")
        return Ejecucion(False, pasos, "ningun estado activo es final")

    def es_determinista(self):
        for (_, simbolo), destinos in self.delta.items():
            if simbolo is None or len(destinos) != 1:
                return False
        return True

    def transiciones(self):
        lista = []
        for (origen, simbolo), destinos in self.delta.items():
            lectura = "ε" if simbolo is None else simbolo
            for destino in sorted(destinos, key=self.estados.index):
                lista.append((origen, lectura, destino))
        return lista


@dataclass
class AP(Automata):
    pila: list = field(default_factory=list)
    fondo: str = "Z"
    por_pila_vacia: bool = False
    delta: dict = field(default_factory=dict)
    tipo = "ap"

    def texto_pila(self, simbolos):
        if len(simbolos) == 0:
            return "ε"
        for simbolo in simbolos:
            if len(simbolo) > 1:
                return " ".join(simbolos)
        return "".join(simbolos)

    def ejecutar(self, cadena):
        inicial = (self.inicial, 0, (self.fondo,))
        anterior = {inicial: None}
        cola = deque([inicial])
        limite_pila = 2 * len(cadena) + 2 * len(self.estados) + 10
        while cola:
            configuracion = cola.popleft()
            if self.acepta_configuracion(configuracion, cadena):
                camino = self.reconstruir_camino(configuracion, anterior, cadena)
                return Ejecucion(True, camino, self.detalle_de_aceptacion(configuracion))
            for siguiente in self.sucesores(configuracion, cadena):
                if siguiente in anterior or len(siguiente[2]) > limite_pila:
                    continue
                anterior[siguiente] = configuracion
                cola.append(siguiente)
        detalle = f"ninguna rama acepta ({len(anterior)} configuraciones exploradas)"
        return Ejecucion(False, [self.formatear(inicial, cadena)], detalle)

    def acepta_configuracion(self, configuracion, cadena):
        estado, posicion, pila = configuracion
        if posicion != len(cadena):
            return False
        if self.por_pila_vacia:
            return len(pila) == 0
        return estado in self.finales

    def sucesores(self, configuracion, cadena):
        estado, posicion, pila = configuracion
        resultado = []
        if len(pila) == 0:
            return resultado
        tope = pila[0]
        resto = pila[1:]
        lecturas = [None]
        if posicion < len(cadena):
            lecturas.append(cadena[posicion])
        for lectura in lecturas:
            for destino, apilar in self.delta.get((estado, lectura, tope), []):
                nueva_posicion = posicion
                if lectura is not None:
                    nueva_posicion = posicion + 1
                resultado.append((destino, nueva_posicion, tuple(apilar) + resto))
        return resultado

    def detalle_de_aceptacion(self, configuracion):
        if self.por_pila_vacia:
            return "acepta por pila vacia"
        return f"acepta en el estado final {configuracion[0]}"

    def formatear(self, configuracion, cadena):
        estado, posicion, pila = configuracion
        resto = cadena[posicion:]
        if resto == "":
            resto = "ε"
        return f"({estado}, {resto}, {self.texto_pila(pila)})"

    def reconstruir_camino(self, configuracion, anterior, cadena):
        camino = []
        while configuracion is not None:
            camino.append(self.formatear(configuracion, cadena))
            configuracion = anterior[configuracion]
        camino.reverse()
        return camino

    def transiciones(self):
        lista = []
        for (origen, lectura, tope), opciones in self.delta.items():
            texto_lectura = "ε" if lectura is None else lectura
            for destino, apilar in opciones:
                lista.append((origen, f"{texto_lectura}, {tope} / {self.texto_pila(apilar)}", destino))
        return lista


@dataclass
class MT(Automata):
    cinta: list = field(default_factory=list)
    blanco: str = "_"
    delta: dict = field(default_factory=dict)
    tipo = "mt"

    def ejecutar(self, cadena):
        cinta = {}
        for posicion, simbolo in enumerate(cadena):
            cinta[posicion] = simbolo
        cabeza = 0
        estado = self.inicial
        pasos = [self.formatear(estado, cinta, cabeza)]
        for _ in range(LIMITE_PASOS_TURING):
            if estado in self.finales:
                return Ejecucion(True, pasos, f"se detiene en el estado final {estado}; cinta: {self.contenido(cinta)}")
            simbolo = cinta.get(cabeza, self.blanco)
            accion = self.delta.get((estado, simbolo))
            if accion is None:
                return Ejecucion(False, pasos, f"se detiene en {estado} (no final) leyendo '{simbolo}'; cinta: {self.contenido(cinta)}")
            estado, escrito, movimiento = accion
            cinta[cabeza] = escrito
            cabeza = cabeza + MOVIMIENTOS_TURING[movimiento]
            pasos.append(self.formatear(estado, cinta, cabeza))
        return Ejecucion(False, pasos[:PASOS_MOSTRADOS_SI_NO_SE_DETIENE], f"no se detuvo en {LIMITE_PASOS_TURING} pasos")

    def contenido(self, cinta):
        ocupadas = []
        for posicion, simbolo in cinta.items():
            if simbolo != self.blanco:
                ocupadas.append(posicion)
        if len(ocupadas) == 0:
            return self.blanco
        texto = ""
        for posicion in range(min(ocupadas), max(ocupadas) + 1):
            texto += cinta.get(posicion, self.blanco)
        return texto

    def formatear(self, estado, cinta, cabeza):
        posiciones = list(cinta.keys()) + [cabeza]
        celdas = []
        for posicion in range(min(posiciones), max(posiciones) + 1):
            simbolo = cinta.get(posicion, self.blanco)
            if posicion == cabeza:
                celdas.append(f"[{estado}]{simbolo}")
            else:
                celdas.append(simbolo)
        return " ".join(celdas)

    def transiciones(self):
        lista = []
        for (origen, leido), (destino, escrito, movimiento) in self.delta.items():
            lista.append((origen, f"{leido} / {escrito}, {movimiento}", destino))
        return lista
