# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,58,300,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,1,0,
        5,0,42,8,0,10,0,12,0,45,9,0,1,0,1,0,1,1,1,1,3,1,51,8,1,1,2,1,2,1,
        2,1,2,5,2,57,8,2,10,2,12,2,60,9,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,
        2,1,2,1,2,1,2,1,2,1,2,4,2,75,8,2,11,2,12,2,76,1,2,1,2,3,2,81,8,2,
        1,3,1,3,1,3,1,3,1,3,5,3,88,8,3,10,3,12,3,91,9,3,1,4,1,4,4,4,95,8,
        4,11,4,12,4,96,3,4,99,8,4,1,5,1,5,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,
        6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,
        6,1,6,1,6,1,6,1,6,1,6,1,6,5,6,133,8,6,10,6,12,6,136,9,6,1,6,3,6,
        139,8,6,1,7,1,7,1,7,1,7,3,7,145,8,7,1,8,1,8,1,8,1,8,1,8,1,8,1,8,
        1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,
        1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,3,8,183,8,8,
        1,9,1,9,1,9,3,9,188,8,9,1,10,1,10,3,10,192,8,10,1,11,1,11,4,11,196,
        8,11,11,11,12,11,197,3,11,200,8,11,1,12,1,12,1,12,1,12,5,12,206,
        8,12,10,12,12,12,209,9,12,3,12,211,8,12,1,12,1,12,1,13,1,13,1,13,
        1,13,5,13,219,8,13,10,13,12,13,222,9,13,3,13,224,8,13,1,13,1,13,
        1,14,1,14,1,15,1,15,1,15,1,15,1,15,1,15,5,15,236,8,15,10,15,12,15,
        239,9,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,
        1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,
        1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,1,15,
        1,15,1,15,1,15,1,15,3,15,282,8,15,1,15,1,15,1,15,1,15,1,15,1,15,
        3,15,290,8,15,1,16,1,16,1,17,1,17,1,18,1,18,1,19,1,19,1,19,0,0,20,
        0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,0,6,2,0,3,
        3,10,12,2,0,53,54,56,56,1,0,10,11,1,0,45,47,1,0,48,49,1,0,50,51,
        323,0,43,1,0,0,0,2,50,1,0,0,0,4,80,1,0,0,0,6,82,1,0,0,0,8,98,1,0,
        0,0,10,100,1,0,0,0,12,138,1,0,0,0,14,144,1,0,0,0,16,182,1,0,0,0,
        18,187,1,0,0,0,20,191,1,0,0,0,22,199,1,0,0,0,24,201,1,0,0,0,26,214,
        1,0,0,0,28,227,1,0,0,0,30,289,1,0,0,0,32,291,1,0,0,0,34,293,1,0,
        0,0,36,295,1,0,0,0,38,297,1,0,0,0,40,42,3,2,1,0,41,40,1,0,0,0,42,
        45,1,0,0,0,43,41,1,0,0,0,43,44,1,0,0,0,44,46,1,0,0,0,45,43,1,0,0,
        0,46,47,5,0,0,1,47,1,1,0,0,0,48,51,3,4,2,0,49,51,3,30,15,0,50,48,
        1,0,0,0,50,49,1,0,0,0,51,3,1,0,0,0,52,53,3,10,5,0,53,54,5,53,0,0,
        54,58,5,1,0,0,55,57,3,12,6,0,56,55,1,0,0,0,57,60,1,0,0,0,58,56,1,
        0,0,0,58,59,1,0,0,0,59,61,1,0,0,0,60,58,1,0,0,0,61,62,5,2,0,0,62,
        81,1,0,0,0,63,64,5,3,0,0,64,65,5,53,0,0,65,66,5,4,0,0,66,67,5,5,
        0,0,67,68,5,55,0,0,68,69,5,6,0,0,69,81,3,26,13,0,70,71,5,7,0,0,71,
        72,5,53,0,0,72,74,5,1,0,0,73,75,3,6,3,0,74,73,1,0,0,0,75,76,1,0,
        0,0,76,74,1,0,0,0,76,77,1,0,0,0,77,78,1,0,0,0,78,79,5,2,0,0,79,81,
        1,0,0,0,80,52,1,0,0,0,80,63,1,0,0,0,80,70,1,0,0,0,81,5,1,0,0,0,82,
        83,5,53,0,0,83,84,5,8,0,0,84,89,3,8,4,0,85,86,5,9,0,0,86,88,3,8,
        4,0,87,85,1,0,0,0,88,91,1,0,0,0,89,87,1,0,0,0,89,90,1,0,0,0,90,7,
        1,0,0,0,91,89,1,0,0,0,92,99,5,52,0,0,93,95,3,28,14,0,94,93,1,0,0,
        0,95,96,1,0,0,0,96,94,1,0,0,0,96,97,1,0,0,0,97,99,1,0,0,0,98,92,
        1,0,0,0,98,94,1,0,0,0,99,9,1,0,0,0,100,101,7,0,0,0,101,11,1,0,0,
        0,102,103,5,13,0,0,103,104,5,14,0,0,104,139,3,26,13,0,105,106,5,
        15,0,0,106,107,5,14,0,0,107,139,3,24,12,0,108,109,5,16,0,0,109,110,
        5,14,0,0,110,139,5,53,0,0,111,112,5,17,0,0,112,113,5,14,0,0,113,
        139,3,24,12,0,114,115,5,18,0,0,115,116,5,14,0,0,116,139,3,26,13,
        0,117,118,5,19,0,0,118,119,5,14,0,0,119,139,3,28,14,0,120,121,5,
        20,0,0,121,122,5,14,0,0,122,139,3,26,13,0,123,124,5,21,0,0,124,125,
        5,14,0,0,125,139,3,28,14,0,126,127,5,22,0,0,127,128,5,23,0,0,128,
        139,3,14,7,0,129,130,5,24,0,0,130,134,5,1,0,0,131,133,3,16,8,0,132,
        131,1,0,0,0,133,136,1,0,0,0,134,132,1,0,0,0,134,135,1,0,0,0,135,
        137,1,0,0,0,136,134,1,0,0,0,137,139,5,2,0,0,138,102,1,0,0,0,138,
        105,1,0,0,0,138,108,1,0,0,0,138,111,1,0,0,0,138,114,1,0,0,0,138,
        117,1,0,0,0,138,120,1,0,0,0,138,123,1,0,0,0,138,126,1,0,0,0,138,
        129,1,0,0,0,139,13,1,0,0,0,140,141,5,25,0,0,141,145,5,26,0,0,142,
        143,5,18,0,0,143,145,5,27,0,0,144,140,1,0,0,0,144,142,1,0,0,0,145,
        15,1,0,0,0,146,147,5,28,0,0,147,148,5,53,0,0,148,149,5,29,0,0,149,
        150,3,18,9,0,150,151,5,30,0,0,151,152,5,8,0,0,152,153,3,20,10,0,
        153,183,1,0,0,0,154,155,5,28,0,0,155,156,5,53,0,0,156,157,5,29,0,
        0,157,158,3,18,9,0,158,159,5,29,0,0,159,160,3,28,14,0,160,161,5,
        30,0,0,161,162,5,8,0,0,162,163,5,28,0,0,163,164,5,53,0,0,164,165,
        5,29,0,0,165,166,3,22,11,0,166,167,5,30,0,0,167,183,1,0,0,0,168,
        169,5,28,0,0,169,170,5,53,0,0,170,171,5,29,0,0,171,172,3,28,14,0,
        172,173,5,30,0,0,173,174,5,8,0,0,174,175,5,28,0,0,175,176,5,53,0,
        0,176,177,5,29,0,0,177,178,3,28,14,0,178,179,5,29,0,0,179,180,5,
        53,0,0,180,181,5,30,0,0,181,183,1,0,0,0,182,146,1,0,0,0,182,154,
        1,0,0,0,182,168,1,0,0,0,183,17,1,0,0,0,184,188,3,28,14,0,185,188,
        3,26,13,0,186,188,5,52,0,0,187,184,1,0,0,0,187,185,1,0,0,0,187,186,
        1,0,0,0,188,19,1,0,0,0,189,192,5,53,0,0,190,192,3,24,12,0,191,189,
        1,0,0,0,191,190,1,0,0,0,192,21,1,0,0,0,193,200,5,52,0,0,194,196,
        3,28,14,0,195,194,1,0,0,0,196,197,1,0,0,0,197,195,1,0,0,0,197,198,
        1,0,0,0,198,200,1,0,0,0,199,193,1,0,0,0,199,195,1,0,0,0,200,23,1,
        0,0,0,201,210,5,1,0,0,202,207,5,53,0,0,203,204,5,29,0,0,204,206,
        5,53,0,0,205,203,1,0,0,0,206,209,1,0,0,0,207,205,1,0,0,0,207,208,
        1,0,0,0,208,211,1,0,0,0,209,207,1,0,0,0,210,202,1,0,0,0,210,211,
        1,0,0,0,211,212,1,0,0,0,212,213,5,2,0,0,213,25,1,0,0,0,214,223,5,
        1,0,0,215,220,3,28,14,0,216,217,5,29,0,0,217,219,3,28,14,0,218,216,
        1,0,0,0,219,222,1,0,0,0,220,218,1,0,0,0,220,221,1,0,0,0,221,224,
        1,0,0,0,222,220,1,0,0,0,223,215,1,0,0,0,223,224,1,0,0,0,224,225,
        1,0,0,0,225,226,5,2,0,0,226,27,1,0,0,0,227,228,7,1,0,0,228,29,1,
        0,0,0,229,230,5,31,0,0,230,231,5,53,0,0,231,232,5,32,0,0,232,237,
        5,55,0,0,233,234,5,29,0,0,234,236,5,55,0,0,235,233,1,0,0,0,236,239,
        1,0,0,0,237,235,1,0,0,0,237,238,1,0,0,0,238,290,1,0,0,0,239,237,
        1,0,0,0,240,241,5,33,0,0,241,242,5,53,0,0,242,243,5,32,0,0,243,290,
        5,55,0,0,244,245,5,34,0,0,245,246,5,53,0,0,246,247,5,35,0,0,247,
        248,3,32,16,0,248,249,5,36,0,0,249,250,5,53,0,0,250,290,1,0,0,0,
        251,252,5,37,0,0,252,253,5,53,0,0,253,254,5,36,0,0,254,290,5,53,
        0,0,255,256,5,38,0,0,256,257,5,53,0,0,257,258,5,29,0,0,258,290,5,
        53,0,0,259,260,5,39,0,0,260,290,5,53,0,0,261,262,5,40,0,0,262,290,
        5,53,0,0,263,264,3,34,17,0,264,265,5,53,0,0,265,266,5,29,0,0,266,
        267,5,53,0,0,267,268,5,36,0,0,268,269,5,53,0,0,269,290,1,0,0,0,270,
        271,3,36,18,0,271,272,5,53,0,0,272,273,5,36,0,0,273,274,5,53,0,0,
        274,290,1,0,0,0,275,276,5,41,0,0,276,277,5,53,0,0,277,278,5,35,0,
        0,278,281,3,38,19,0,279,280,5,42,0,0,280,282,5,55,0,0,281,279,1,
        0,0,0,281,282,1,0,0,0,282,290,1,0,0,0,283,284,5,43,0,0,284,290,5,
        53,0,0,285,286,5,44,0,0,286,287,5,53,0,0,287,288,5,32,0,0,288,290,
        5,55,0,0,289,229,1,0,0,0,289,240,1,0,0,0,289,244,1,0,0,0,289,251,
        1,0,0,0,289,255,1,0,0,0,289,259,1,0,0,0,289,261,1,0,0,0,289,263,
        1,0,0,0,289,270,1,0,0,0,289,275,1,0,0,0,289,283,1,0,0,0,289,285,
        1,0,0,0,290,31,1,0,0,0,291,292,7,2,0,0,292,33,1,0,0,0,293,294,7,
        3,0,0,294,35,1,0,0,0,295,296,7,4,0,0,296,37,1,0,0,0,297,298,7,5,
        0,0,298,39,1,0,0,0,23,43,50,58,76,80,89,96,98,134,138,144,182,187,
        191,197,199,207,210,220,223,237,281,289
    ]

