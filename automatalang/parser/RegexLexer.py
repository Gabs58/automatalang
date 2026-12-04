from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO


def serializedATN():
    return [
        4,0,9,45,6,-1,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,
        6,7,6,2,7,7,7,2,8,7,8,1,0,1,0,1,1,1,1,1,2,1,2,1,3,1,3,1,4,1,4,1,
        5,1,5,1,6,1,6,1,7,1,7,1,7,3,7,37,8,7,1,8,4,8,40,8,8,11,8,12,8,41,
        1,8,1,8,0,0,9,1,1,3,2,5,3,7,4,9,5,11,6,13,7,15,8,17,9,1,0,2,7,0,
        9,9,32,32,40,43,63,63,92,92,124,124,949,949,2,0,9,9,32,32,46,0,1,
        1,0,0,0,0,3,1,0,0,0,0,5,1,0,0,0,0,7,1,0,0,0,0,9,1,0,0,0,0,11,1,0,
        0,0,0,13,1,0,0,0,0,15,1,0,0,0,0,17,1,0,0,0,1,19,1,0,0,0,3,21,1,0,
        0,0,5,23,1,0,0,0,7,25,1,0,0,0,9,27,1,0,0,0,11,29,1,0,0,0,13,31,1,
        0,0,0,15,36,1,0,0,0,17,39,1,0,0,0,19,20,5,124,0,0,20,2,1,0,0,0,21,
        22,5,42,0,0,22,4,1,0,0,0,23,24,5,43,0,0,24,6,1,0,0,0,25,26,5,63,
        0,0,26,8,1,0,0,0,27,28,5,40,0,0,28,10,1,0,0,0,29,30,5,41,0,0,30,
        12,1,0,0,0,31,32,5,949,0,0,32,14,1,0,0,0,33,34,5,92,0,0,34,37,9,
        0,0,0,35,37,8,0,0,0,36,33,1,0,0,0,36,35,1,0,0,0,37,16,1,0,0,0,38,
        40,7,1,0,0,39,38,1,0,0,0,40,41,1,0,0,0,41,39,1,0,0,0,41,42,1,0,0,
        0,42,43,1,0,0,0,43,44,6,8,0,0,44,18,1,0,0,0,3,0,36,41,1,6,0,0
    ]

class RegexLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    T__0 = 1
    T__1 = 2
    T__2 = 3
    T__3 = 4
    T__4 = 5
    T__5 = 6
    EPSILON = 7
    SIMBOLO = 8
    ESPACIOS = 9

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'|'", "'*'", "'+'", "'?'", "'('", "')'", "'\\u03B5'" ]

    symbolicNames = [ "<INVALID>",
            "EPSILON", "SIMBOLO", "ESPACIOS" ]

    ruleNames = [ "T__0", "T__1", "T__2", "T__3", "T__4", "T__5", "EPSILON", 
                  "SIMBOLO", "ESPACIOS" ]

    grammarFileName = "Regex.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


