from dataclasses import dataclass

from antlr4 import CommonTokenStream, InputStream

from .automatas import AFND
from .errores import RecolectorDeErrores
from .parser.RegexLexer import RegexLexer
from .parser.RegexParser import RegexParser
from .parser.RegexVisitor import RegexVisitor


@dataclass
class Fragmento:
    inicio: str
    fin: str


class ConstructorThompson(RegexVisitor):
    def __init__(self):
        self.contador = 0
        self.delta = {}
        self.simbolos = []

    def nuevo_estado(self):
        estado = f"r{self.contador}"
        self.contador += 1
        return estado

    def conectar(self, origen, simbolo, destino):
        clave = (origen, simbolo)
        if clave not in self.delta:
            self.delta[clave] = set()
        self.delta[clave].add(destino)

    def visitExpresion(self, ctx):
        return self.visit(ctx.union())

    def visitUnion(self, ctx):
        alternativas = []
        for concatenacion in ctx.concatenacion():
            alternativas.append(self.visit(concatenacion))
        if len(alternativas) == 1:
            return alternativas[0]
        inicio = self.nuevo_estado()
        fin = self.nuevo_estado()
        for alternativa in alternativas:
            self.conectar(inicio, None, alternativa.inicio)
            self.conectar(alternativa.fin, None, fin)
        return Fragmento(inicio, fin)

    def visitConcatenacion(self, ctx):
        partes = []
        for repeticion in ctx.repeticion():
            partes.append(self.visit(repeticion))
        if len(partes) == 0:
            return self.fragmento_simple(None)
        for indice in range(len(partes) - 1):
            self.conectar(partes[indice].fin, None, partes[indice + 1].inicio)
        return Fragmento(partes[0].inicio, partes[-1].fin)

    def visitRepeticion(self, ctx):
        fragmento = self.visit(ctx.atomo())
        for operador in ctx.operador():
            fragmento = self.aplicar(operador.getText(), fragmento)
        return fragmento

    def aplicar(self, operador, fragmento):
        inicio = self.nuevo_estado()
        fin = self.nuevo_estado()
        self.conectar(inicio, None, fragmento.inicio)
        self.conectar(fragmento.fin, None, fin)
        puede_saltarse = operador == "*" or operador == "?"
        puede_repetirse = operador == "*" or operador == "+"
        if puede_saltarse:
            self.conectar(inicio, None, fin)
        if puede_repetirse:
            self.conectar(fragmento.fin, None, fragmento.inicio)
        return Fragmento(inicio, fin)

    def visitAtomoAgrupado(self, ctx):
        return self.visit(ctx.union())

    def visitAtomoEpsilon(self, ctx):
        return self.fragmento_simple(None)

    def visitAtomoSimbolo(self, ctx):
        texto = ctx.getText()
        simbolo = texto
        if texto.startswith("\\"):
            simbolo = texto[1]
        if simbolo not in self.simbolos:
            self.simbolos.append(simbolo)
        return self.fragmento_simple(simbolo)

    def fragmento_simple(self, simbolo):
        inicio = self.nuevo_estado()
        fin = self.nuevo_estado()
        self.conectar(inicio, simbolo, fin)
        return Fragmento(inicio, fin)


def construir_desde_regex(nombre, expresion, alfabeto):
    lexer = RegexLexer(InputStream(expresion))
    parser = RegexParser(CommonTokenStream(lexer))
    errores = RecolectorDeErrores()
    for reconocedor in (lexer, parser):
        reconocedor.removeErrorListeners()
        reconocedor.addErrorListener(errores)
    arbol = parser.expresion()
    if errores.mensajes:
        return None, [], errores.mensajes
    constructor = ConstructorThompson()
    fragmento = constructor.visit(arbol)
    estados = []
    for numero in range(constructor.contador):
        estados.append(f"r{numero}")
    afnd = AFND(nombre, list(alfabeto), estados, fragmento.inicio, {fragmento.fin}, constructor.delta)
    return afnd, constructor.simbolos, []