class AutomataLangParser ( Parser ):

    grammarFileName = "AutomataLang.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'{'", "'}'", "'afnd'", "'='", "'regex'", 
                     "'sobre'", "'gramatica'", "'->'", "'|'", "'afd'", "'ap'", 
                     "'mt'", "'alfabeto'", "':'", "'estados'", "'inicial'", 
                     "'finales'", "'pila'", "'fondo'", "'cinta'", "'blanco'", 
                     "'acepta'", "'por'", "'transiciones'", "'estado'", 
                     "'final'", "'vacia'", "'('", "','", "')'", "'probar'", 
                     "'con'", "'traza'", "'convertir'", "'en'", "'como'", 
                     "'minimizar'", "'equivalentes'", "'graficar'", "'describir'", 
                     "'generar'", "'archivo'", "'ll1'", "'analizar'", "'union'", 
                     "'interseccion'", "'concatenar'", "'complemento'", 
                     "'estrella'", "'python'", "'javascript'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "EPSILON", "ID", "NUMERO", "CADENA", "CARACTER", "COMENTARIO", 
                      "ESPACIOS" ]

    RULE_programa = 0
    RULE_sentencia = 1
    RULE_definicion = 2
    RULE_produccion = 3
    RULE_alternativa = 4
    RULE_tipoAutomata = 5
    RULE_propiedad = 6
    RULE_criterioAceptacion = 7
    RULE_transicion = 8
    RULE_entrada = 9
    RULE_destino = 10
    RULE_secuenciaPila = 11
    RULE_conjuntoEstados = 12
    RULE_conjuntoSimbolos = 13
    RULE_simbolo = 14
    RULE_comando = 15
    RULE_tipoDestino = 16
    RULE_operacionBinaria = 17
    RULE_operacionUnaria = 18
    RULE_lenguajeDestino = 19

    ruleNames =  [ "programa", "sentencia", "definicion", "produccion", 
                   "alternativa", "tipoAutomata", "propiedad", "criterioAceptacion", 
                   "transicion", "entrada", "destino", "secuenciaPila", 
                   "conjuntoEstados", "conjuntoSimbolos", "simbolo", "comando", 
                   "tipoDestino", "operacionBinaria", "operacionUnaria", 
                   "lenguajeDestino" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    T__21=22
    T__22=23
    T__23=24
    T__24=25
    T__25=26
    T__26=27
    T__27=28
    T__28=29
    T__29=30
    T__30=31
    T__31=32
    T__32=33
    T__33=34
    T__34=35
    T__35=36
    T__36=37
    T__37=38
    T__38=39
    T__39=40
    T__40=41
    T__41=42
    T__42=43
    T__43=44
    T__44=45
    T__45=46
    T__46=47
    T__47=48
    T__48=49
    T__49=50
    T__50=51
    EPSILON=52
    ID=53
    NUMERO=54
    CADENA=55
    CARACTER=56
    COMENTARIO=57
    ESPACIOS=58

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(AutomataLangParser.EOF, 0)

        def sentencia(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(AutomataLangParser.SentenciaContext)
            else:
                return self.getTypedRuleContext(AutomataLangParser.SentenciaContext,i)


        def getRuleIndex(self):
            return AutomataLangParser.RULE_programa

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrograma" ):
                listener.enterPrograma(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrograma" ):
                listener.exitPrograma(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrograma" ):
                return visitor.visitPrograma(self)
            else:
                return visitor.visitChildren(self)




    def programa(self):

        localctx = AutomataLangParser.ProgramaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_programa)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 43
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 1121392338672776) != 0):
                self.state = 40
                self.sentencia()
                self.state = 45
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 46
            self.match(AutomataLangParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentenciaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def definicion(self):
            return self.getTypedRuleContext(AutomataLangParser.DefinicionContext,0)


        def comando(self):
            return self.getTypedRuleContext(AutomataLangParser.ComandoContext,0)


        def getRuleIndex(self):
            return AutomataLangParser.RULE_sentencia

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSentencia" ):
                listener.enterSentencia(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSentencia" ):
                listener.exitSentencia(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentencia" ):
                return visitor.visitSentencia(self)
            else:
                return visitor.visitChildren(self)




    def sentencia(self):

        localctx = AutomataLangParser.SentenciaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_sentencia)
        try:
            self.state = 50
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3, 7, 10, 11, 12]:
                self.enterOuterAlt(localctx, 1)
                self.state = 48
                self.definicion()
                pass
            elif token in [31, 33, 34, 37, 38, 39, 40, 41, 43, 44, 45, 46, 47, 48, 49]:
                self.enterOuterAlt(localctx, 2)
                self.state = 49
                self.comando()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DefinicionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return AutomataLangParser.RULE_definicion

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class DefinicionExplicitaContext(DefinicionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.DefinicionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def tipoAutomata(self):
            return self.getTypedRuleContext(AutomataLangParser.TipoAutomataContext,0)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)
        def propiedad(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(AutomataLangParser.PropiedadContext)
            else:
                return self.getTypedRuleContext(AutomataLangParser.PropiedadContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDefinicionExplicita" ):
                listener.enterDefinicionExplicita(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDefinicionExplicita" ):
                listener.exitDefinicionExplicita(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefinicionExplicita" ):
                return visitor.visitDefinicionExplicita(self)
            else:
                return visitor.visitChildren(self)


    class DefinicionRegexContext(DefinicionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.DefinicionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)
        def CADENA(self):
            return self.getToken(AutomataLangParser.CADENA, 0)
        def conjuntoSimbolos(self):
            return self.getTypedRuleContext(AutomataLangParser.ConjuntoSimbolosContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDefinicionRegex" ):
                listener.enterDefinicionRegex(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDefinicionRegex" ):
                listener.exitDefinicionRegex(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefinicionRegex" ):
                return visitor.visitDefinicionRegex(self)
            else:
                return visitor.visitChildren(self)


    class DefinicionGramaticaContext(DefinicionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.DefinicionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)
        def produccion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(AutomataLangParser.ProduccionContext)
            else:
                return self.getTypedRuleContext(AutomataLangParser.ProduccionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDefinicionGramatica" ):
                listener.enterDefinicionGramatica(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDefinicionGramatica" ):
                listener.exitDefinicionGramatica(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDefinicionGramatica" ):
                return visitor.visitDefinicionGramatica(self)
            else:
                return visitor.visitChildren(self)



    def definicion(self):

        localctx = AutomataLangParser.DefinicionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_definicion)
        self._la = 0 # Token type
        try:
            self.state = 80
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
            if la_ == 1:
                localctx = AutomataLangParser.DefinicionExplicitaContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 52
                self.tipoAutomata()
                self.state = 53
                self.match(AutomataLangParser.ID)
                self.state = 54
                self.match(AutomataLangParser.T__0)
                self.state = 58
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while (((_la) & ~0x3f) == 0 and ((1 << _la) & 25141248) != 0):
                    self.state = 55
                    self.propiedad()
                    self.state = 60
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 61
                self.match(AutomataLangParser.T__1)
                pass

            elif la_ == 2:
                localctx = AutomataLangParser.DefinicionRegexContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 63
                self.match(AutomataLangParser.T__2)
                self.state = 64
                self.match(AutomataLangParser.ID)
                self.state = 65
                self.match(AutomataLangParser.T__3)
                self.state = 66
                self.match(AutomataLangParser.T__4)
                self.state = 67
                self.match(AutomataLangParser.CADENA)
                self.state = 68
                self.match(AutomataLangParser.T__5)
                self.state = 69
                self.conjuntoSimbolos()
                pass

            elif la_ == 3:
                localctx = AutomataLangParser.DefinicionGramaticaContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 70
                self.match(AutomataLangParser.T__6)
                self.state = 71
                self.match(AutomataLangParser.ID)
                self.state = 72
                self.match(AutomataLangParser.T__0)
                self.state = 74 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while True:
                    self.state = 73
                    self.produccion()
                    self.state = 76 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if not (_la==53):
                        break

                self.state = 78
                self.match(AutomataLangParser.T__1)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ProduccionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)

        def alternativa(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(AutomataLangParser.AlternativaContext)
            else:
                return self.getTypedRuleContext(AutomataLangParser.AlternativaContext,i)


        def getRuleIndex(self):
            return AutomataLangParser.RULE_produccion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProduccion" ):
                listener.enterProduccion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProduccion" ):
                listener.exitProduccion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProduccion" ):
                return visitor.visitProduccion(self)
            else:
                return visitor.visitChildren(self)




    def produccion(self):

        localctx = AutomataLangParser.ProduccionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_produccion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 82
            self.match(AutomataLangParser.ID)
            self.state = 83
            self.match(AutomataLangParser.T__7)
            self.state = 84
            self.alternativa()
            self.state = 89
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==9:
                self.state = 85
                self.match(AutomataLangParser.T__8)
                self.state = 86
                self.alternativa()
                self.state = 91
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AlternativaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EPSILON(self):
            return self.getToken(AutomataLangParser.EPSILON, 0)

        def simbolo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(AutomataLangParser.SimboloContext)
            else:
                return self.getTypedRuleContext(AutomataLangParser.SimboloContext,i)


        def getRuleIndex(self):
            return AutomataLangParser.RULE_alternativa

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAlternativa" ):
                listener.enterAlternativa(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAlternativa" ):
                listener.exitAlternativa(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAlternativa" ):
                return visitor.visitAlternativa(self)
            else:
                return visitor.visitChildren(self)




    def alternativa(self):

        localctx = AutomataLangParser.AlternativaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_alternativa)
        try:
            self.state = 98
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [52]:
                self.enterOuterAlt(localctx, 1)
                self.state = 92
                self.match(AutomataLangParser.EPSILON)
                pass
            elif token in [53, 54, 56]:
                self.enterOuterAlt(localctx, 2)
                self.state = 94 
                self._errHandler.sync(self)
                _alt = 1
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt == 1:
                        self.state = 93
                        self.simbolo()

                    else:
                        raise NoViableAltException(self)
                    self.state = 96 
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,6,self._ctx)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TipoAutomataContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return AutomataLangParser.RULE_tipoAutomata

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTipoAutomata" ):
                listener.enterTipoAutomata(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTipoAutomata" ):
                listener.exitTipoAutomata(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipoAutomata" ):
                return visitor.visitTipoAutomata(self)
            else:
                return visitor.visitChildren(self)




    def tipoAutomata(self):

        localctx = AutomataLangParser.TipoAutomataContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_tipoAutomata)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 100
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 7176) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PropiedadContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return AutomataLangParser.RULE_propiedad

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class PropiedadAlfabetoContext(PropiedadContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.PropiedadContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def conjuntoSimbolos(self):
            return self.getTypedRuleContext(AutomataLangParser.ConjuntoSimbolosContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPropiedadAlfabeto" ):
                listener.enterPropiedadAlfabeto(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPropiedadAlfabeto" ):
                listener.exitPropiedadAlfabeto(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPropiedadAlfabeto" ):
                return visitor.visitPropiedadAlfabeto(self)
            else:
                return visitor.visitChildren(self)


    class PropiedadEstadosContext(PropiedadContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.PropiedadContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def conjuntoEstados(self):
            return self.getTypedRuleContext(AutomataLangParser.ConjuntoEstadosContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPropiedadEstados" ):
                listener.enterPropiedadEstados(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPropiedadEstados" ):
                listener.exitPropiedadEstados(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPropiedadEstados" ):
                return visitor.visitPropiedadEstados(self)
            else:
                return visitor.visitChildren(self)


    class PropiedadInicialContext(PropiedadContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.PropiedadContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPropiedadInicial" ):
                listener.enterPropiedadInicial(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPropiedadInicial" ):
                listener.exitPropiedadInicial(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPropiedadInicial" ):
                return visitor.visitPropiedadInicial(self)
            else:
                return visitor.visitChildren(self)


    class PropiedadFinalesContext(PropiedadContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.PropiedadContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def conjuntoEstados(self):
            return self.getTypedRuleContext(AutomataLangParser.ConjuntoEstadosContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPropiedadFinales" ):
                listener.enterPropiedadFinales(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPropiedadFinales" ):
                listener.exitPropiedadFinales(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPropiedadFinales" ):
                return visitor.visitPropiedadFinales(self)
            else:
                return visitor.visitChildren(self)


    class PropiedadPilaContext(PropiedadContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.PropiedadContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def conjuntoSimbolos(self):
            return self.getTypedRuleContext(AutomataLangParser.ConjuntoSimbolosContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPropiedadPila" ):
                listener.enterPropiedadPila(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPropiedadPila" ):
                listener.exitPropiedadPila(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPropiedadPila" ):
                return visitor.visitPropiedadPila(self)
            else:
                return visitor.visitChildren(self)


    class PropiedadFondoContext(PropiedadContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.PropiedadContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def simbolo(self):
            return self.getTypedRuleContext(AutomataLangParser.SimboloContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPropiedadFondo" ):
                listener.enterPropiedadFondo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPropiedadFondo" ):
                listener.exitPropiedadFondo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPropiedadFondo" ):
                return visitor.visitPropiedadFondo(self)
            else:
                return visitor.visitChildren(self)


    class PropiedadCintaContext(PropiedadContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.PropiedadContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def conjuntoSimbolos(self):
            return self.getTypedRuleContext(AutomataLangParser.ConjuntoSimbolosContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPropiedadCinta" ):
                listener.enterPropiedadCinta(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPropiedadCinta" ):
                listener.exitPropiedadCinta(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPropiedadCinta" ):
                return visitor.visitPropiedadCinta(self)
            else:
                return visitor.visitChildren(self)


    class PropiedadBlancoContext(PropiedadContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.PropiedadContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def simbolo(self):
            return self.getTypedRuleContext(AutomataLangParser.SimboloContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPropiedadBlanco" ):
                listener.enterPropiedadBlanco(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPropiedadBlanco" ):
                listener.exitPropiedadBlanco(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPropiedadBlanco" ):
                return visitor.visitPropiedadBlanco(self)
            else:
                return visitor.visitChildren(self)


    class PropiedadAceptacionContext(PropiedadContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.PropiedadContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def criterioAceptacion(self):
            return self.getTypedRuleContext(AutomataLangParser.CriterioAceptacionContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPropiedadAceptacion" ):
                listener.enterPropiedadAceptacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPropiedadAceptacion" ):
                listener.exitPropiedadAceptacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPropiedadAceptacion" ):
                return visitor.visitPropiedadAceptacion(self)
            else:
                return visitor.visitChildren(self)


    class PropiedadTransicionesContext(PropiedadContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.PropiedadContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def transicion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(AutomataLangParser.TransicionContext)
            else:
                return self.getTypedRuleContext(AutomataLangParser.TransicionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPropiedadTransiciones" ):
                listener.enterPropiedadTransiciones(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPropiedadTransiciones" ):
                listener.exitPropiedadTransiciones(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPropiedadTransiciones" ):
                return visitor.visitPropiedadTransiciones(self)
            else:
                return visitor.visitChildren(self)



    def propiedad(self):

        localctx = AutomataLangParser.PropiedadContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_propiedad)
        self._la = 0 # Token type
        try:
            self.state = 138
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [13]:
                localctx = AutomataLangParser.PropiedadAlfabetoContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 102
                self.match(AutomataLangParser.T__12)
                self.state = 103
                self.match(AutomataLangParser.T__13)
                self.state = 104
                self.conjuntoSimbolos()
                pass
            elif token in [15]:
                localctx = AutomataLangParser.PropiedadEstadosContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 105
                self.match(AutomataLangParser.T__14)
                self.state = 106
                self.match(AutomataLangParser.T__13)
                self.state = 107
                self.conjuntoEstados()
                pass
            elif token in [16]:
                localctx = AutomataLangParser.PropiedadInicialContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 108
                self.match(AutomataLangParser.T__15)
                self.state = 109
                self.match(AutomataLangParser.T__13)
                self.state = 110
                self.match(AutomataLangParser.ID)
                pass
            elif token in [17]:
                localctx = AutomataLangParser.PropiedadFinalesContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 111
                self.match(AutomataLangParser.T__16)
                self.state = 112
                self.match(AutomataLangParser.T__13)
                self.state = 113
                self.conjuntoEstados()
                pass
            elif token in [18]:
                localctx = AutomataLangParser.PropiedadPilaContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 114
                self.match(AutomataLangParser.T__17)
                self.state = 115
                self.match(AutomataLangParser.T__13)
                self.state = 116
                self.conjuntoSimbolos()
                pass
            elif token in [19]:
                localctx = AutomataLangParser.PropiedadFondoContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 117
                self.match(AutomataLangParser.T__18)
                self.state = 118
                self.match(AutomataLangParser.T__13)
                self.state = 119
                self.simbolo()
                pass
            elif token in [20]:
                localctx = AutomataLangParser.PropiedadCintaContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 120
                self.match(AutomataLangParser.T__19)
                self.state = 121
                self.match(AutomataLangParser.T__13)
                self.state = 122
                self.conjuntoSimbolos()
                pass
            elif token in [21]:
                localctx = AutomataLangParser.PropiedadBlancoContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 123
                self.match(AutomataLangParser.T__20)
                self.state = 124
                self.match(AutomataLangParser.T__13)
                self.state = 125
                self.simbolo()
                pass
            elif token in [22]:
                localctx = AutomataLangParser.PropiedadAceptacionContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 126
                self.match(AutomataLangParser.T__21)
                self.state = 127
                self.match(AutomataLangParser.T__22)
                self.state = 128
                self.criterioAceptacion()
                pass
            elif token in [24]:
                localctx = AutomataLangParser.PropiedadTransicionesContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 129
                self.match(AutomataLangParser.T__23)
                self.state = 130
                self.match(AutomataLangParser.T__0)
                self.state = 134
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==28:
                    self.state = 131
                    self.transicion()
                    self.state = 136
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 137
                self.match(AutomataLangParser.T__1)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CriterioAceptacionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return AutomataLangParser.RULE_criterioAceptacion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCriterioAceptacion" ):
                listener.enterCriterioAceptacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCriterioAceptacion" ):
                listener.exitCriterioAceptacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCriterioAceptacion" ):
                return visitor.visitCriterioAceptacion(self)
            else:
                return visitor.visitChildren(self)




    def criterioAceptacion(self):

        localctx = AutomataLangParser.CriterioAceptacionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_criterioAceptacion)
        try:
            self.state = 144
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [25]:
                self.enterOuterAlt(localctx, 1)
                self.state = 140
                self.match(AutomataLangParser.T__24)
                self.state = 141
                self.match(AutomataLangParser.T__25)
                pass
            elif token in [18]:
                self.enterOuterAlt(localctx, 2)
                self.state = 142
                self.match(AutomataLangParser.T__17)
                self.state = 143
                self.match(AutomataLangParser.T__26)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TransicionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return AutomataLangParser.RULE_transicion

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class TransicionFinitaContext(TransicionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.TransicionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)
        def entrada(self):
            return self.getTypedRuleContext(AutomataLangParser.EntradaContext,0)

        def destino(self):
            return self.getTypedRuleContext(AutomataLangParser.DestinoContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTransicionFinita" ):
                listener.enterTransicionFinita(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTransicionFinita" ):
                listener.exitTransicionFinita(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTransicionFinita" ):
                return visitor.visitTransicionFinita(self)
            else:
                return visitor.visitChildren(self)


    class TransicionPilaContext(TransicionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.TransicionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(AutomataLangParser.ID)
            else:
                return self.getToken(AutomataLangParser.ID, i)
        def entrada(self):
            return self.getTypedRuleContext(AutomataLangParser.EntradaContext,0)

        def simbolo(self):
            return self.getTypedRuleContext(AutomataLangParser.SimboloContext,0)

        def secuenciaPila(self):
            return self.getTypedRuleContext(AutomataLangParser.SecuenciaPilaContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTransicionPila" ):
                listener.enterTransicionPila(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTransicionPila" ):
                listener.exitTransicionPila(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTransicionPila" ):
                return visitor.visitTransicionPila(self)
            else:
                return visitor.visitChildren(self)


    class TransicionTuringContext(TransicionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.TransicionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(AutomataLangParser.ID)
            else:
                return self.getToken(AutomataLangParser.ID, i)
        def simbolo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(AutomataLangParser.SimboloContext)
            else:
                return self.getTypedRuleContext(AutomataLangParser.SimboloContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTransicionTuring" ):
                listener.enterTransicionTuring(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTransicionTuring" ):
                listener.exitTransicionTuring(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTransicionTuring" ):
                return visitor.visitTransicionTuring(self)
            else:
                return visitor.visitChildren(self)



    def transicion(self):

        localctx = AutomataLangParser.TransicionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_transicion)
        try:
            self.state = 182
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
            if la_ == 1:
                localctx = AutomataLangParser.TransicionFinitaContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 146
                self.match(AutomataLangParser.T__27)
                self.state = 147
                self.match(AutomataLangParser.ID)
                self.state = 148
                self.match(AutomataLangParser.T__28)
                self.state = 149
                self.entrada()
                self.state = 150
                self.match(AutomataLangParser.T__29)
                self.state = 151
                self.match(AutomataLangParser.T__7)
                self.state = 152
                self.destino()
                pass

            elif la_ == 2:
                localctx = AutomataLangParser.TransicionPilaContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 154
                self.match(AutomataLangParser.T__27)
                self.state = 155
                self.match(AutomataLangParser.ID)
                self.state = 156
                self.match(AutomataLangParser.T__28)
                self.state = 157
                self.entrada()
                self.state = 158
                self.match(AutomataLangParser.T__28)
                self.state = 159
                self.simbolo()
                self.state = 160
                self.match(AutomataLangParser.T__29)
                self.state = 161
                self.match(AutomataLangParser.T__7)
                self.state = 162
                self.match(AutomataLangParser.T__27)
                self.state = 163
                self.match(AutomataLangParser.ID)
                self.state = 164
                self.match(AutomataLangParser.T__28)
                self.state = 165
                self.secuenciaPila()
                self.state = 166
                self.match(AutomataLangParser.T__29)
                pass

            elif la_ == 3:
                localctx = AutomataLangParser.TransicionTuringContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 168
                self.match(AutomataLangParser.T__27)
                self.state = 169
                self.match(AutomataLangParser.ID)
                self.state = 170
                self.match(AutomataLangParser.T__28)
                self.state = 171
                self.simbolo()
                self.state = 172
                self.match(AutomataLangParser.T__29)
                self.state = 173
                self.match(AutomataLangParser.T__7)
                self.state = 174
                self.match(AutomataLangParser.T__27)
                self.state = 175
                self.match(AutomataLangParser.ID)
                self.state = 176
                self.match(AutomataLangParser.T__28)
                self.state = 177
                self.simbolo()
                self.state = 178
                self.match(AutomataLangParser.T__28)
                self.state = 179
                self.match(AutomataLangParser.ID)
                self.state = 180
                self.match(AutomataLangParser.T__29)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EntradaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def simbolo(self):
            return self.getTypedRuleContext(AutomataLangParser.SimboloContext,0)


        def conjuntoSimbolos(self):
            return self.getTypedRuleContext(AutomataLangParser.ConjuntoSimbolosContext,0)


        def EPSILON(self):
            return self.getToken(AutomataLangParser.EPSILON, 0)

        def getRuleIndex(self):
            return AutomataLangParser.RULE_entrada

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEntrada" ):
                listener.enterEntrada(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEntrada" ):
                listener.exitEntrada(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEntrada" ):
                return visitor.visitEntrada(self)
            else:
                return visitor.visitChildren(self)




    def entrada(self):

        localctx = AutomataLangParser.EntradaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_entrada)
        try:
            self.state = 187
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [53, 54, 56]:
                self.enterOuterAlt(localctx, 1)
                self.state = 184
                self.simbolo()
                pass
            elif token in [1]:
                self.enterOuterAlt(localctx, 2)
                self.state = 185
                self.conjuntoSimbolos()
                pass
            elif token in [52]:
                self.enterOuterAlt(localctx, 3)
                self.state = 186
                self.match(AutomataLangParser.EPSILON)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DestinoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)

        def conjuntoEstados(self):
            return self.getTypedRuleContext(AutomataLangParser.ConjuntoEstadosContext,0)


        def getRuleIndex(self):
            return AutomataLangParser.RULE_destino

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDestino" ):
                listener.enterDestino(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDestino" ):
                listener.exitDestino(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDestino" ):
                return visitor.visitDestino(self)
            else:
                return visitor.visitChildren(self)




    def destino(self):

        localctx = AutomataLangParser.DestinoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_destino)
        try:
            self.state = 191
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [53]:
                self.enterOuterAlt(localctx, 1)
                self.state = 189
                self.match(AutomataLangParser.ID)
                pass
            elif token in [1]:
                self.enterOuterAlt(localctx, 2)
                self.state = 190
                self.conjuntoEstados()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SecuenciaPilaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EPSILON(self):
            return self.getToken(AutomataLangParser.EPSILON, 0)

        def simbolo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(AutomataLangParser.SimboloContext)
            else:
                return self.getTypedRuleContext(AutomataLangParser.SimboloContext,i)


        def getRuleIndex(self):
            return AutomataLangParser.RULE_secuenciaPila

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSecuenciaPila" ):
                listener.enterSecuenciaPila(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSecuenciaPila" ):
                listener.exitSecuenciaPila(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSecuenciaPila" ):
                return visitor.visitSecuenciaPila(self)
            else:
                return visitor.visitChildren(self)




    def secuenciaPila(self):

        localctx = AutomataLangParser.SecuenciaPilaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_secuenciaPila)
        self._la = 0 # Token type
        try:
            self.state = 199
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [52]:
                self.enterOuterAlt(localctx, 1)
                self.state = 193
                self.match(AutomataLangParser.EPSILON)
                pass
            elif token in [53, 54, 56]:
                self.enterOuterAlt(localctx, 2)
                self.state = 195 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while True:
                    self.state = 194
                    self.simbolo()
                    self.state = 197 
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 99079191802150912) != 0)):
                        break

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConjuntoEstadosContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(AutomataLangParser.ID)
            else:
                return self.getToken(AutomataLangParser.ID, i)

        def getRuleIndex(self):
            return AutomataLangParser.RULE_conjuntoEstados

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConjuntoEstados" ):
                listener.enterConjuntoEstados(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConjuntoEstados" ):
                listener.exitConjuntoEstados(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConjuntoEstados" ):
                return visitor.visitConjuntoEstados(self)
            else:
                return visitor.visitChildren(self)




    def conjuntoEstados(self):

        localctx = AutomataLangParser.ConjuntoEstadosContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_conjuntoEstados)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 201
            self.match(AutomataLangParser.T__0)
            self.state = 210
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==53:
                self.state = 202
                self.match(AutomataLangParser.ID)
                self.state = 207
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==29:
                    self.state = 203
                    self.match(AutomataLangParser.T__28)
                    self.state = 204
                    self.match(AutomataLangParser.ID)
                    self.state = 209
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 212
            self.match(AutomataLangParser.T__1)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConjuntoSimbolosContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def simbolo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(AutomataLangParser.SimboloContext)
            else:
                return self.getTypedRuleContext(AutomataLangParser.SimboloContext,i)


        def getRuleIndex(self):
            return AutomataLangParser.RULE_conjuntoSimbolos

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConjuntoSimbolos" ):
                listener.enterConjuntoSimbolos(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConjuntoSimbolos" ):
                listener.exitConjuntoSimbolos(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConjuntoSimbolos" ):
                return visitor.visitConjuntoSimbolos(self)
            else:
                return visitor.visitChildren(self)




    def conjuntoSimbolos(self):

        localctx = AutomataLangParser.ConjuntoSimbolosContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_conjuntoSimbolos)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 214
            self.match(AutomataLangParser.T__0)
            self.state = 223
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 99079191802150912) != 0):
                self.state = 215
                self.simbolo()
                self.state = 220
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==29:
                    self.state = 216
                    self.match(AutomataLangParser.T__28)
                    self.state = 217
                    self.simbolo()
                    self.state = 222
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 225
            self.match(AutomataLangParser.T__1)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SimboloContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)

        def NUMERO(self):
            return self.getToken(AutomataLangParser.NUMERO, 0)

        def CARACTER(self):
            return self.getToken(AutomataLangParser.CARACTER, 0)

        def getRuleIndex(self):
            return AutomataLangParser.RULE_simbolo

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSimbolo" ):
                listener.enterSimbolo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSimbolo" ):
                listener.exitSimbolo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSimbolo" ):
                return visitor.visitSimbolo(self)
            else:
                return visitor.visitChildren(self)




    def simbolo(self):

        localctx = AutomataLangParser.SimboloContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_simbolo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 227
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 99079191802150912) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComandoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return AutomataLangParser.RULE_comando

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class ComandoProbarContext(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)
        def CADENA(self, i:int=None):
            if i is None:
                return self.getTokens(AutomataLangParser.CADENA)
            else:
                return self.getToken(AutomataLangParser.CADENA, i)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoProbar" ):
                listener.enterComandoProbar(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoProbar" ):
                listener.exitComandoProbar(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoProbar" ):
                return visitor.visitComandoProbar(self)
            else:
                return visitor.visitChildren(self)


    class ComandoTrazaContext(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)
        def CADENA(self):
            return self.getToken(AutomataLangParser.CADENA, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoTraza" ):
                listener.enterComandoTraza(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoTraza" ):
                listener.exitComandoTraza(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoTraza" ):
                return visitor.visitComandoTraza(self)
            else:
                return visitor.visitChildren(self)


    class ComandoConvertirContext(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(AutomataLangParser.ID)
            else:
                return self.getToken(AutomataLangParser.ID, i)
        def tipoDestino(self):
            return self.getTypedRuleContext(AutomataLangParser.TipoDestinoContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoConvertir" ):
                listener.enterComandoConvertir(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoConvertir" ):
                listener.exitComandoConvertir(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoConvertir" ):
                return visitor.visitComandoConvertir(self)
            else:
                return visitor.visitChildren(self)


    class ComandoMinimizarContext(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(AutomataLangParser.ID)
            else:
                return self.getToken(AutomataLangParser.ID, i)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoMinimizar" ):
                listener.enterComandoMinimizar(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoMinimizar" ):
                listener.exitComandoMinimizar(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoMinimizar" ):
                return visitor.visitComandoMinimizar(self)
            else:
                return visitor.visitChildren(self)


    class ComandoEquivalentesContext(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(AutomataLangParser.ID)
            else:
                return self.getToken(AutomataLangParser.ID, i)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoEquivalentes" ):
                listener.enterComandoEquivalentes(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoEquivalentes" ):
                listener.exitComandoEquivalentes(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoEquivalentes" ):
                return visitor.visitComandoEquivalentes(self)
            else:
                return visitor.visitChildren(self)


    class ComandoGraficarContext(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoGraficar" ):
                listener.enterComandoGraficar(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoGraficar" ):
                listener.exitComandoGraficar(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoGraficar" ):
                return visitor.visitComandoGraficar(self)
            else:
                return visitor.visitChildren(self)


    class ComandoDescribirContext(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoDescribir" ):
                listener.enterComandoDescribir(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoDescribir" ):
                listener.exitComandoDescribir(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoDescribir" ):
                return visitor.visitComandoDescribir(self)
            else:
                return visitor.visitChildren(self)


    class ComandoOperacionBinariaContext(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def operacionBinaria(self):
            return self.getTypedRuleContext(AutomataLangParser.OperacionBinariaContext,0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(AutomataLangParser.ID)
            else:
                return self.getToken(AutomataLangParser.ID, i)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoOperacionBinaria" ):
                listener.enterComandoOperacionBinaria(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoOperacionBinaria" ):
                listener.exitComandoOperacionBinaria(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoOperacionBinaria" ):
                return visitor.visitComandoOperacionBinaria(self)
            else:
                return visitor.visitChildren(self)


    class ComandoOperacionUnariaContext(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def operacionUnaria(self):
            return self.getTypedRuleContext(AutomataLangParser.OperacionUnariaContext,0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(AutomataLangParser.ID)
            else:
                return self.getToken(AutomataLangParser.ID, i)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoOperacionUnaria" ):
                listener.enterComandoOperacionUnaria(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoOperacionUnaria" ):
                listener.exitComandoOperacionUnaria(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoOperacionUnaria" ):
                return visitor.visitComandoOperacionUnaria(self)
            else:
                return visitor.visitChildren(self)


    class ComandoGenerarContext(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)
        def lenguajeDestino(self):
            return self.getTypedRuleContext(AutomataLangParser.LenguajeDestinoContext,0)

        def CADENA(self):
            return self.getToken(AutomataLangParser.CADENA, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoGenerar" ):
                listener.enterComandoGenerar(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoGenerar" ):
                listener.exitComandoGenerar(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoGenerar" ):
                return visitor.visitComandoGenerar(self)
            else:
                return visitor.visitChildren(self)


    class ComandoLL1Context(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoLL1" ):
                listener.enterComandoLL1(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoLL1" ):
                listener.exitComandoLL1(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoLL1" ):
                return visitor.visitComandoLL1(self)
            else:
                return visitor.visitChildren(self)


    class ComandoAnalizarContext(ComandoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a AutomataLangParser.ComandoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(AutomataLangParser.ID, 0)
        def CADENA(self):
            return self.getToken(AutomataLangParser.CADENA, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComandoAnalizar" ):
                listener.enterComandoAnalizar(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComandoAnalizar" ):
                listener.exitComandoAnalizar(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComandoAnalizar" ):
                return visitor.visitComandoAnalizar(self)
            else:
                return visitor.visitChildren(self)



    def comando(self):

        localctx = AutomataLangParser.ComandoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_comando)
        self._la = 0 # Token type
        try:
            self.state = 289
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [31]:
                localctx = AutomataLangParser.ComandoProbarContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 229
                self.match(AutomataLangParser.T__30)
                self.state = 230
                self.match(AutomataLangParser.ID)
                self.state = 231
                self.match(AutomataLangParser.T__31)
                self.state = 232
                self.match(AutomataLangParser.CADENA)
                self.state = 237
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==29:
                    self.state = 233
                    self.match(AutomataLangParser.T__28)
                    self.state = 234
                    self.match(AutomataLangParser.CADENA)
                    self.state = 239
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            elif token in [33]:
                localctx = AutomataLangParser.ComandoTrazaContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 240
                self.match(AutomataLangParser.T__32)
                self.state = 241
                self.match(AutomataLangParser.ID)
                self.state = 242
                self.match(AutomataLangParser.T__31)
                self.state = 243
                self.match(AutomataLangParser.CADENA)
                pass
            elif token in [34]:
                localctx = AutomataLangParser.ComandoConvertirContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 244
                self.match(AutomataLangParser.T__33)
                self.state = 245
                self.match(AutomataLangParser.ID)
                self.state = 246
                self.match(AutomataLangParser.T__34)
                self.state = 247
                self.tipoDestino()
                self.state = 248
                self.match(AutomataLangParser.T__35)
                self.state = 249
                self.match(AutomataLangParser.ID)
                pass
            elif token in [37]:
                localctx = AutomataLangParser.ComandoMinimizarContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 251
                self.match(AutomataLangParser.T__36)
                self.state = 252
                self.match(AutomataLangParser.ID)
                self.state = 253
                self.match(AutomataLangParser.T__35)
                self.state = 254
                self.match(AutomataLangParser.ID)
                pass
            elif token in [38]:
                localctx = AutomataLangParser.ComandoEquivalentesContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 255
                self.match(AutomataLangParser.T__37)
                self.state = 256
                self.match(AutomataLangParser.ID)
                self.state = 257
                self.match(AutomataLangParser.T__28)
                self.state = 258
                self.match(AutomataLangParser.ID)
                pass
            elif token in [39]:
                localctx = AutomataLangParser.ComandoGraficarContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 259
                self.match(AutomataLangParser.T__38)
                self.state = 260
                self.match(AutomataLangParser.ID)
                pass
            elif token in [40]:
                localctx = AutomataLangParser.ComandoDescribirContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 261
                self.match(AutomataLangParser.T__39)
                self.state = 262
                self.match(AutomataLangParser.ID)
                pass
            elif token in [45, 46, 47]:
                localctx = AutomataLangParser.ComandoOperacionBinariaContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 263
                self.operacionBinaria()
                self.state = 264
                self.match(AutomataLangParser.ID)
                self.state = 265
                self.match(AutomataLangParser.T__28)
                self.state = 266
                self.match(AutomataLangParser.ID)
                self.state = 267
                self.match(AutomataLangParser.T__35)
                self.state = 268
                self.match(AutomataLangParser.ID)
                pass
            elif token in [48, 49]:
                localctx = AutomataLangParser.ComandoOperacionUnariaContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 270
                self.operacionUnaria()
                self.state = 271
                self.match(AutomataLangParser.ID)
                self.state = 272
                self.match(AutomataLangParser.T__35)
                self.state = 273
                self.match(AutomataLangParser.ID)
                pass
            elif token in [41]:
                localctx = AutomataLangParser.ComandoGenerarContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 275
                self.match(AutomataLangParser.T__40)
                self.state = 276
                self.match(AutomataLangParser.ID)
                self.state = 277
                self.match(AutomataLangParser.T__34)
                self.state = 278
                self.lenguajeDestino()
                self.state = 281
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==42:
                    self.state = 279
                    self.match(AutomataLangParser.T__41)
                    self.state = 280
                    self.match(AutomataLangParser.CADENA)


                pass
            elif token in [43]:
                localctx = AutomataLangParser.ComandoLL1Context(self, localctx)
                self.enterOuterAlt(localctx, 11)
                self.state = 283
                self.match(AutomataLangParser.T__42)
                self.state = 284
                self.match(AutomataLangParser.ID)
                pass
            elif token in [44]:
                localctx = AutomataLangParser.ComandoAnalizarContext(self, localctx)
                self.enterOuterAlt(localctx, 12)
                self.state = 285
                self.match(AutomataLangParser.T__43)
                self.state = 286
                self.match(AutomataLangParser.ID)
                self.state = 287
                self.match(AutomataLangParser.T__31)
                self.state = 288
                self.match(AutomataLangParser.CADENA)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TipoDestinoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return AutomataLangParser.RULE_tipoDestino

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTipoDestino" ):
                listener.enterTipoDestino(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTipoDestino" ):
                listener.exitTipoDestino(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipoDestino" ):
                return visitor.visitTipoDestino(self)
            else:
                return visitor.visitChildren(self)




    def tipoDestino(self):

        localctx = AutomataLangParser.TipoDestinoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_tipoDestino)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 291
            _la = self._input.LA(1)
            if not(_la==10 or _la==11):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OperacionBinariaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return AutomataLangParser.RULE_operacionBinaria

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOperacionBinaria" ):
                listener.enterOperacionBinaria(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOperacionBinaria" ):
                listener.exitOperacionBinaria(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperacionBinaria" ):
                return visitor.visitOperacionBinaria(self)
            else:
                return visitor.visitChildren(self)




    def operacionBinaria(self):

        localctx = AutomataLangParser.OperacionBinariaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_operacionBinaria)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 293
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 246290604621824) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OperacionUnariaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return AutomataLangParser.RULE_operacionUnaria

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOperacionUnaria" ):
                listener.enterOperacionUnaria(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOperacionUnaria" ):
                listener.exitOperacionUnaria(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperacionUnaria" ):
                return visitor.visitOperacionUnaria(self)
            else:
                return visitor.visitChildren(self)




    def operacionUnaria(self):

        localctx = AutomataLangParser.OperacionUnariaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_operacionUnaria)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 295
            _la = self._input.LA(1)
            if not(_la==48 or _la==49):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LenguajeDestinoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return AutomataLangParser.RULE_lenguajeDestino

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLenguajeDestino" ):
                listener.enterLenguajeDestino(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLenguajeDestino" ):
                listener.exitLenguajeDestino(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLenguajeDestino" ):
                return visitor.visitLenguajeDestino(self)
            else:
                return visitor.visitChildren(self)




    def lenguajeDestino(self):

        localctx = AutomataLangParser.LenguajeDestinoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_lenguajeDestino)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 297
            _la = self._input.LA(1)
            if not(_la==50 or _la==51):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





