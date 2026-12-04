import difflib
from dataclasses import dataclass, field

from .algoritmos import alcanzables, productivos
from .automatas import AFD, AFND, AP, MT, MOVIMIENTOS_TURING
from .chequeos import ap_es_determinista, cadenas_repetidas, estados_que_nunca_se_detienen, pares_de_estados_equivalentes
from .errores import Diagnostico
from .gramaticas import (
    Gramatica,
    analizar_ll1,
    calcular_alcanzables,
    calcular_generadores,
    no_terminales_con_recursion_izquierda,
    texto_produccion,
)
from .operaciones import TIPO_RESULTANTE
from .parser.AutomataLangParser import AutomataLangParser
from .parser.AutomataLangVisitor import AutomataLangVisitor
from .regex import construir_desde_regex

TIPOS_FINITOS = ["afd", "afnd"]
NOMBRES_DE_TIPO = {
    "afd": "automata finito determinista",
    "afnd": "automata finito no determinista",
    "ap": "automata de pila",
    "mt": "maquina de Turing",
    "gramatica": "gramatica libre de contexto",
}
PROPIEDADES_OBLIGATORIAS = {
    "afd": ["alfabeto", "estados", "inicial", "finales", "transiciones"],
    "afnd": ["alfabeto", "estados", "inicial", "finales", "transiciones"],
    "ap": ["alfabeto", "estados", "inicial", "pila", "fondo", "transiciones"],
    "mt": ["alfabeto", "cinta", "blanco", "estados", "inicial", "finales", "transiciones"],
}
TIPO_DUENO_DE_PROPIEDAD = {
    "pila": "ap",
    "fondo": "ap",
    "acepta": "ap",
    "cinta": "mt",
    "blanco": "mt",
}
FORMA_DE_TRANSICION = {
    "afd": "(q, a) -> p",
    "afnd": "(q, a) -> {p1, p2}  o  (q, ε) -> p",
    "ap": "(q, a, X) -> (p, γ)",
    "mt": "(q, a) -> (p, b, D|I|N)",
}
MAXIMO_FALTANTES_LISTADOS = 6


@dataclass
class Simbolo:
    nombre: str
    tipo: str
    alfabeto: list
    linea: int
    automata: object = None
    es_ll1: bool = True
    conflicto: str = ""


@dataclass
class Instruccion:
    operacion: str
    linea: int
    argumentos: dict = field(default_factory=dict)


class ContextoDefinicion:
    def __init__(self, tipo, nombre):
        self.tipo = tipo
        self.nombre = nombre
        self.propiedades = {}
        self.estados = []
        self.alfabeto = []
        self.valido = True


def tipos_que_acepta_la_transicion(transicion):
    if isinstance(transicion, AutomataLangParser.TransicionFinitaContext):
        return TIPOS_FINITOS
    if isinstance(transicion, AutomataLangParser.TransicionPilaContext):
        return ["ap"]
    return ["mt"]


def unir_sin_repetir(primera, segunda):
    resultado = list(primera)
    for elemento in segunda:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado


def sugerencia_para(nombre, opciones):
    parecidos = difflib.get_close_matches(nombre, opciones, n=1)
    if parecidos:
        return f"; ¿quisiste decir '{parecidos[0]}'?"
    return ""


