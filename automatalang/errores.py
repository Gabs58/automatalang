import re
from dataclasses import dataclass

from antlr4.error.ErrorListener import ErrorListener

TRADUCCIONES = [
    (re.compile(r"mismatched input (.+) expecting (.+)"), "se encontro {0} pero se esperaba {1}"),
    (re.compile(r"extraneous input (.+) expecting (.+)"), "sobra {0}; se esperaba {1}"),
    (re.compile(r"missing (.+) at (.+)"), "falta {0} antes de {1}"),
    (re.compile(r"no viable alternative at input (.+)"), "no se reconoce la construccion {0}"),
    (re.compile(r"token recognition error at: (.+)"), "caracter no valido {0}"),
]


NOMBRES_DE_TOKENS = {
    "ID": "un nombre",
    "CADENA": "una cadena",
    "NUMERO": "un numero",
    "CARACTER": "un caracter entre comillas",
    "EPSILON": "ε",
    "SIMBOLO": "un simbolo",
}


def traducir(mensaje):
    for patron, plantilla in TRADUCCIONES:
        coincidencia = patron.fullmatch(mensaje)
        if coincidencia:
            traducido = plantilla.format(*coincidencia.groups()).replace("<EOF>", "fin de archivo")
            for token, nombre in NOMBRES_DE_TOKENS.items():
                traducido = re.sub(rf"\b{token}\b", nombre, traducido)
            return traducido
    return mensaje


class RecolectorDeErrores(ErrorListener):
    def __init__(self):
        self.mensajes = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.mensajes.append(Diagnostico("error", line, column, f"sintactico: {traducir(msg)}"))


@dataclass
class Diagnostico:
    gravedad: str
    linea: int
    columna: int
    mensaje: str

    def __str__(self):
        return f"{self.gravedad} [linea {self.linea}:{self.columna}] {self.mensaje}"
