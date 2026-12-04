from antlr4 import *
if "." in __name__:
    from .RegexParser import RegexParser
else:
    from RegexParser import RegexParser

# This class defines a complete generic visitor for a parse tree produced by RegexParser.

class RegexVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by RegexParser#expresion.
    def visitExpresion(self, ctx:RegexParser.ExpresionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RegexParser#union.
    def visitUnion(self, ctx:RegexParser.UnionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RegexParser#concatenacion.
    def visitConcatenacion(self, ctx:RegexParser.ConcatenacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RegexParser#repeticion.
    def visitRepeticion(self, ctx:RegexParser.RepeticionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RegexParser#operador.
    def visitOperador(self, ctx:RegexParser.OperadorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RegexParser#atomoAgrupado.
    def visitAtomoAgrupado(self, ctx:RegexParser.AtomoAgrupadoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RegexParser#atomoEpsilon.
    def visitAtomoEpsilon(self, ctx:RegexParser.AtomoEpsilonContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by RegexParser#atomoSimbolo.
    def visitAtomoSimbolo(self, ctx:RegexParser.AtomoSimboloContext):
        return self.visitChildren(ctx)



del RegexParser