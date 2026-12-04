grammar Regex;

expresion
    : union EOF
    ;

union
    : concatenacion ('|' concatenacion)*
    ;

concatenacion
    : repeticion*
    ;

repeticion
    : atomo operador*
    ;

operador
    : '*'
    | '+'
    | '?'
    ;

atomo
    : '(' union ')'                 # atomoAgrupado
    | EPSILON                       # atomoEpsilon
    | SIMBOLO                       # atomoSimbolo
    ;

EPSILON
    : 'ε'
    ;

SIMBOLO
    : '\\' .
    | ~[|*+?()ε\\ \t]
    ;

ESPACIOS
    : [ \t]+ -> skip
    ;