class AnalizadorSemantico(AutomataLangVisitor):
    def __init__(self):
        self.tabla = {}
        self.diagnosticos = []
        self.instrucciones = []

    @property
    def errores(self):
        lista = []
        for diagnostico in self.diagnosticos:
            if diagnostico.gravedad == "error":
                lista.append(diagnostico)
        return lista

    def reportar(self, gravedad, nodo, mensaje):
        if hasattr(nodo, "start"):
            token = nodo.start
        else:
            token = nodo.symbol
        self.diagnosticos.append(Diagnostico(gravedad, token.line, token.column, mensaje))

    def error(self, nodo, mensaje, definicion=None):
        self.reportar("error", nodo, mensaje)
        if definicion is not None:
            definicion.valido = False

    def advertencia(self, nodo, mensaje):
        self.reportar("advertencia", nodo, mensaje)

    def nota(self, nodo, mensaje):
        self.reportar("nota", nodo, mensaje)

    def visitPrograma(self, ctx):
        for sentencia in ctx.sentencia():
            self.visit(sentencia)
        return self.instrucciones

    def declarar(self, nodo_nombre, tipo, alfabeto, automata=None):
        nombre = nodo_nombre.getText()
        if nombre in self.tabla:
            linea_anterior = self.tabla[nombre].linea
            self.error(nodo_nombre, f"'{nombre}' ya fue declarado en la linea {linea_anterior}")
            return None
        simbolo = Simbolo(nombre, tipo, alfabeto, nodo_nombre.symbol.line, automata)
        self.tabla[nombre] = simbolo
        return simbolo

    def buscar(self, nodo_nombre, tipos_permitidos=None, pista=""):
        nombre = nodo_nombre.getText()
        if nombre not in self.tabla:
            self.error(nodo_nombre, f"'{nombre}' no ha sido declarado{sugerencia_para(nombre, list(self.tabla))}")
            return None
        simbolo = self.tabla[nombre]
        if tipos_permitidos is not None and simbolo.tipo not in tipos_permitidos:
            esperado = " o ".join(sorted(tipos_permitidos))
            self.error(nodo_nombre, f"'{nombre}' es un {simbolo.tipo} y esta operacion requiere un {esperado}{pista}")
            return None
        return simbolo

    def texto_simbolo(self, ctx, definicion=None):
        texto = ctx.getText()
        if ctx.CARACTER() is not None:
            texto = texto[1:-1]
        if len(texto) != 1:
            self.error(ctx, f"el simbolo '{texto}' debe tener un solo caracter (usa comillas para caracteres especiales)", definicion)
        return texto

    def lista_de_simbolos(self, ctx, definicion, que):
        resultado = []
        for simbolo_ctx in ctx.simbolo():
            simbolo = self.texto_simbolo(simbolo_ctx, definicion)
            if simbolo in resultado:
                self.advertencia(simbolo_ctx, f"el simbolo '{simbolo}' esta repetido en {que}")
            else:
                resultado.append(simbolo)
        return resultado

    def lista_de_estados(self, ctx, que):
        resultado = []
        for nodo in ctx.ID():
            estado = nodo.getText()
            if estado in resultado:
                self.advertencia(nodo, f"el estado '{estado}' esta repetido en {que}")
            else:
                resultado.append(estado)
        return resultado

    def visitDefinicionExplicita(self, ctx):
        tipo = ctx.tipoAutomata().getText()
        nombre = ctx.ID().getText()
        definicion = ContextoDefinicion(tipo, nombre)
        for propiedad in ctx.propiedad():
            clave = propiedad.getChild(0).getText()
            if clave in definicion.propiedades:
                self.error(propiedad, f"la propiedad '{clave}' esta definida dos veces en '{nombre}'", definicion)
                continue
            if clave in TIPO_DUENO_DE_PROPIEDAD and TIPO_DUENO_DE_PROPIEDAD[clave] != tipo:
                dueno = TIPO_DUENO_DE_PROPIEDAD[clave]
                self.error(propiedad, f"la propiedad '{clave}' solo aplica a un {dueno}, no a un {tipo}", definicion)
                continue
            definicion.propiedades[clave] = propiedad
        for clave in PROPIEDADES_OBLIGATORIAS[tipo]:
            if clave not in definicion.propiedades:
                self.error(ctx.ID(), f"al {tipo} '{nombre}' le falta la propiedad '{clave}'", definicion)
        automata = None
        if definicion.valido:
            automata = self.construir(definicion)
        if not definicion.valido:
            automata = None
        simbolo = self.declarar(ctx.ID(), tipo, definicion.alfabeto, automata)
        if simbolo is not None and automata is not None:
            self.analizar_estructura(ctx.ID(), automata)
            self.instrucciones.append(Instruccion("definir", ctx.start.line, {"automata": automata}))

    def construir(self, definicion):
        propiedades = definicion.propiedades
        definicion.alfabeto = self.lista_de_simbolos(propiedades["alfabeto"].conjuntoSimbolos(), definicion, "el alfabeto")
        definicion.estados = self.lista_de_estados(propiedades["estados"].conjuntoEstados(), "los estados")
        if len(definicion.estados) == 0:
            self.error(propiedades["estados"], "el conjunto de estados no puede ser vacio", definicion)
        nodo_inicial = propiedades["inicial"].ID()
        inicial = nodo_inicial.getText()
        self.verificar_estado(nodo_inicial, definicion, "estado inicial")
        finales = set()
        if "finales" in propiedades:
            for nodo in propiedades["finales"].conjuntoEstados().ID():
                if self.verificar_estado(nodo, definicion, "estado final"):
                    finales.add(nodo.getText())
        if definicion.tipo == "afd":
            return self.construir_afd(definicion, inicial, finales)
        if definicion.tipo == "afnd":
            return self.construir_afnd(definicion, inicial, finales)
        if definicion.tipo == "ap":
            return self.construir_ap(definicion, inicial, finales)
        return self.construir_mt(definicion, inicial, finales)

    def verificar_estado(self, nodo, definicion, rol):
        estado = nodo.getText()
        if estado in definicion.estados:
            return True
        pista = sugerencia_para(estado, definicion.estados)
        self.error(nodo, f"el {rol} '{estado}' no esta declarado en los estados de '{definicion.nombre}'{pista}", definicion)
        return False

    def verificar_simbolo(self, ctx, simbolo, permitidos, definicion, donde):
        if simbolo in permitidos:
            return True
        listado = ", ".join(permitidos)
        self.error(ctx, f"el simbolo '{simbolo}' no pertenece {donde} de '{definicion.nombre}' {{{listado}}}", definicion)
        return False

    def transiciones_del_tipo(self, definicion):
        validas = []
        for transicion in definicion.propiedades["transiciones"].transicion():
            if definicion.tipo in tipos_que_acepta_la_transicion(transicion):
                validas.append(transicion)
            else:
                forma = FORMA_DE_TRANSICION[definicion.tipo]
                self.error(transicion, f"transicion con forma incorrecta para un {definicion.tipo}; se escribe {forma}", definicion)
        return validas

    def simbolos_de_entrada(self, entrada_ctx, definicion, permite_epsilon):
        if entrada_ctx.EPSILON() is not None:
            if not permite_epsilon:
                self.error(entrada_ctx, f"un {definicion.tipo} no admite transiciones ε", definicion)
                return []
            return [(entrada_ctx, None)]
        if entrada_ctx.conjuntoSimbolos() is not None:
            nodos = entrada_ctx.conjuntoSimbolos().simbolo()
        else:
            nodos = [entrada_ctx.simbolo()]
        resultado = []
        for nodo in nodos:
            simbolo = self.texto_simbolo(nodo, definicion)
            if self.verificar_simbolo(nodo, simbolo, definicion.alfabeto, definicion, "al alfabeto"):
                resultado.append((nodo, simbolo))
        return resultado

    def destino_unico(self, destino_ctx, definicion):
        if destino_ctx.conjuntoEstados() is None:
            return destino_ctx.ID()
        destinos = destino_ctx.conjuntoEstados().ID()
        if len(destinos) != 1:
            self.error(destino_ctx, "un AFD tiene exactamente un destino por transicion; si necesitas varios, declara un afnd", definicion)
            return None
        return destinos[0]

    def construir_afd(self, definicion, inicial, finales):
        delta = {}
        linea_de_cada_transicion = {}
        for transicion in self.transiciones_del_tipo(definicion):
            origen_valido = self.verificar_estado(transicion.ID(), definicion, "estado")
            destino_nodo = self.destino_unico(transicion.destino(), definicion)
            if destino_nodo is None:
                continue
            destino_valido = self.verificar_estado(destino_nodo, definicion, "estado destino")
            origen = transicion.ID().getText()
            destino = destino_nodo.getText()
            for nodo, simbolo in self.simbolos_de_entrada(transicion.entrada(), definicion, False):
                if not origen_valido or not destino_valido:
                    continue
                clave = (origen, simbolo)
                if clave not in delta:
                    delta[clave] = destino
                    linea_de_cada_transicion[clave] = nodo.start.line
                elif delta[clave] != destino:
                    linea = linea_de_cada_transicion[clave]
                    self.error(nodo, f"no determinismo: δ({origen}, {simbolo}) ya va a {delta[clave]} (linea {linea}); aqui va a {destino}", definicion)
                else:
                    self.advertencia(nodo, f"la transicion δ({origen}, {simbolo}) = {destino} esta repetida")
        afd = AFD(definicion.nombre, definicion.alfabeto, definicion.estados, inicial, finales, delta)
        if definicion.valido:
            self.avisar_si_esta_incompleto(definicion, delta)
        return afd

    def avisar_si_esta_incompleto(self, definicion, delta):
        faltantes = []
        for estado in definicion.estados:
            for simbolo in definicion.alfabeto:
                if (estado, simbolo) not in delta:
                    faltantes.append(f"δ({estado}, {simbolo})")
        if len(faltantes) == 0:
            return
        listado = ", ".join(faltantes[:MAXIMO_FALTANTES_LISTADOS])
        if len(faltantes) > MAXIMO_FALTANTES_LISTADOS:
            listado += " ..."
        nodo = definicion.propiedades["transiciones"]
        self.advertencia(nodo, f"el AFD '{definicion.nombre}' esta incompleto ({len(faltantes)} transiciones sin definir: {listado}); esas lecturas rechazan la cadena")

    def construir_afnd(self, definicion, inicial, finales):
        delta = {}
        for transicion in self.transiciones_del_tipo(definicion):
            origen_valido = self.verificar_estado(transicion.ID(), definicion, "estado")
            destino_ctx = transicion.destino()
            if destino_ctx.conjuntoEstados() is not None:
                nodos_destino = destino_ctx.conjuntoEstados().ID()
            else:
                nodos_destino = [destino_ctx.ID()]
            destinos = set()
            for nodo in nodos_destino:
                if self.verificar_estado(nodo, definicion, "estado destino"):
                    destinos.add(nodo.getText())
            for _, simbolo in self.simbolos_de_entrada(transicion.entrada(), definicion, True):
                if not origen_valido:
                    continue
                clave = (transicion.ID().getText(), simbolo)
                if clave not in delta:
                    delta[clave] = set()
                delta[clave].update(destinos)
        afnd = AFND(definicion.nombre, definicion.alfabeto, definicion.estados, inicial, finales, delta)
        if definicion.valido and afnd.es_determinista():
            self.nota(definicion.propiedades["transiciones"], f"'{definicion.nombre}' no usa no determinismo ni ε; podria declararse como afd")
        return afnd

    def construir_ap(self, definicion, inicial, finales):
        propiedades = definicion.propiedades
        pila = self.lista_de_simbolos(propiedades["pila"].conjuntoSimbolos(), definicion, "el alfabeto de pila")
        fondo_ctx = propiedades["fondo"].simbolo()
        fondo = self.texto_simbolo(fondo_ctx, definicion)
        self.verificar_simbolo(fondo_ctx, fondo, pila, definicion, "al alfabeto de pila")
        por_pila_vacia = False
        if "acepta" in propiedades:
            por_pila_vacia = propiedades["acepta"].criterioAceptacion().getText() == "pilavacia"
        if not por_pila_vacia and len(finales) == 0:
            self.error(propiedades["estados"], f"el AP '{definicion.nombre}' acepta por estado final pero no tiene finales", definicion)
        delta = {}
        for transicion in self.transiciones_del_tipo(definicion):
            origen_nodo = transicion.ID(0)
            destino_nodo = transicion.ID(1)
            origen_valido = self.verificar_estado(origen_nodo, definicion, "estado")
            destino_valido = self.verificar_estado(destino_nodo, definicion, "estado destino")
            tope = self.texto_simbolo(transicion.simbolo(), definicion)
            tope_valido = self.verificar_simbolo(transicion.simbolo(), tope, pila, definicion, "al alfabeto de pila")
            apilar = self.secuencia_de_pila(transicion.secuenciaPila(), pila, definicion)
            todo_valido = origen_valido and destino_valido and tope_valido and apilar is not None
            for _, lectura in self.simbolos_de_entrada(transicion.entrada(), definicion, True):
                if not todo_valido:
                    continue
                clave = (origen_nodo.getText(), lectura, tope)
                if clave not in delta:
                    delta[clave] = []
                delta[clave].append((destino_nodo.getText(), apilar))
        return AP(definicion.nombre, definicion.alfabeto, definicion.estados, inicial, finales, pila, fondo, por_pila_vacia, delta)

    def secuencia_de_pila(self, ctx, pila, definicion):
        if ctx.EPSILON() is not None:
            return ()
        simbolos = []
        for nodo in ctx.simbolo():
            texto = nodo.getText().strip("'")
            for caracter in texto:
                if not self.verificar_simbolo(nodo, caracter, pila, definicion, "al alfabeto de pila"):
                    return None
                simbolos.append(caracter)
        return tuple(simbolos)

    def construir_mt(self, definicion, inicial, finales):
        propiedades = definicion.propiedades
        cinta = self.lista_de_simbolos(propiedades["cinta"].conjuntoSimbolos(), definicion, "el alfabeto de cinta")
        blanco_ctx = propiedades["blanco"].simbolo()
        blanco = self.texto_simbolo(blanco_ctx, definicion)
        self.verificar_simbolo(blanco_ctx, blanco, cinta, definicion, "al alfabeto de cinta")
        if blanco in definicion.alfabeto:
            self.error(blanco_ctx, f"el blanco '{blanco}' no puede pertenecer al alfabeto de entrada", definicion)
        for simbolo in definicion.alfabeto:
            if simbolo not in cinta:
                self.error(propiedades["alfabeto"], f"el simbolo de entrada '{simbolo}' debe pertenecer tambien al alfabeto de cinta", definicion)
        delta = {}
        for transicion in self.transiciones_del_tipo(definicion):
            if not self.transicion_de_turing_valida(transicion, definicion, cinta):
                continue
            origen = transicion.ID(0).getText()
            leido = transicion.simbolo(0).getText().strip("'")
            if origen in finales:
                self.advertencia(transicion, f"la transicion desde el estado final '{origen}' nunca se usa: la maquina se detiene al llegar a un final")
            clave = (origen, leido)
            if clave in delta:
                self.error(transicion, f"no determinismo: δ({origen}, {leido}) ya esta definida", definicion)
                continue
            escrito = transicion.simbolo(1).getText().strip("'")
            delta[clave] = (transicion.ID(1).getText(), escrito, transicion.ID(2).getText())
        return MT(definicion.nombre, definicion.alfabeto, definicion.estados, inicial, finales, cinta, blanco, delta)

    def transicion_de_turing_valida(self, transicion, definicion, cinta):
        valida = True
        if not self.verificar_estado(transicion.ID(0), definicion, "estado"):
            valida = False
        if not self.verificar_estado(transicion.ID(1), definicion, "estado destino"):
            valida = False
        for nodo in transicion.simbolo():
            simbolo = self.texto_simbolo(nodo, definicion)
            if not self.verificar_simbolo(nodo, simbolo, cinta, definicion, "al alfabeto de cinta"):
                valida = False
        movimiento_nodo = transicion.ID(2)
        if movimiento_nodo.getText() not in MOVIMIENTOS_TURING:
            self.error(movimiento_nodo, f"movimiento '{movimiento_nodo.getText()}' invalido; usa D (derecha), I (izquierda) o N (no mover)", definicion)
            valida = False
        return valida

    def analizar_estructura(self, nodo, automata):
        utiles = alcanzables(automata)
        inalcanzables = []
        for estado in automata.estados:
            if estado not in utiles:
                inalcanzables.append(estado)
        if len(inalcanzables) > 0:
            self.advertencia(nodo, f"estados inalcanzables en '{automata.nombre}': {', '.join(inalcanzables)}")
        if automata.tipo in TIPOS_FINITOS:
            self.revisar_lenguaje_vacio_y_estados_muertos(nodo, automata, utiles)
        if automata.tipo == "afd":
            for primero, segundo in pares_de_estados_equivalentes(automata):
                self.advertencia(nodo, f"los estados {primero} y {segundo} de '{automata.nombre}' son equivalentes; puedes minimizar")
        if automata.tipo == "ap" and ap_es_determinista(automata):
            self.nota(nodo, f"el AP '{automata.nombre}' es determinista")
        if automata.tipo == "mt":
            for estado in estados_que_nunca_se_detienen(automata):
                self.advertencia(nodo, f"desde el estado '{estado}' la maquina '{automata.nombre}' nunca se detiene")

    def revisar_lenguaje_vacio_y_estados_muertos(self, nodo, automata, utiles):
        if len(automata.finales) == 0:
            self.advertencia(nodo, f"'{automata.nombre}' no tiene estados finales: reconoce el lenguaje vacio")
            return
        if automata.finales.isdisjoint(utiles):
            self.advertencia(nodo, f"ningun estado final de '{automata.nombre}' es alcanzable: reconoce el lenguaje vacio")
        vivos = productivos(automata)
        muertos = []
        for estado in automata.estados:
            if estado in utiles and estado not in vivos:
                muertos.append(estado)
        if len(muertos) > 0:
            self.nota(nodo, f"estados sin camino a un final en '{automata.nombre}': {', '.join(muertos)}")

    def visitDefinicionRegex(self, ctx):
        nombre = ctx.ID().getText()
        definicion = ContextoDefinicion("afnd", nombre)
        alfabeto = self.lista_de_simbolos(ctx.conjuntoSimbolos(), definicion, "el alfabeto")
        cadena = ctx.CADENA()
        expresion = cadena.getText()[1:-1]
        afnd, usados, errores = construir_desde_regex(nombre, expresion, alfabeto)
        for error in errores:
            mensaje = error.mensaje.removeprefix("sintactico: ")
            self.error(cadena, f"en la expresion regular, posicion {error.columna + 1}: {mensaje}", definicion)
        for simbolo in usados:
            if simbolo not in alfabeto:
                self.error(cadena, f"la expresion regular usa '{simbolo}', que no pertenece al alfabeto {{{', '.join(alfabeto)}}}", definicion)
        valido = definicion.valido and afnd is not None
        if not valido:
            afnd = None
        simbolo = self.declarar(ctx.ID(), "afnd", alfabeto, afnd)
        if simbolo is not None and valido:
            self.instrucciones.append(Instruccion("definir", ctx.start.line, {"automata": afnd, "regex": expresion}))

    def visitDefinicionGramatica(self, ctx):
        nombre = ctx.ID().getText()
        definicion = ContextoDefinicion("gramatica", nombre)
        no_terminales = self.recolectar_no_terminales(ctx)
        terminales = []
        producciones = {}
        for no_terminal in no_terminales:
            producciones[no_terminal] = []
        for produccion in ctx.produccion():
            cabeza = produccion.ID().getText()
            for alternativa in produccion.alternativa():
                cuerpo = self.cuerpo_de_alternativa(alternativa, no_terminales, terminales, definicion)
                if cuerpo in producciones[cabeza]:
                    self.advertencia(alternativa, f"la produccion {texto_produccion(cabeza, cuerpo)} esta repetida")
                else:
                    producciones[cabeza].append(cuerpo)
        gramatica = None
        if definicion.valido:
            gramatica = Gramatica(nombre, no_terminales, terminales, no_terminales[0], producciones)
        simbolo = self.declarar(ctx.ID(), "gramatica", terminales, gramatica)
        if simbolo is None or gramatica is None:
            return
        self.revisar_gramatica(ctx.ID(), gramatica, simbolo)
        self.instrucciones.append(Instruccion("definir", ctx.start.line, {"automata": gramatica}))

    def recolectar_no_terminales(self, ctx):
        no_terminales = []
        lineas = {}
        for produccion in ctx.produccion():
            nodo = produccion.ID()
            cabeza = nodo.getText()
            if cabeza in no_terminales:
                self.nota(nodo, f"las producciones de {cabeza} continuan aqui (empezaron en la linea {lineas[cabeza]}); se unen")
            else:
                no_terminales.append(cabeza)
                lineas[cabeza] = nodo.symbol.line
        return no_terminales

    def cuerpo_de_alternativa(self, alternativa, no_terminales, terminales, definicion):
        if alternativa.EPSILON() is not None:
            return ()
        cuerpo = []
        for nodo in alternativa.simbolo():
            texto = nodo.getText()
            if nodo.CARACTER() is not None:
                texto = texto[1:-1]
            elif texto in no_terminales:
                cuerpo.append(texto)
                continue
            if len(texto) != 1:
                pista = sugerencia_para(texto, no_terminales)
                self.error(nodo, f"'{texto}' no es un no terminal definido y un terminal debe tener un solo caracter{pista}", definicion)
                continue
            if texto.isupper() and nodo.CARACTER() is None:
                self.nota(nodo, f"'{texto}' se toma como terminal porque no tiene producciones")
            if texto not in terminales:
                terminales.append(texto)
            cuerpo.append(texto)
        return tuple(cuerpo)

    def revisar_gramatica(self, nodo, gramatica, simbolo):
        generadores = calcular_generadores(gramatica)
        if gramatica.inicial not in generadores:
            self.advertencia(nodo, f"el simbolo inicial {gramatica.inicial} no genera ninguna cadena: el lenguaje de '{gramatica.nombre}' es vacio")
        for no_terminal in gramatica.no_terminales:
            if no_terminal not in generadores and no_terminal != gramatica.inicial:
                self.advertencia(nodo, f"el no terminal {no_terminal} de '{gramatica.nombre}' nunca termina de derivar (es inutil)")
        alcanzables_desde_inicial = calcular_alcanzables(gramatica)
        for no_terminal in gramatica.no_terminales:
            if no_terminal not in alcanzables_desde_inicial:
                self.advertencia(nodo, f"el no terminal {no_terminal} de '{gramatica.nombre}' es inalcanzable desde {gramatica.inicial}")
        recursivos = no_terminales_con_recursion_izquierda(gramatica)
        if len(recursivos) > 0:
            self.nota(nodo, f"'{gramatica.nombre}' tiene recursion izquierda en {', '.join(recursivos)}: no puede ser LL(1)")
        analisis = analizar_ll1(gramatica)
        if not analisis.es_ll1:
            cabeza, terminal, cuerpos = analisis.conflictos[0]
            textos = []
            for cuerpo in cuerpos:
                textos.append(texto_produccion(cabeza, cuerpo))
            alternativas = " y ".join(textos)
            simbolo.es_ll1 = False
            simbolo.conflicto = f"conflicto en M[{cabeza}, {terminal}] entre {alternativas}"

    def verificar_cadena(self, nodo_cadena, simbolo):
        cadena = nodo_cadena.getText()[1:-1]
        fuera = []
        for caracter in cadena:
            if caracter not in simbolo.alfabeto and caracter not in fuera:
                fuera.append(caracter)
        if len(fuera) > 0:
            fuera.sort()
            citados = []
            for caracter in fuera:
                citados.append(repr(caracter))
            simbolos_fuera = ", ".join(citados)
            alfabeto = ", ".join(simbolo.alfabeto)
            self.error(nodo_cadena, f"la cadena \"{cadena}\" usa {simbolos_fuera}, fuera del alfabeto de '{simbolo.nombre}' {{{alfabeto}}}")
            return None
        return cadena

    def visitComandoProbar(self, ctx):
        simbolo = self.buscar(ctx.ID())
        if simbolo is None:
            return
        textos = []
        cadenas = []
        hay_invalidas = False
        for nodo in ctx.CADENA():
            textos.append(nodo.getText()[1:-1])
            cadena = self.verificar_cadena(nodo, simbolo)
            if cadena is None:
                hay_invalidas = True
            cadenas.append(cadena)
        for repetida in cadenas_repetidas(textos):
            self.advertencia(ctx, f"la cadena \"{repetida}\" se prueba mas de una vez")
        if not hay_invalidas:
            self.instrucciones.append(Instruccion("probar", ctx.start.line, {"nombre": simbolo.nombre, "cadenas": cadenas}))

    def visitComandoTraza(self, ctx):
        simbolo = self.buscar(ctx.ID())
        if simbolo is None:
            return
        if simbolo.tipo == "gramatica":
            self.error(ctx.ID(), f"'{simbolo.nombre}' es una gramatica; para ver el paso a paso usa: analizar {simbolo.nombre} con ...")
            return
        cadena = self.verificar_cadena(ctx.CADENA(), simbolo)
        if cadena is not None:
            self.instrucciones.append(Instruccion("traza", ctx.start.line, {"nombre": simbolo.nombre, "cadena": cadena}))

    def visitComandoConvertir(self, ctx):
        origen_nodo = ctx.ID(0)
        destino_nodo = ctx.ID(1)
        tipo_destino = ctx.tipoDestino().getText()
        if tipo_destino == "ap":
            simbolo = self.buscar(origen_nodo, ["gramatica"], "; solo las gramaticas se convierten en ap")
        else:
            simbolo = self.buscar(origen_nodo, TIPOS_FINITOS)
        if simbolo is None:
            return
        if simbolo.tipo == "afd":
            self.advertencia(origen_nodo, f"'{simbolo.nombre}' ya es un afd; la conversion produce una copia equivalente")
        if self.declarar(destino_nodo, tipo_destino, simbolo.alfabeto) is not None:
            argumentos = {"origen": simbolo.nombre, "destino": destino_nodo.getText(), "tipo": tipo_destino}
            self.instrucciones.append(Instruccion("convertir", ctx.start.line, argumentos))

    def visitComandoMinimizar(self, ctx):
        origen_nodo = ctx.ID(0)
        destino_nodo = ctx.ID(1)
        pista = ""
        existente = self.tabla.get(origen_nodo.getText())
        if existente is not None and existente.tipo == "afnd":
            pista = f"; primero usa: convertir {origen_nodo.getText()} en afd como ..."
        simbolo = self.buscar(origen_nodo, ["afd"], pista)
        if simbolo is None:
            return
        if self.declarar(destino_nodo, "afd", simbolo.alfabeto) is not None:
            argumentos = {"origen": simbolo.nombre, "destino": destino_nodo.getText()}
            self.instrucciones.append(Instruccion("minimizar", ctx.start.line, argumentos))

    def pista_si_es_gramatica(self, nodo):
        existente = self.tabla.get(nodo.getText())
        if existente is not None and existente.tipo == "gramatica":
            return "; la equivalencia entre gramaticas libres de contexto es indecidible"
        return ""

    def visitComandoEquivalentes(self, ctx):
        primero = self.buscar(ctx.ID(0), TIPOS_FINITOS, self.pista_si_es_gramatica(ctx.ID(0)))
        segundo = self.buscar(ctx.ID(1), TIPOS_FINITOS, self.pista_si_es_gramatica(ctx.ID(1)))
        if primero is None or segundo is None:
            return
        if set(primero.alfabeto) != set(segundo.alfabeto):
            self.advertencia(ctx, f"'{primero.nombre}' y '{segundo.nombre}' tienen alfabetos distintos; se comparan sobre la union")
        argumentos = {"primero": primero.nombre, "segundo": segundo.nombre}
        self.instrucciones.append(Instruccion("equivalentes", ctx.start.line, argumentos))

    def visitComandoGraficar(self, ctx):
        simbolo = self.buscar(ctx.ID())
        if simbolo is None:
            return
        if simbolo.tipo == "gramatica":
            self.error(ctx.ID(), f"una gramatica no se grafica; conviertela primero: convertir {simbolo.nombre} en ap como ...")
            return
        self.instrucciones.append(Instruccion("graficar", ctx.start.line, {"nombre": simbolo.nombre}))

    def visitComandoDescribir(self, ctx):
        simbolo = self.buscar(ctx.ID())
        if simbolo is not None:
            self.instrucciones.append(Instruccion("describir", ctx.start.line, {"nombre": simbolo.nombre}))

    def visitComandoOperacionBinaria(self, ctx):
        operacion = ctx.operacionBinaria().getText()
        primero = self.buscar(ctx.ID(0), TIPOS_FINITOS)
        segundo = self.buscar(ctx.ID(1), TIPOS_FINITOS)
        if primero is None or segundo is None:
            return
        alfabeto = unir_sin_repetir(primero.alfabeto, segundo.alfabeto)
        if self.declarar(ctx.ID(2), TIPO_RESULTANTE[operacion], alfabeto) is None:
            return
        argumentos = {
            "operacion": operacion,
            "operandos": [primero.nombre, segundo.nombre],
            "destino": ctx.ID(2).getText(),
        }
        self.instrucciones.append(Instruccion("operar", ctx.start.line, argumentos))

    def visitComandoOperacionUnaria(self, ctx):
        operacion = ctx.operacionUnaria().getText()
        simbolo = self.buscar(ctx.ID(0), TIPOS_FINITOS)
        if simbolo is None:
            return
        if self.declarar(ctx.ID(1), TIPO_RESULTANTE[operacion], simbolo.alfabeto) is None:
            return
        argumentos = {
            "operacion": operacion,
            "operandos": [simbolo.nombre],
            "destino": ctx.ID(1).getText(),
        }
        self.instrucciones.append(Instruccion("operar", ctx.start.line, argumentos))

    def visitComandoGenerar(self, ctx):
        simbolo = self.buscar(ctx.ID(), TIPOS_FINITOS)
        if simbolo is None:
            return
        archivo = None
        if ctx.CADENA() is not None:
            archivo = ctx.CADENA().getText()[1:-1]
        argumentos = {
            "nombre": simbolo.nombre,
            "lenguaje": ctx.lenguajeDestino().getText(),
            "archivo": archivo,
        }
        self.instrucciones.append(Instruccion("generar", ctx.start.line, argumentos))

    def visitComandoLL1(self, ctx):
        simbolo = self.buscar(ctx.ID(), ["gramatica"])
        if simbolo is not None:
            self.instrucciones.append(Instruccion("ll1", ctx.start.line, {"nombre": simbolo.nombre}))

    def visitComandoAnalizar(self, ctx):
        simbolo = self.buscar(ctx.ID(), ["gramatica"])
        if simbolo is None:
            return
        if not simbolo.es_ll1:
            self.error(ctx.ID(), f"'{simbolo.nombre}' no es LL(1) ({simbolo.conflicto}); el analisis predictivo no se puede aplicar")
            return
        cadena = self.verificar_cadena(ctx.CADENA(), simbolo)
        if cadena is not None:
            self.instrucciones.append(Instruccion("analizar", ctx.start.line, {"nombre": simbolo.nombre, "cadena": cadena}))
