import unittest

from automatalang.algoritmos import determinizar, diferencia_minima, minimizar
from automatalang.compilador import analizar, compilar_y_ejecutar
from automatalang.regex import construir_desde_regex

PAR_DE_UNOS = """
afd ParUnos {
    alfabeto: {0, 1}
    estados: {par, impar}
    inicial: par
    finales: {par}
    transiciones {
        (par, 0) -> par   (par, 1) -> impar
        (impar, 0) -> impar   (impar, 1) -> par
    }
}
"""

TERMINA_AB = """
afnd TerminaAB {
    alfabeto: {a, b}
    estados: {q0, q1, q2}
    inicial: q0
    finales: {q2}
    transiciones { (q0, {a, b}) -> q0  (q0, a) -> q1  (q1, b) -> q2 }
}
"""


def automatas_de(fuente):
    resultado, instrucciones = analizar(fuente)
    assert not resultado.tiene_errores, resultado.diagnosticos
    return {i.argumentos["automata"].nombre: i.argumentos["automata"] for i in instrucciones if i.operacion == "definir"}


def mensajes_de_error(fuente):
    resultado, _ = analizar(fuente)
    return [d.mensaje for d in resultado.diagnosticos if d.gravedad == "error"]


def acepta(automata, cadena):
    return automata.ejecutar(cadena).acepta


class PruebasDeSimulacion(unittest.TestCase):
    def test_afd(self):
        afd = automatas_de(PAR_DE_UNOS)["ParUnos"]
        self.assertEqual([acepta(afd, c) for c in ["", "1", "11", "101", "1110"]], [True, False, True, True, False])

    def test_afnd(self):
        afnd = automatas_de(TERMINA_AB)["TerminaAB"]
        self.assertEqual([acepta(afnd, c) for c in ["ab", "aab", "abb", "babab", ""]], [True, True, False, True, False])

    def test_automata_de_pila_por_estado_final_y_por_pila_vacia(self):
        automatas = automatas_de("""
        ap AnBn {
            alfabeto: {a, b} estados: {q0, q1, q2} inicial: q0 finales: {q2}
            pila: {Z, A} fondo: Z
            transiciones {
                (q0, a, Z) -> (q0, AZ)  (q0, a, A) -> (q0, AA)
                (q0, b, A) -> (q1, ε)   (q1, b, A) -> (q1, ε)
                (q1, ε, Z) -> (q2, Z)
            }
        }
        ap Parentesis {
            alfabeto: {'(', ')'} estados: {q} inicial: q pila: {Z, P} fondo: Z
            acepta por pila vacia
            transiciones { (q, '(', Z) -> (q, PZ) (q, '(', P) -> (q, PP) (q, ')', P) -> (q, ε) (q, ε, Z) -> (q, ε) }
        }
        """)
        self.assertEqual([acepta(automatas["AnBn"], c) for c in ["ab", "aaabbb", "aabbb", "abab"]], [True, True, False, False])
        self.assertEqual([acepta(automatas["Parentesis"], c) for c in ["()", "(()())", "(()", ")("]], [True, True, False, False])

    def test_maquina_de_turing(self):
        mt = automatas_de("""
        mt Incrementar {
            alfabeto: {0, 1} cinta: {0, 1, _} blanco: _
            estados: {derecha, acarreo, fin} inicial: derecha finales: {fin}
            transiciones {
                (derecha, 0) -> (derecha, 0, D) (derecha, 1) -> (derecha, 1, D) (derecha, _) -> (acarreo, _, I)
                (acarreo, 1) -> (acarreo, 0, I) (acarreo, 0) -> (fin, 1, N) (acarreo, _) -> (fin, 1, N)
            }
        }
        """)["Incrementar"]
        self.assertTrue(mt.ejecutar("1011").detalle.endswith("cinta: 1100"))
        self.assertTrue(mt.ejecutar("111").detalle.endswith("cinta: 1000"))

    def test_maquina_que_no_se_detiene(self):
        mt = automatas_de("""
        mt Infinita {
            alfabeto: {0} cinta: {0, _} blanco: _ estados: {s, h} inicial: s finales: {h}
            transiciones { (s, _) -> (s, _, D) (s, 0) -> (s, 0, D) }
        }
        """)["Infinita"]
        self.assertIn("no se detuvo", mt.ejecutar("0").detalle)


