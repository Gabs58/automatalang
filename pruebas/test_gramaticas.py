import unittest

from automatalang.compilador import analizar, compilar_y_ejecutar
from automatalang.gramaticas import EPSILON, FIN_DE_CADENA, a_automata_de_pila, analizar_ll1, analizar_predictivo, pertenece

EXPRESIONES_LL1 = """
gramatica ExprLL {
    E  -> T E2
    E2 -> '+' T E2 | ε
    T  -> F T2
    T2 -> '*' F T2 | ε
    F  -> '(' E ')' | i
}
"""
EXPRESIONES_RECURSIVAS = """
gramatica Expr {
    E -> E '+' T | T
    T -> T '*' F | F
    F -> '(' E ')' | i
}
"""
PALINDROMOS = "gramatica Pal { S -> a S a | b S b | ε }\n"


def gramaticas_de(fuente):
    resultado, instrucciones = analizar(fuente)
    assert not resultado.tiene_errores, resultado.diagnosticos
    gramaticas = {}
    for instruccion in instrucciones:
        if instruccion.operacion == "definir":
            gramatica = instruccion.argumentos["automata"]
            gramaticas[gramatica.nombre] = gramatica
    return gramaticas


def mensajes(fuente, gravedad):
    resultado, _ = analizar(fuente)
    lista = []
    for diagnostico in resultado.diagnosticos:
        if diagnostico.gravedad == gravedad:
            lista.append(diagnostico.mensaje)
    return lista


class PruebasPrimerosYSiguientes(unittest.TestCase):
    def setUp(self):
        self.gramatica = gramaticas_de(EXPRESIONES_LL1)["ExprLL"]
        self.analisis = analizar_ll1(self.gramatica)

    def test_anulables(self):
        self.assertEqual(self.analisis.anulables, {"E2", "T2"})

    def test_primeros(self):
        self.assertEqual(self.analisis.primeros["E"], {"(", "i"})
        self.assertEqual(self.analisis.primeros["E2"], {"+", EPSILON})
        self.assertEqual(self.analisis.primeros["T2"], {"*", EPSILON})

    def test_siguientes(self):
        self.assertEqual(self.analisis.siguientes["E"], {FIN_DE_CADENA, ")"})
        self.assertEqual(self.analisis.siguientes["T"], {FIN_DE_CADENA, ")", "+"})
        self.assertEqual(self.analisis.siguientes["F"], {FIN_DE_CADENA, ")", "+", "*"})

    def test_tabla_sin_conflictos(self):
        self.assertTrue(self.analisis.es_ll1)
        self.assertEqual(self.analisis.tabla[("E2", ")")], [()])
        self.assertEqual(self.analisis.tabla[("F", "i")], [("i",)])

    def test_recursion_izquierda_produce_conflictos(self):
        gramatica = gramaticas_de(EXPRESIONES_RECURSIVAS)["Expr"]
        analisis = analizar_ll1(gramatica)
        self.assertFalse(analisis.es_ll1)
        celdas = []
        for cabeza, terminal, _ in analisis.conflictos:
            celdas.append((cabeza, terminal))
        self.assertIn(("E", "i"), celdas)


class PruebasAnalisisPredictivo(unittest.TestCase):
    def setUp(self):
        self.gramatica = gramaticas_de(EXPRESIONES_LL1)["ExprLL"]
        self.tabla = analizar_ll1(self.gramatica).tabla

    def test_acepta_expresiones_validas(self):
        for cadena in ["i", "i+i*i", "(i+i)*i", "((i))"]:
            self.assertTrue(analizar_predictivo(self.gramatica, self.tabla, cadena).acepta, cadena)

    def test_rechaza_y_explica(self):
        ejecucion = analizar_predictivo(self.gramatica, self.tabla, "i+*i")
        self.assertFalse(ejecucion.acepta)
        self.assertIn("'*'", ejecucion.detalle)
        self.assertIn("M[T, *]", ejecucion.pasos[-1])


