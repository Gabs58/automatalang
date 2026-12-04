from dataclasses import dataclass, field

from antlr4 import CommonTokenStream, InputStream

from .errores import RecolectorDeErrores
from .interprete import Interprete
from .parser.AutomataLangLexer import AutomataLangLexer
from .parser.AutomataLangParser import AutomataLangParser
from .semantica import AnalizadorSemantico

ORDEN_DE_GRAVEDAD = {"error": 0, "advertencia": 1, "nota": 2}


@dataclass
class Resultado:
    diagnosticos: list = field(default_factory=list)
    bloques: list = field(default_factory=list)
    tabla: dict = field(default_factory=dict)

    @property
    def tiene_errores(self):
        for diagnostico in self.diagnosticos:
            if diagnostico.gravedad == "error":
                return True
        return False


def clave_de_orden(diagnostico):
    return (diagnostico.linea, diagnostico.columna, ORDEN_DE_GRAVEDAD[diagnostico.gravedad])


def analizar(fuente):
    lexer = AutomataLangLexer(InputStream(fuente))
    parser = AutomataLangParser(CommonTokenStream(lexer))
    errores_sintacticos = RecolectorDeErrores()
    lexer.removeErrorListeners()
    lexer.addErrorListener(errores_sintacticos)
    parser.removeErrorListeners()
    parser.addErrorListener(errores_sintacticos)
    arbol = parser.programa()
    if len(errores_sintacticos.mensajes) > 0:
        return Resultado(errores_sintacticos.mensajes), None
    analizador = AnalizadorSemantico()
    instrucciones = analizador.visit(arbol)
    diagnosticos = sorted(analizador.diagnosticos, key=clave_de_orden)
    return Resultado(diagnosticos, tabla=analizador.tabla), instrucciones


def compilar_y_ejecutar(fuente):
    resultado, instrucciones = analizar(fuente)
    if instrucciones is not None and not resultado.tiene_errores:
        resultado.bloques = Interprete().ejecutar(instrucciones)
    return resultado
