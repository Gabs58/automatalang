from antlr4 import *
if "." in __name__:
    from .RegexParser import RegexParser
else:
    from RegexParser import RegexParser

# This class defines a complete listener for a parse tree produced by RegexParser.
class RegexListener(ParseTreeListener):

    # Enter a parse tree produced by RegexParser#expresion.
    def enterExpresion(self, ctx:RegexParser.ExpresionContext):
        pass

    # Exit a parse tree produced by RegexParser#expresion.
    def exitExpresion(self, ctx:RegexParser.ExpresionContext):
        pass


    # Enter a parse tree produced by RegexParser#union.
    def enterUnion(self, ctx:RegexParser.UnionContext):
        pass

    # Exit a parse tree produced by RegexParser#union.
    def exitUnion(self, ctx:RegexParser.UnionContext):
        pass


    # Enter a parse tree produced by RegexParser#concatenacion.
    def enterConcatenacion(self, ctx:RegexParser.ConcatenacionContext):
        pass

    # Exit a parse tree produced by RegexParser#concatenacion.
    def exitConcatenacion(self, ctx:RegexParser.ConcatenacionContext):
        pass


    # Enter a parse tree produced by RegexParser#repeticion.
    def enterRepeticion(self, ctx:RegexParser.RepeticionContext):
        pass

    # Exit a parse tree produced by RegexParser#repeticion.
    def exitRepeticion(self, ctx:RegexParser.RepeticionContext):
        pass


    # Enter a parse tree produced by RegexParser#operador.
    def enterOperador(self, ctx:RegexParser.OperadorContext):
        pass

    # Exit a parse tree produced by RegexParser#operador.
    def exitOperador(self, ctx:RegexParser.OperadorContext):
        pass


    # Enter a parse tree produced by RegexParser#atomoAgrupado.
    def enterAtomoAgrupado(self, ctx:RegexParser.AtomoAgrupadoContext):
        pass

    # Exit a parse tree produced by RegexParser#atomoAgrupado.
    def exitAtomoAgrupado(self, ctx:RegexParser.AtomoAgrupadoContext):
        pass


    # Enter a parse tree produced by RegexParser#atomoEpsilon.
    def enterAtomoEpsilon(self, ctx:RegexParser.AtomoEpsilonContext):
        pass

    # Exit a parse tree produced by RegexParser#atomoEpsilon.
    def exitAtomoEpsilon(self, ctx:RegexParser.AtomoEpsilonContext):
        pass


    # Enter a parse tree produced by RegexParser#atomoSimbolo.
    def enterAtomoSimbolo(self, ctx:RegexParser.AtomoSimboloContext):
        pass

    # Exit a parse tree produced by RegexParser#atomoSimbolo.
    def exitAtomoSimbolo(self, ctx:RegexParser.AtomoSimboloContext):
        pass



del RegexParser