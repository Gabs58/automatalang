from dataclasses import dataclass, field
from pathlib import Path

from .algoritmos import determinizar, diferencia_minima, minimizar
from .automatas import AFD
from .generador import GENERADORES
from .gramaticas import FIN_DE_CADENA, a_automata_de_pila, analizar_ll1, analizar_predictivo, texto_cuerpo
from .graficos import a_dot
from .operaciones import OPERACIONES
from .semantica import NOMBRES_DE_TIPO


@dataclass
class Bloque:
    titulo: str
    linea: int
    lineas: list = field(default_factory=list)
    dot: str | None = None


def mostrar_cadena(cadena):
    if cadena == "":
        return "ε (cadena vacia)"
    return f'"{cadena}"'


def conjunto(elementos):
    return "{" + ", ".join(elementos) + "}"


def formatear_tabla(encabezado, filas):
    anchos = []
    for columna in range(len(encabezado)):
        ancho = len(str(encabezado[columna]))
        for fila in filas:
            ancho = max(ancho, len(str(fila[columna])))
        anchos.append(ancho)
    lineas = []
    for fila in [encabezado] + filas:
        celdas = []
        for columna in range(len(fila)):
            celdas.append(str(fila[columna]).ljust(anchos[columna]))
        lineas.append(" | ".join(celdas).rstrip())
    return lineas


def tabla_afd(afd):
    encabezado = ["", "estado"] + afd.alfabeto
    filas = []
    for estado in afd.estados:
        marca = ""
        if estado == afd.inicial:
            marca += "→"
        if estado in afd.finales:
            marca += "*"
        fila = [marca, estado]
        for simbolo in afd.alfabeto:
            fila.append(afd.delta.get((estado, simbolo), "-"))
        filas.append(fila)
    return formatear_tabla(encabezado, filas)


def reglas_de_transicion(automata):
    if isinstance(automata, AFD):
        return tabla_afd(automata)
    reglas = []
    if automata.tipo == "afnd":
        for (origen, simbolo), destinos in automata.delta.items():
            lectura = "ε" if simbolo is None else simbolo
            ordenados = sorted(destinos, key=automata.estados.index)
            reglas.append(f"δ({origen}, {lectura}) = {conjunto(ordenados)}")
    elif automata.tipo == "ap":
        for (origen, lectura, tope), opciones in automata.delta.items():
            for destino, apilar in opciones:
                texto_lectura = "ε" if lectura is None else lectura
                reglas.append(f"δ({origen}, {texto_lectura}, {tope}) ∋ ({destino}, {automata.texto_pila(apilar)})")
    else:
        for (origen, leido), (destino, escrito, movimiento) in automata.delta.items():
            reglas.append(f"δ({origen}, {leido}) = ({destino}, {escrito}, {movimiento})")
    return reglas


def tabla_ll1(gramatica, analisis):
    columnas = gramatica.terminales + [FIN_DE_CADENA]
    filas = []
    for no_terminal in gramatica.no_terminales:
        fila = [no_terminal]
        for terminal in columnas:
            cuerpos = analisis.tabla.get((no_terminal, terminal), [])
            textos = []
            for cuerpo in cuerpos:
                textos.append(f"{no_terminal}→{texto_cuerpo(cuerpo)}")
            fila.append(" / ".join(textos))
        filas.append(fila)
    return formatear_tabla(["M"] + columnas, filas)


