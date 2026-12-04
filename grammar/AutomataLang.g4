grammar AutomataLang;

programa
    : sentencia* EOF
    ;

sentencia
    : definicion
    | comando
    ;

definicion
    : tipoAutomata ID '{' propiedad* '}'                            # definicionExplicita
    | 'afnd' ID '=' 'regex' CADENA 'sobre' conjuntoSimbolos         # definicionRegex
    | 'gramatica' ID '{' produccion+ '}'                            # definicionGramatica
    ;

produccion
    : ID '->' alternativa ('|' alternativa)*
    ;

alternativa
    : EPSILON
    | simbolo+
    ;

tipoAutomata
    : 'afd'
    | 'afnd'
    | 'ap'
    | 'mt'
    ;

propiedad
    : 'alfabeto' ':' conjuntoSimbolos                               # propiedadAlfabeto
    | 'estados' ':' conjuntoEstados                                 # propiedadEstados
    | 'inicial' ':' ID                                              # propiedadInicial
    | 'finales' ':' conjuntoEstados                                 # propiedadFinales
    | 'pila' ':' conjuntoSimbolos                                   # propiedadPila
    | 'fondo' ':' simbolo                                           # propiedadFondo
    | 'cinta' ':' conjuntoSimbolos                                  # propiedadCinta
    | 'blanco' ':' simbolo                                          # propiedadBlanco
    | 'acepta' 'por' criterioAceptacion                             # propiedadAceptacion
    | 'transiciones' '{' transicion* '}'                            # propiedadTransiciones
    ;

criterioAceptacion
    : 'estado' 'final'
    | 'pila' 'vacia'
    ;

transicion
    : '(' ID ',' entrada ')' '->' destino                                       # transicionFinita
    | '(' ID ',' entrada ',' simbolo ')' '->' '(' ID ',' secuenciaPila ')'      # transicionPila
    | '(' ID ',' simbolo ')' '->' '(' ID ',' simbolo ',' ID ')'                 # transicionTuring
    ;

entrada
    : simbolo
    | conjuntoSimbolos
    | EPSILON
    ;

destino
    : ID
    | conjuntoEstados
    ;

secuenciaPila
    : EPSILON
    | simbolo+
    ;

conjuntoEstados
    : '{' (ID (',' ID)*)? '}'
    ;

conjuntoSimbolos
    : '{' (simbolo (',' simbolo)*)? '}'
    ;

simbolo
    : ID
    | NUMERO
    | CARACTER
    ;

comando
    : 'probar' ID 'con' CADENA (',' CADENA)*                        # comandoProbar
    | 'traza' ID 'con' CADENA                                       # comandoTraza
    | 'convertir' ID 'en' tipoDestino 'como' ID                     # comandoConvertir
    | 'minimizar' ID 'como' ID                                      # comandoMinimizar
    | 'equivalentes' ID ',' ID                                      # comandoEquivalentes
    | 'graficar' ID                                                 # comandoGraficar
    | 'describir' ID                                                # comandoDescribir
    | operacionBinaria ID ',' ID 'como' ID                          # comandoOperacionBinaria
    | operacionUnaria ID 'como' ID                                  # comandoOperacionUnaria
    | 'generar' ID 'en' lenguajeDestino ('archivo' CADENA)?         # comandoGenerar
    | 'll1' ID                                                      # comandoLL1
    | 'analizar' ID 'con' CADENA                                    # comandoAnalizar
    ;

tipoDestino
    : 'afd'
    | 'ap'
    ;

operacionBinaria
    : 'union'
    | 'interseccion'
    | 'concatenar'
    ;

operacionUnaria
    : 'complemento'
    | 'estrella'
    ;

lenguajeDestino
    : 'python'
    | 'javascript'
    ;

EPSILON
    : 'ε'
    | 'eps'
    ;

ID
    : [a-zA-Z_] [a-zA-Z0-9_]*
    ;

NUMERO
    : [0-9]+
    ;

CADENA
    : '"' ~["\r\n]* '"'
    ;

CARACTER
    : '\'' ~['\r\n] '\''
    ;

COMENTARIO
    : '#' ~[\r\n]* -> skip
    ;

ESPACIOS
    : [ \t\r\n]+ -> skip
    ;
