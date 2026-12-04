from antlr4 import *
if "." in __name__:
    from .AutomataLangParser import AutomataLangParser
else:
    from AutomataLangParser import AutomataLangParser

# This class defines a complete listener for a parse tree produced by AutomataLangParser.
class AutomataLangListener(ParseTreeListener):

    # Enter a parse tree produced by AutomataLangParser#programa.
    def enterPrograma(self, ctx:AutomataLangParser.ProgramaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#programa.
    def exitPrograma(self, ctx:AutomataLangParser.ProgramaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#sentencia.
    def enterSentencia(self, ctx:AutomataLangParser.SentenciaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#sentencia.
    def exitSentencia(self, ctx:AutomataLangParser.SentenciaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#definicionExplicita.
    def enterDefinicionExplicita(self, ctx:AutomataLangParser.DefinicionExplicitaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#definicionExplicita.
    def exitDefinicionExplicita(self, ctx:AutomataLangParser.DefinicionExplicitaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#definicionRegex.
    def enterDefinicionRegex(self, ctx:AutomataLangParser.DefinicionRegexContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#definicionRegex.
    def exitDefinicionRegex(self, ctx:AutomataLangParser.DefinicionRegexContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#definicionGramatica.
    def enterDefinicionGramatica(self, ctx:AutomataLangParser.DefinicionGramaticaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#definicionGramatica.
    def exitDefinicionGramatica(self, ctx:AutomataLangParser.DefinicionGramaticaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#produccion.
    def enterProduccion(self, ctx:AutomataLangParser.ProduccionContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#produccion.
    def exitProduccion(self, ctx:AutomataLangParser.ProduccionContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#alternativa.
    def enterAlternativa(self, ctx:AutomataLangParser.AlternativaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#alternativa.
    def exitAlternativa(self, ctx:AutomataLangParser.AlternativaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#tipoAutomata.
    def enterTipoAutomata(self, ctx:AutomataLangParser.TipoAutomataContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#tipoAutomata.
    def exitTipoAutomata(self, ctx:AutomataLangParser.TipoAutomataContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#propiedadAlfabeto.
    def enterPropiedadAlfabeto(self, ctx:AutomataLangParser.PropiedadAlfabetoContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#propiedadAlfabeto.
    def exitPropiedadAlfabeto(self, ctx:AutomataLangParser.PropiedadAlfabetoContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#propiedadEstados.
    def enterPropiedadEstados(self, ctx:AutomataLangParser.PropiedadEstadosContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#propiedadEstados.
    def exitPropiedadEstados(self, ctx:AutomataLangParser.PropiedadEstadosContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#propiedadInicial.
    def enterPropiedadInicial(self, ctx:AutomataLangParser.PropiedadInicialContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#propiedadInicial.
    def exitPropiedadInicial(self, ctx:AutomataLangParser.PropiedadInicialContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#propiedadFinales.
    def enterPropiedadFinales(self, ctx:AutomataLangParser.PropiedadFinalesContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#propiedadFinales.
    def exitPropiedadFinales(self, ctx:AutomataLangParser.PropiedadFinalesContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#propiedadPila.
    def enterPropiedadPila(self, ctx:AutomataLangParser.PropiedadPilaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#propiedadPila.
    def exitPropiedadPila(self, ctx:AutomataLangParser.PropiedadPilaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#propiedadFondo.
    def enterPropiedadFondo(self, ctx:AutomataLangParser.PropiedadFondoContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#propiedadFondo.
    def exitPropiedadFondo(self, ctx:AutomataLangParser.PropiedadFondoContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#propiedadCinta.
    def enterPropiedadCinta(self, ctx:AutomataLangParser.PropiedadCintaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#propiedadCinta.
    def exitPropiedadCinta(self, ctx:AutomataLangParser.PropiedadCintaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#propiedadBlanco.
    def enterPropiedadBlanco(self, ctx:AutomataLangParser.PropiedadBlancoContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#propiedadBlanco.
    def exitPropiedadBlanco(self, ctx:AutomataLangParser.PropiedadBlancoContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#propiedadAceptacion.
    def enterPropiedadAceptacion(self, ctx:AutomataLangParser.PropiedadAceptacionContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#propiedadAceptacion.
    def exitPropiedadAceptacion(self, ctx:AutomataLangParser.PropiedadAceptacionContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#propiedadTransiciones.
    def enterPropiedadTransiciones(self, ctx:AutomataLangParser.PropiedadTransicionesContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#propiedadTransiciones.
    def exitPropiedadTransiciones(self, ctx:AutomataLangParser.PropiedadTransicionesContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#criterioAceptacion.
    def enterCriterioAceptacion(self, ctx:AutomataLangParser.CriterioAceptacionContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#criterioAceptacion.
    def exitCriterioAceptacion(self, ctx:AutomataLangParser.CriterioAceptacionContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#transicionFinita.
    def enterTransicionFinita(self, ctx:AutomataLangParser.TransicionFinitaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#transicionFinita.
    def exitTransicionFinita(self, ctx:AutomataLangParser.TransicionFinitaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#transicionPila.
    def enterTransicionPila(self, ctx:AutomataLangParser.TransicionPilaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#transicionPila.
    def exitTransicionPila(self, ctx:AutomataLangParser.TransicionPilaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#transicionTuring.
    def enterTransicionTuring(self, ctx:AutomataLangParser.TransicionTuringContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#transicionTuring.
    def exitTransicionTuring(self, ctx:AutomataLangParser.TransicionTuringContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#entrada.
    def enterEntrada(self, ctx:AutomataLangParser.EntradaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#entrada.
    def exitEntrada(self, ctx:AutomataLangParser.EntradaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#destino.
    def enterDestino(self, ctx:AutomataLangParser.DestinoContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#destino.
    def exitDestino(self, ctx:AutomataLangParser.DestinoContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#secuenciaPila.
    def enterSecuenciaPila(self, ctx:AutomataLangParser.SecuenciaPilaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#secuenciaPila.
    def exitSecuenciaPila(self, ctx:AutomataLangParser.SecuenciaPilaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#conjuntoEstados.
    def enterConjuntoEstados(self, ctx:AutomataLangParser.ConjuntoEstadosContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#conjuntoEstados.
    def exitConjuntoEstados(self, ctx:AutomataLangParser.ConjuntoEstadosContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#conjuntoSimbolos.
    def enterConjuntoSimbolos(self, ctx:AutomataLangParser.ConjuntoSimbolosContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#conjuntoSimbolos.
    def exitConjuntoSimbolos(self, ctx:AutomataLangParser.ConjuntoSimbolosContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#simbolo.
    def enterSimbolo(self, ctx:AutomataLangParser.SimboloContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#simbolo.
    def exitSimbolo(self, ctx:AutomataLangParser.SimboloContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoProbar.
    def enterComandoProbar(self, ctx:AutomataLangParser.ComandoProbarContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoProbar.
    def exitComandoProbar(self, ctx:AutomataLangParser.ComandoProbarContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoTraza.
    def enterComandoTraza(self, ctx:AutomataLangParser.ComandoTrazaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoTraza.
    def exitComandoTraza(self, ctx:AutomataLangParser.ComandoTrazaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoConvertir.
    def enterComandoConvertir(self, ctx:AutomataLangParser.ComandoConvertirContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoConvertir.
    def exitComandoConvertir(self, ctx:AutomataLangParser.ComandoConvertirContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoMinimizar.
    def enterComandoMinimizar(self, ctx:AutomataLangParser.ComandoMinimizarContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoMinimizar.
    def exitComandoMinimizar(self, ctx:AutomataLangParser.ComandoMinimizarContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoEquivalentes.
    def enterComandoEquivalentes(self, ctx:AutomataLangParser.ComandoEquivalentesContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoEquivalentes.
    def exitComandoEquivalentes(self, ctx:AutomataLangParser.ComandoEquivalentesContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoGraficar.
    def enterComandoGraficar(self, ctx:AutomataLangParser.ComandoGraficarContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoGraficar.
    def exitComandoGraficar(self, ctx:AutomataLangParser.ComandoGraficarContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoDescribir.
    def enterComandoDescribir(self, ctx:AutomataLangParser.ComandoDescribirContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoDescribir.
    def exitComandoDescribir(self, ctx:AutomataLangParser.ComandoDescribirContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoOperacionBinaria.
    def enterComandoOperacionBinaria(self, ctx:AutomataLangParser.ComandoOperacionBinariaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoOperacionBinaria.
    def exitComandoOperacionBinaria(self, ctx:AutomataLangParser.ComandoOperacionBinariaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoOperacionUnaria.
    def enterComandoOperacionUnaria(self, ctx:AutomataLangParser.ComandoOperacionUnariaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoOperacionUnaria.
    def exitComandoOperacionUnaria(self, ctx:AutomataLangParser.ComandoOperacionUnariaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoGenerar.
    def enterComandoGenerar(self, ctx:AutomataLangParser.ComandoGenerarContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoGenerar.
    def exitComandoGenerar(self, ctx:AutomataLangParser.ComandoGenerarContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoLL1.
    def enterComandoLL1(self, ctx:AutomataLangParser.ComandoLL1Context):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoLL1.
    def exitComandoLL1(self, ctx:AutomataLangParser.ComandoLL1Context):
        pass


    # Enter a parse tree produced by AutomataLangParser#comandoAnalizar.
    def enterComandoAnalizar(self, ctx:AutomataLangParser.ComandoAnalizarContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#comandoAnalizar.
    def exitComandoAnalizar(self, ctx:AutomataLangParser.ComandoAnalizarContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#tipoDestino.
    def enterTipoDestino(self, ctx:AutomataLangParser.TipoDestinoContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#tipoDestino.
    def exitTipoDestino(self, ctx:AutomataLangParser.TipoDestinoContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#operacionBinaria.
    def enterOperacionBinaria(self, ctx:AutomataLangParser.OperacionBinariaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#operacionBinaria.
    def exitOperacionBinaria(self, ctx:AutomataLangParser.OperacionBinariaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#operacionUnaria.
    def enterOperacionUnaria(self, ctx:AutomataLangParser.OperacionUnariaContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#operacionUnaria.
    def exitOperacionUnaria(self, ctx:AutomataLangParser.OperacionUnariaContext):
        pass


    # Enter a parse tree produced by AutomataLangParser#lenguajeDestino.
    def enterLenguajeDestino(self, ctx:AutomataLangParser.LenguajeDestinoContext):
        pass

    # Exit a parse tree produced by AutomataLangParser#lenguajeDestino.
    def exitLenguajeDestino(self, ctx:AutomataLangParser.LenguajeDestinoContext):
        pass



del AutomataLangParser