class PruebasPertenenciaEarley(unittest.TestCase):
    def test_gramatica_con_recursion_izquierda(self):
        gramatica = gramaticas_de(EXPRESIONES_RECURSIVAS)["Expr"]
        resultados = []
        for cadena in ["i", "i+i*i", "(i+i)*i", "i+", "()", ""]:
            resultados.append(pertenece(gramatica, cadena))
        self.assertEqual(resultados, [True, True, True, False, False, False])

    def test_producciones_vacias(self):
        gramatica = gramaticas_de(PALINDROMOS)["Pal"]
        resultados = []
        for cadena in ["", "aa", "abba", "abab", "a"]:
            resultados.append(pertenece(gramatica, cadena))
        self.assertEqual(resultados, [True, True, True, False, False])

    def test_ambigua(self):
        gramatica = gramaticas_de("gramatica A { S -> S S | '(' S ')' | ε }")["A"]
        self.assertTrue(pertenece(gramatica, "(()())()"))
        self.assertFalse(pertenece(gramatica, "(()"))


class PruebasConversionAAutomataDePila(unittest.TestCase):
    def test_el_ap_acepta_el_mismo_lenguaje(self):
        gramatica = gramaticas_de(PALINDROMOS)["Pal"]
        ap = a_automata_de_pila(gramatica, "P")
        for cadena in ["", "aa", "abba", "baab", "abab", "ab", "aba"]:
            self.assertEqual(ap.ejecutar(cadena).acepta, pertenece(gramatica, cadena), cadena)

    def test_comando_convertir(self):
        resultado = compilar_y_ejecutar(PALINDROMOS + 'convertir Pal en ap como P\nprobar P con "abba", "ab"')
        self.assertFalse(resultado.tiene_errores)
        self.assertIn("ACEPTA", resultado.bloques[1].lineas[0])
        self.assertIn("RECHAZA", resultado.bloques[1].lineas[1])


class PruebasSemanticasDeGramaticas(unittest.TestCase):
    def test_no_terminal_mal_escrito(self):
        errores = mensajes("gramatica G { Expr -> Term '+' Expr | Term  Term -> i | Exp }", "error")
        self.assertTrue(any("'Exp' no es un no terminal definido" in e and "¿quisiste decir 'Expr'?" in e for e in errores))

    def test_inutiles_inalcanzables_y_lenguaje_vacio(self):
        advertencias = mensajes("gramatica G { S -> a S  A -> b  B -> B c }", "advertencia")
        self.assertTrue(any("S no genera ninguna cadena" in a for a in advertencias))
        self.assertTrue(any("A de 'G' es inalcanzable" in a for a in advertencias))
        self.assertTrue(any("B de 'G' nunca termina de derivar" in a for a in advertencias))

    def test_recursion_izquierda_indirecta(self):
        notas = mensajes("gramatica G { S -> A a | b  A -> S c | d }", "nota")
        self.assertTrue(any("recursion izquierda en S, A" in n for n in notas))

    def test_analizar_requiere_ll1(self):
        errores = mensajes(EXPRESIONES_RECURSIVAS + 'analizar Expr con "i"', "error")
        self.assertTrue(any("no es LL(1)" in e and "M[E," in e for e in errores))

    def test_equivalencia_de_gramaticas_es_indecidible(self):
        errores = mensajes(PALINDROMOS + "equivalentes Pal, Pal", "error")
        self.assertTrue(any("indecidible" in e for e in errores))

    def test_traza_y_graficar_no_aplican(self):
        errores = mensajes(PALINDROMOS + 'traza Pal con "aa"\ngraficar Pal', "error")
        self.assertTrue(any("usa: analizar Pal" in e for e in errores))
        self.assertTrue(any("convertir Pal en ap" in e for e in errores))

    def test_cadena_con_simbolos_que_no_son_terminales(self):
        errores = mensajes(PALINDROMOS + 'probar Pal con "abc"', "error")
        self.assertTrue(any("'c'" in e for e in errores))

    def test_solo_las_gramaticas_se_convierten_en_ap(self):
        errores = mensajes('afnd R = regex "a" sobre {a}\nconvertir R en ap como P', "error")
        self.assertTrue(any("solo las gramaticas se convierten en ap" in e for e in errores))


if __name__ == "__main__":
    unittest.main()
