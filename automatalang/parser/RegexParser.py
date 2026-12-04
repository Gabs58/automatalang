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
        4,1,9,47,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,1,0,1,0,
        1,0,1,1,1,1,1,1,5,1,19,8,1,10,1,12,1,22,9,1,1,2,5,2,25,8,2,10,2,
        12,2,28,9,2,1,3,1,3,5,3,32,8,3,10,3,12,3,35,9,3,1,4,1,4,1,5,1,5,
        1,5,1,5,1,5,1,5,3,5,45,8,5,1,5,0,0,6,0,2,4,6,8,10,0,1,1,0,2,4,45,
        0,12,1,0,0,0,2,15,1,0,0,0,4,26,1,0,0,0,6,29,1,0,0,0,8,36,1,0,0,0,
        10,44,1,0,0,0,12,13,3,2,1,0,13,14,5,0,0,1,14,1,1,0,0,0,15,20,3,4,
        2,0,16,17,5,1,0,0,17,19,3,4,2,0,18,16,1,0,0,0,19,22,1,0,0,0,20,18,
        1,0,0,0,20,21,1,0,0,0,21,3,1,0,0,0,22,20,1,0,0,0,23,25,3,6,3,0,24,
        23,1,0,0,0,25,28,1,0,0,0,26,24,1,0,0,0,26,27,1,0,0,0,27,5,1,0,0,
        0,28,26,1,0,0,0,29,33,3,10,5,0,30,32,3,8,4,0,31,30,1,0,0,0,32,35,
        1,0,0,0,33,31,1,0,0,0,33,34,1,0,0,0,34,7,1,0,0,0,35,33,1,0,0,0,36,
        37,7,0,0,0,37,9,1,0,0,0,38,39,5,5,0,0,39,40,3,2,1,0,40,41,5,6,0,
        0,41,45,1,0,0,0,42,45,5,7,0,0,43,45,5,8,0,0,44,38,1,0,0,0,44,42,
        1,0,0,0,44,43,1,0,0,0,45,11,1,0,0,0,4,20,26,33,44
    ]

class RegexParser ( Parser ):

    grammarFileName = "Regex.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'|'", "'*'", "'+'", "'?'", "'('", "')'", 
                     "'\\u03B5'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "EPSILON", 
                      "SIMBOLO", "ESPACIOS" ]

    RULE_expresion = 0
    RULE_union = 1
    RULE_concatenacion = 2
    RULE_repeticion = 3
    RULE_operador = 4
    RULE_atomo = 5

    ruleNames =  [ "expresion", "union", "concatenacion", "repeticion", 
                   "operador", "atomo" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    EPSILON=7
    SIMBOLO=8
    ESPACIOS=9

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ExpresionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def union(self):
            return self.getTypedRuleContext(RegexParser.UnionContext,0)


        def EOF(self):
            return self.getToken(RegexParser.EOF, 0)

        def getRuleIndex(self):
            return RegexParser.RULE_expresion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpresion" ):
                listener.enterExpresion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpresion" ):
                listener.exitExpresion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpresion" ):
                return visitor.visitExpresion(self)
            else:
                return visitor.visitChildren(self)




    def expresion(self):

        localctx = RegexParser.ExpresionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_expresion)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 12
            self.union()
            self.state = 13
            self.match(RegexParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UnionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def concatenacion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(RegexParser.ConcatenacionContext)
            else:
                return self.getTypedRuleContext(RegexParser.ConcatenacionContext,i)


        def getRuleIndex(self):
            return RegexParser.RULE_union

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUnion" ):
                listener.enterUnion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUnion" ):
                listener.exitUnion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnion" ):
                return visitor.visitUnion(self)
            else:
                return visitor.visitChildren(self)




    def union(self):

        localctx = RegexParser.UnionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_union)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 15
            self.concatenacion()
            self.state = 20
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==1:
                self.state = 16
                self.match(RegexParser.T__0)
                self.state = 17
                self.concatenacion()
                self.state = 22
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConcatenacionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def repeticion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(RegexParser.RepeticionContext)
            else:
                return self.getTypedRuleContext(RegexParser.RepeticionContext,i)


        def getRuleIndex(self):
            return RegexParser.RULE_concatenacion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConcatenacion" ):
                listener.enterConcatenacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConcatenacion" ):
                listener.exitConcatenacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConcatenacion" ):
                return visitor.visitConcatenacion(self)
            else:
                return visitor.visitChildren(self)




    def concatenacion(self):

        localctx = RegexParser.ConcatenacionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_concatenacion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 26
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 416) != 0):
                self.state = 23
                self.repeticion()
                self.state = 28
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RepeticionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atomo(self):
            return self.getTypedRuleContext(RegexParser.AtomoContext,0)


        def operador(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(RegexParser.OperadorContext)
            else:
                return self.getTypedRuleContext(RegexParser.OperadorContext,i)


        def getRuleIndex(self):
            return RegexParser.RULE_repeticion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRepeticion" ):
                listener.enterRepeticion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRepeticion" ):
                listener.exitRepeticion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRepeticion" ):
                return visitor.visitRepeticion(self)
            else:
                return visitor.visitChildren(self)




    def repeticion(self):

        localctx = RegexParser.RepeticionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_repeticion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 29
            self.atomo()
            self.state = 33
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 28) != 0):
                self.state = 30
                self.operador()
                self.state = 35
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OperadorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return RegexParser.RULE_operador

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOperador" ):
                listener.enterOperador(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOperador" ):
                listener.exitOperador(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperador" ):
                return visitor.visitOperador(self)
            else:
                return visitor.visitChildren(self)




    def operador(self):

        localctx = RegexParser.OperadorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_operador)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 36
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 28) != 0)):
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


    class AtomoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return RegexParser.RULE_atomo

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class AtomoAgrupadoContext(AtomoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a RegexParser.AtomoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def union(self):
            return self.getTypedRuleContext(RegexParser.UnionContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAtomoAgrupado" ):
                listener.enterAtomoAgrupado(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAtomoAgrupado" ):
                listener.exitAtomoAgrupado(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtomoAgrupado" ):
                return visitor.visitAtomoAgrupado(self)
            else:
                return visitor.visitChildren(self)


    class AtomoEpsilonContext(AtomoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a RegexParser.AtomoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def EPSILON(self):
            return self.getToken(RegexParser.EPSILON, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAtomoEpsilon" ):
                listener.enterAtomoEpsilon(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAtomoEpsilon" ):
                listener.exitAtomoEpsilon(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtomoEpsilon" ):
                return visitor.visitAtomoEpsilon(self)
            else:
                return visitor.visitChildren(self)


    class AtomoSimboloContext(AtomoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a RegexParser.AtomoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SIMBOLO(self):
            return self.getToken(RegexParser.SIMBOLO, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAtomoSimbolo" ):
                listener.enterAtomoSimbolo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAtomoSimbolo" ):
                listener.exitAtomoSimbolo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtomoSimbolo" ):
                return visitor.visitAtomoSimbolo(self)
            else:
                return visitor.visitChildren(self)



    def atomo(self):

        localctx = RegexParser.AtomoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_atomo)
        try:
            self.state = 44
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [5]:
                localctx = RegexParser.AtomoAgrupadoContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 38
                self.match(RegexParser.T__4)
                self.state = 39
                self.union()
                self.state = 40
                self.match(RegexParser.T__5)
                pass
            elif token in [7]:
                localctx = RegexParser.AtomoEpsilonContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 42
                self.match(RegexParser.EPSILON)
                pass
            elif token in [8]:
                localctx = RegexParser.AtomoSimboloContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 43
                self.match(RegexParser.SIMBOLO)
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





