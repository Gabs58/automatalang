from antlr4 import *
if "." in __name__:
    from .AutomataLangParser import AutomataLangParser
else:
    from AutomataLangParser import AutomataLangParser

# This class defines a complete generic visitor for a parse tree produced by AutomataLangParser.

class AutomataLangVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by AutomataLangParser#programa.
    def visitPrograma(self, ctx:AutomataLangParser.ProgramaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#sentencia.
    def visitSentencia(self, ctx:AutomataLangParser.SentenciaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#definicionExplicita.
    def visitDefinicionExplicita(self, ctx:AutomataLangParser.DefinicionExplicitaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#definicionRegex.
    def visitDefinicionRegex(self, ctx:AutomataLangParser.DefinicionRegexContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#definicionGramatica.
    def visitDefinicionGramatica(self, ctx:AutomataLangParser.DefinicionGramaticaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#produccion.
    def visitProduccion(self, ctx:AutomataLangParser.ProduccionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#alternativa.
    def visitAlternativa(self, ctx:AutomataLangParser.AlternativaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#tipoAutomata.
    def visitTipoAutomata(self, ctx:AutomataLangParser.TipoAutomataContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#propiedadAlfabeto.
    def visitPropiedadAlfabeto(self, ctx:AutomataLangParser.PropiedadAlfabetoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#propiedadEstados.
    def visitPropiedadEstados(self, ctx:AutomataLangParser.PropiedadEstadosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#propiedadInicial.
    def visitPropiedadInicial(self, ctx:AutomataLangParser.PropiedadInicialContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#propiedadFinales.
    def visitPropiedadFinales(self, ctx:AutomataLangParser.PropiedadFinalesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#propiedadPila.
    def visitPropiedadPila(self, ctx:AutomataLangParser.PropiedadPilaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#propiedadFondo.
    def visitPropiedadFondo(self, ctx:AutomataLangParser.PropiedadFondoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#propiedadCinta.
    def visitPropiedadCinta(self, ctx:AutomataLangParser.PropiedadCintaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#propiedadBlanco.
    def visitPropiedadBlanco(self, ctx:AutomataLangParser.PropiedadBlancoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#propiedadAceptacion.
    def visitPropiedadAceptacion(self, ctx:AutomataLangParser.PropiedadAceptacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#propiedadTransiciones.
    def visitPropiedadTransiciones(self, ctx:AutomataLangParser.PropiedadTransicionesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#criterioAceptacion.
    def visitCriterioAceptacion(self, ctx:AutomataLangParser.CriterioAceptacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#transicionFinita.
    def visitTransicionFinita(self, ctx:AutomataLangParser.TransicionFinitaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#transicionPila.
    def visitTransicionPila(self, ctx:AutomataLangParser.TransicionPilaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#transicionTuring.
    def visitTransicionTuring(self, ctx:AutomataLangParser.TransicionTuringContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#entrada.
    def visitEntrada(self, ctx:AutomataLangParser.EntradaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#destino.
    def visitDestino(self, ctx:AutomataLangParser.DestinoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#secuenciaPila.
    def visitSecuenciaPila(self, ctx:AutomataLangParser.SecuenciaPilaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#conjuntoEstados.
    def visitConjuntoEstados(self, ctx:AutomataLangParser.ConjuntoEstadosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#conjuntoSimbolos.
    def visitConjuntoSimbolos(self, ctx:AutomataLangParser.ConjuntoSimbolosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#simbolo.
    def visitSimbolo(self, ctx:AutomataLangParser.SimboloContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoProbar.
    def visitComandoProbar(self, ctx:AutomataLangParser.ComandoProbarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoTraza.
    def visitComandoTraza(self, ctx:AutomataLangParser.ComandoTrazaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoConvertir.
    def visitComandoConvertir(self, ctx:AutomataLangParser.ComandoConvertirContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoMinimizar.
    def visitComandoMinimizar(self, ctx:AutomataLangParser.ComandoMinimizarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoEquivalentes.
    def visitComandoEquivalentes(self, ctx:AutomataLangParser.ComandoEquivalentesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoGraficar.
    def visitComandoGraficar(self, ctx:AutomataLangParser.ComandoGraficarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoDescribir.
    def visitComandoDescribir(self, ctx:AutomataLangParser.ComandoDescribirContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoOperacionBinaria.
    def visitComandoOperacionBinaria(self, ctx:AutomataLangParser.ComandoOperacionBinariaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoOperacionUnaria.
    def visitComandoOperacionUnaria(self, ctx:AutomataLangParser.ComandoOperacionUnariaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoGenerar.
    def visitComandoGenerar(self, ctx:AutomataLangParser.ComandoGenerarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoLL1.
    def visitComandoLL1(self, ctx:AutomataLangParser.ComandoLL1Context):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#comandoAnalizar.
    def visitComandoAnalizar(self, ctx:AutomataLangParser.ComandoAnalizarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#tipoDestino.
    def visitTipoDestino(self, ctx:AutomataLangParser.TipoDestinoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#operacionBinaria.
    def visitOperacionBinaria(self, ctx:AutomataLangParser.OperacionBinariaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#operacionUnaria.
    def visitOperacionUnaria(self, ctx:AutomataLangParser.OperacionUnariaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by AutomataLangParser#lenguajeDestino.
    def visitLenguajeDestino(self, ctx:AutomataLangParser.LenguajeDestinoContext):
        return self.visitChildren(ctx)



del AutomataLangParser