class Interprete:
    def __init__(self):
        self.entorno = {}
        self.bloques = []

    def ejecutar(self, instrucciones):
        for instruccion in instrucciones:
            try:
                self.ejecutar_instruccion(instruccion)
            except NotImplementedError as pendiente:
                self.agregar(f"{instruccion.operacion} (pendiente)", instruccion, [f"⚠ {pendiente}"])
            except KeyError as faltante:
                self.agregar(f"{instruccion.operacion} (omitido)", instruccion, [f"⚠ {faltante.args[0]} no se pudo construir en un paso anterior"])
        return self.bloques

    def ejecutar_instruccion(self, instruccion):
        operacion = instruccion.operacion
        if operacion == "definir":
            self.ejecutar_definir(instruccion)
        elif operacion == "probar":
            self.ejecutar_probar(instruccion)
        elif operacion == "traza":
            self.ejecutar_traza(instruccion)
        elif operacion == "convertir":
            self.ejecutar_convertir(instruccion)
        elif operacion == "minimizar":
            self.ejecutar_minimizar(instruccion)
        elif operacion == "equivalentes":
            self.ejecutar_equivalentes(instruccion)
        elif operacion == "graficar":
            self.ejecutar_graficar(instruccion)
        elif operacion == "describir":
            self.ejecutar_describir(instruccion)
        elif operacion == "operar":
            self.ejecutar_operar(instruccion)
        elif operacion == "generar":
            self.ejecutar_generar(instruccion)
        elif operacion == "ll1":
            self.ejecutar_ll1(instruccion)
        elif operacion == "analizar":
            self.ejecutar_analizar(instruccion)
        else:
            raise ValueError(f"instruccion desconocida: {operacion}")

    def agregar(self, titulo, instruccion, lineas, dot=None):
        self.bloques.append(Bloque(titulo, instruccion.linea, lineas, dot))

    def ejecutar_definir(self, instruccion):
        automata = instruccion.argumentos["automata"]
        self.entorno[automata.nombre] = automata
        if "regex" in instruccion.argumentos:
            lineas = [
                f"expresion: {instruccion.argumentos['regex']}",
                f"construccion de Thompson: {len(automata.estados)} estados, {len(automata.transiciones())} transiciones",
            ]
            self.agregar(f"regex → afnd {automata.nombre}", instruccion, lineas)

    def ejecutar_probar(self, instruccion):
        automata = self.entorno[instruccion.argumentos["nombre"]]
        lineas = []
        for cadena in instruccion.argumentos["cadenas"]:
            ejecucion = automata.ejecutar(cadena)
            veredicto = "ACEPTA " if ejecucion.acepta else "RECHAZA"
            lineas.append(f"{mostrar_cadena(cadena):<22} {veredicto}  {ejecucion.detalle}")
        self.agregar(f"probar {automata.nombre}", instruccion, lineas)

    def ejecutar_traza(self, instruccion):
        automata = self.entorno[instruccion.argumentos["nombre"]]
        cadena = instruccion.argumentos["cadena"]
        ejecucion = automata.ejecutar(cadena)
        lineas = []
        for numero, paso in enumerate(ejecucion.pasos):
            lineas.append(f"{numero:>3}. {paso}")
        resultado = "ACEPTA" if ejecucion.acepta else "RECHAZA"
        lineas.append(f"resultado: {resultado} ({ejecucion.detalle})")
        self.agregar(f"traza {automata.nombre} con {mostrar_cadena(cadena)}", instruccion, lineas)

    def ejecutar_convertir(self, instruccion):
        origen = self.entorno[instruccion.argumentos["origen"]]
        destino = instruccion.argumentos["destino"]
        if instruccion.argumentos["tipo"] == "ap":
            self.convertir_gramatica_en_ap(origen, destino, instruccion)
            return
        afd, equivalencias = determinizar(origen, destino)
        self.entorno[afd.nombre] = afd
        lineas = [f"construccion de subconjuntos: {len(origen.estados)} estados → {len(afd.estados)} estados"]
        for nombre, conjunto_original in equivalencias.items():
            if nombre != conjunto_original:
                lineas.append(f"  {nombre} = {conjunto_original}")
        lineas.append("")
        lineas += tabla_afd(afd)
        self.agregar(f"convertir {origen.nombre} en afd {afd.nombre}", instruccion, lineas, a_dot(afd))

    def convertir_gramatica_en_ap(self, gramatica, destino, instruccion):
        ap = a_automata_de_pila(gramatica, destino)
        self.entorno[ap.nombre] = ap
        lineas = [
            "construccion estandar: el AP simula derivaciones por la izquierda",
            "  - expande un no terminal del tope con una de sus producciones (ε-transicion)",
            "  - consume un terminal cuando coincide con el tope de la pila",
            "",
        ]
        lineas += reglas_de_transicion(ap)
        self.agregar(f"convertir {gramatica.nombre} en ap {ap.nombre}", instruccion, lineas, a_dot(ap))

    def ejecutar_minimizar(self, instruccion):
        origen = self.entorno[instruccion.argumentos["origen"]]
        minimo, clases = minimizar(origen, instruccion.argumentos["destino"])
        self.entorno[minimo.nombre] = minimo
        lineas = [f"particion en clases de equivalencia: {len(origen.estados)} estados → {len(minimo.estados)} estados"]
        hubo_fusiones = False
        for nombre, miembros in clases.items():
            if len(miembros) > 1 or nombre != miembros[0]:
                lineas.append(f"  {nombre} = {conjunto(miembros)}")
                hubo_fusiones = True
        if not hubo_fusiones:
            lineas.append("  el AFD ya era minimo: no hay estados equivalentes")
        lineas.append("")
        lineas += tabla_afd(minimo)
        self.agregar(f"minimizar {origen.nombre} como {minimo.nombre}", instruccion, lineas, a_dot(minimo))

    def ejecutar_equivalentes(self, instruccion):
        primero = self.entorno[instruccion.argumentos["primero"]]
        segundo = self.entorno[instruccion.argumentos["segundo"]]
        testigo = diferencia_minima(primero, segundo)
        if testigo is None:
            lineas = [f"SI: '{primero.nombre}' y '{segundo.nombre}' reconocen el mismo lenguaje"]
        else:
            if primero.ejecutar(testigo).acepta:
                quien_acepta = primero.nombre
            else:
                quien_acepta = segundo.nombre
            lineas = [
                f"NO: la cadena mas corta que los distingue es {mostrar_cadena(testigo)}",
                f"solo '{quien_acepta}' la acepta",
            ]
        self.agregar(f"equivalentes {primero.nombre}, {segundo.nombre}", instruccion, lineas)

    def ejecutar_graficar(self, instruccion):
        automata = self.entorno[instruccion.argumentos["nombre"]]
        resumen = f"{len(automata.estados)} estados, {len(automata.transiciones())} transiciones"
        self.agregar(f"graficar {automata.nombre}", instruccion, [resumen], a_dot(automata))

    def ejecutar_describir(self, instruccion):
        automata = self.entorno[instruccion.argumentos["nombre"]]
        if automata.tipo == "gramatica":
            self.describir_gramatica(automata, instruccion)
            return
        lineas = [f"{automata.nombre}: {NOMBRES_DE_TIPO[automata.tipo]}"]
        lineas.append(f"  Q  = {conjunto(automata.estados)}")
        lineas.append(f"  Σ  = {conjunto(automata.alfabeto)}")
        if automata.tipo == "ap":
            lineas.append(f"  Γ  = {conjunto(automata.pila)}   fondo = {automata.fondo}")
        if automata.tipo == "mt":
            lineas.append(f"  Γ  = {conjunto(automata.cinta)}   blanco = {automata.blanco}")
        lineas.append(f"  q0 = {automata.inicial}")
        finales = sorted(automata.finales, key=automata.estados.index)
        lineas.append(f"  F  = {conjunto(finales)}")
        if automata.tipo == "ap":
            criterio = "pila vacia" if automata.por_pila_vacia else "estado final"
            lineas.append(f"  acepta por {criterio}")
        lineas.append("  δ:")
        for regla in reglas_de_transicion(automata):
            lineas.append(f"    {regla}")
        self.agregar(f"describir {automata.nombre}", instruccion, lineas)

    def describir_gramatica(self, gramatica, instruccion):
        lineas = [f"{gramatica.nombre}: {NOMBRES_DE_TIPO['gramatica']}"]
        lineas.append(f"  V = {conjunto(gramatica.no_terminales)}")
        lineas.append(f"  T = {conjunto(gramatica.terminales)}")
        lineas.append(f"  S = {gramatica.inicial}")
        lineas.append("  P:")
        for cabeza in gramatica.no_terminales:
            alternativas = []
            for cuerpo in gramatica.producciones[cabeza]:
                alternativas.append(texto_cuerpo(cuerpo))
            lineas.append(f"    {cabeza} -> {' | '.join(alternativas)}")
        self.agregar(f"describir {gramatica.nombre}", instruccion, lineas)

    def ejecutar_operar(self, instruccion):
        operacion = instruccion.argumentos["operacion"]
        operandos = []
        for nombre in instruccion.argumentos["operandos"]:
            operandos.append(self.entorno[nombre])
        funcion = OPERACIONES[operacion]
        resultado = funcion(*operandos, instruccion.argumentos["destino"])
        self.entorno[resultado.nombre] = resultado
        lineas = [f"{len(resultado.estados)} estados, {len(resultado.transiciones())} transiciones"]
        if isinstance(resultado, AFD):
            lineas.append("")
            lineas += tabla_afd(resultado)
        nombres = ", ".join(instruccion.argumentos["operandos"])
        self.agregar(f"{operacion} {nombres} como {resultado.nombre}", instruccion, lineas, a_dot(resultado))

    def ejecutar_generar(self, instruccion):
        automata = self.entorno[instruccion.argumentos["nombre"]]
        if isinstance(automata, AFD):
            afd = automata
        else:
            afd, _ = determinizar(automata, automata.nombre)
        lenguaje = instruccion.argumentos["lenguaje"]
        codigo = GENERADORES[lenguaje](afd)
        lineas = codigo.splitlines()
        archivo = instruccion.argumentos["archivo"]
        if archivo is not None:
            Path(archivo).write_text(codigo, encoding="utf-8")
            lineas = [f"codigo guardado en {archivo}", ""] + lineas
        self.agregar(f"generar {automata.nombre} en {lenguaje}", instruccion, lineas)

    def ejecutar_ll1(self, instruccion):
        gramatica = self.entorno[instruccion.argumentos["nombre"]]
        analisis = analizar_ll1(gramatica)
        lineas = []
        anulables = []
        for no_terminal in gramatica.no_terminales:
            if no_terminal in analisis.anulables:
                anulables.append(no_terminal)
        lineas.append(f"anulables: {conjunto(anulables)}")
        lineas.append("")
        filas = []
        for no_terminal in gramatica.no_terminales:
            primeros = sorted(analisis.primeros[no_terminal])
            siguientes = sorted(analisis.siguientes[no_terminal])
            filas.append([no_terminal, conjunto(primeros), conjunto(siguientes)])
        lineas += formatear_tabla(["", "PRIMEROS", "SIGUIENTES"], filas)
        lineas.append("")
        lineas += tabla_ll1(gramatica, analisis)
        lineas.append("")
        if analisis.es_ll1:
            lineas.append("la gramatica ES LL(1): ninguna celda tiene mas de una produccion")
        else:
            lineas.append(f"la gramatica NO es LL(1): {len(analisis.conflictos)} celda(s) con conflicto")
            for cabeza, terminal, cuerpos in analisis.conflictos:
                opciones = []
                for cuerpo in cuerpos:
                    opciones.append(f"{cabeza}→{texto_cuerpo(cuerpo)}")
                lineas.append(f"  M[{cabeza}, {terminal}]: {' / '.join(opciones)}")
        self.agregar(f"ll1 {gramatica.nombre}", instruccion, lineas)

    def ejecutar_analizar(self, instruccion):
        gramatica = self.entorno[instruccion.argumentos["nombre"]]
        cadena = instruccion.argumentos["cadena"]
        analisis = analizar_ll1(gramatica)
        ejecucion = analizar_predictivo(gramatica, analisis.tabla, cadena)
        lineas = [f"{'pila':<24} {'entrada':>12}   accion"]
        lineas += ejecucion.pasos
        resultado = "ACEPTA" if ejecucion.acepta else "RECHAZA"
        lineas.append(f"resultado: {resultado} ({ejecucion.detalle})")
        self.agregar(f"analizar {gramatica.nombre} con {mostrar_cadena(cadena)}", instruccion, lineas)