class PruebasDeAlgoritmos(unittest.TestCase):
    def test_subconjuntos_conserva_el_lenguaje(self):
        afnd = automatas_de(TERMINA_AB)["TerminaAB"]
        afd, _ = determinizar(afnd, "D")
        self.assertEqual(len(afd.estados), 3)
        self.assertIsNone(diferencia_minima(afnd, afd))

    def test_minimizacion_fusiona_estados_equivalentes(self):
        afd = automatas_de("""
        afd Redundante {
            alfabeto: {a} estados: {x, y, z} inicial: x finales: {y, z}
            transiciones { (x, a) -> y (y, a) -> z (z, a) -> y }
        }
        """)["Redundante"]
        minimo, clases = minimizar(afd, "M")
        self.assertEqual(len(minimo.estados), 2)
        self.assertIn(["y", "z"], clases.values())

    def test_equivalencia_devuelve_la_cadena_mas_corta_que_distingue(self):
        automatas = automatas_de(PAR_DE_UNOS + TERMINA_AB.replace("{a, b}", "{0, 1}").replace("a)", "0)").replace("b)", "1)").replace("a,", "0,").replace("b}", "1}"))
        self.assertEqual(diferencia_minima(automatas["ParUnos"], automatas["TerminaAB"]), "")

    def test_thompson(self):
        afnd, usados, errores = construir_desde_regex("R", "(0|1)*01", ["0", "1"])
        self.assertEqual(errores, [])
        self.assertEqual(sorted(usados), ["0", "1"])
        self.assertEqual([acepta(afnd, c) for c in ["01", "1101", "10", ""]], [True, True, False, False])

    def test_regex_con_mas_y_opcional(self):
        afnd, _, _ = construir_desde_regex("R", "a+b?", ["a", "b"])
        self.assertEqual([acepta(afnd, c) for c in ["a", "aab", "b", "abb"]], [True, True, False, False])


class PruebasSemanticas(unittest.TestCase):
    def test_estado_no_declarado_con_sugerencia(self):
        errores = mensajes_de_error(PAR_DE_UNOS.replace("finales: {par}", "finales: {parr}"))
        self.assertTrue(any("'parr' no esta declarado" in e and "¿quisiste decir 'par'?" in e for e in errores))

    def test_no_determinismo_en_afd(self):
        errores = mensajes_de_error(PAR_DE_UNOS.replace("(par, 0) -> par", "(par, 0) -> par (par, 0) -> impar"))
        self.assertTrue(any("no determinismo" in e for e in errores))

    def test_epsilon_y_simbolos_fuera_del_alfabeto_en_afd(self):
        errores = mensajes_de_error(PAR_DE_UNOS.replace("(par, 0) -> par", "(par, ε) -> par (par, 2) -> par"))
        self.assertTrue(any("no admite transiciones ε" in e for e in errores))
        self.assertTrue(any("'2' no pertenece al alfabeto" in e for e in errores))

    def test_comando_con_tipo_incorrecto(self):
        errores = mensajes_de_error(TERMINA_AB + "minimizar TerminaAB como M")
        self.assertTrue(any("requiere un afd" in e and "convertir TerminaAB en afd" in e for e in errores))

    def test_cadena_fuera_del_alfabeto_se_detecta_antes_de_ejecutar(self):
        errores = mensajes_de_error(PAR_DE_UNOS + 'probar ParUnos con "102"')
        self.assertTrue(any("'2'" in e and "fuera del alfabeto" in e for e in errores))

    def test_uso_antes_de_declarar_y_redeclaracion(self):
        errores = mensajes_de_error("graficar ParUnos\n" + PAR_DE_UNOS + PAR_DE_UNOS)
        self.assertTrue(any("'ParUnos' no ha sido declarado" in e for e in errores))
        self.assertTrue(any("ya fue declarado" in e for e in errores))

    def test_maquina_de_turing_invalida(self):
        errores = mensajes_de_error("""
        mt M { alfabeto: {0, 1} cinta: {0, _} blanco: 1 estados: {s} inicial: s finales: {s}
               transiciones { (s, 0) -> (s, 0, R) } }
        """)
        self.assertTrue(any("movimiento 'R' invalido" in e for e in errores))
        self.assertTrue(any("debe pertenecer tambien al alfabeto de cinta" in e for e in errores))
        self.assertTrue(any("no puede pertenecer al alfabeto de entrada" in e for e in errores))

    def test_propiedad_faltante_y_propiedad_de_otro_tipo(self):
        errores = mensajes_de_error("afd X { alfabeto: {a} estados: {p} inicial: p blanco: _ transiciones { } }")
        self.assertTrue(any("le falta la propiedad 'finales'" in e for e in errores))
        self.assertTrue(any("'blanco' solo aplica a un mt" in e for e in errores))

    def test_regex_con_simbolo_fuera_del_alfabeto(self):
        errores = mensajes_de_error('afnd R = regex "(a|c)*" sobre {a, b}')
        self.assertTrue(any("usa 'c'" in e for e in errores))

    def test_error_sintactico_en_espanol(self):
        errores = mensajes_de_error("afd X { alfabeto {a} }")
        self.assertEqual(errores, ["sintactico: falta ':' antes de '{'"])
        self.assertEqual(mensajes_de_error("probar"), ["sintactico: se encontro 'fin de archivo' pero se esperaba un nombre"])

    def test_con_errores_no_se_ejecuta(self):
        resultado = compilar_y_ejecutar(PAR_DE_UNOS + 'probar ParUnos con "2"')
        self.assertTrue(resultado.tiene_errores)
        self.assertEqual(resultado.bloques, [])


if __name__ == "__main__":
    unittest.main()
