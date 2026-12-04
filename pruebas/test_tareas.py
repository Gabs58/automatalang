import shutil
import subprocess
import unittest

from automatalang.algoritmos import diferencia_minima
from automatalang.chequeos import ap_es_determinista, cadenas_repetidas, estados_que_nunca_se_detienen, pares_de_estados_equivalentes
from automatalang.compilador import analizar
from automatalang.generador import generar_javascript, generar_python
from automatalang.operaciones import complemento, concatenar, estrella, interseccion, union

EMPIEZA_A = """
afd EmpiezaA {
    alfabeto: {a, b} estados: {i, s, x} inicial: i finales: {s}
    transiciones { (i, a) -> s (i, b) -> x (s, {a, b}) -> s (x, {a, b}) -> x }
}
"""
TERMINA_B = """
afd TerminaB {
    alfabeto: {a, b} estados: {p, q} inicial: p finales: {q}
    transiciones { (p, a) -> p (p, b) -> q (q, a) -> p (q, b) -> q }
}
"""
SOLO_A = 'afnd SoloA = regex "a*" sobre {a, b}\n'


def automatas():
    resultado, instrucciones = analizar(EMPIEZA_A + TERMINA_B + SOLO_A)
    assert not resultado.tiene_errores, resultado.diagnosticos
    return {i.argumentos["automata"].nombre: i.argumentos["automata"] for i in instrucciones if i.operacion == "definir"}


def acepta(automata, cadena):
    return automata.ejecutar(cadena).acepta


def advertencias(fuente):
    resultado, _ = analizar(fuente)
    return [d.mensaje for d in resultado.diagnosticos if d.gravedad in ("advertencia", "nota")]


CADENAS = ["", "a", "b", "ab", "ba", "aab", "abb", "bab", "abab"]


class PruebasTarea1Operaciones(unittest.TestCase):
    def setUp(self):
        self.automatas = automatas()
        self.a = self.automatas["EmpiezaA"]
        self.b = self.automatas["TerminaB"]

    def test_union(self):
        resultado = union(self.a, self.b, "U")
        self.assertEqual(resultado.nombre, "U")
        for cadena in CADENAS:
            self.assertEqual(acepta(resultado, cadena), acepta(self.a, cadena) or acepta(self.b, cadena), cadena)

    def test_interseccion(self):
        resultado = interseccion(self.a, self.b, "I")
        for cadena in CADENAS:
            self.assertEqual(acepta(resultado, cadena), acepta(self.a, cadena) and acepta(self.b, cadena), cadena)

    def test_complemento(self):
        resultado = complemento(self.a, "C")
        for cadena in CADENAS:
            self.assertEqual(acepta(resultado, cadena), not acepta(self.a, cadena), cadena)

    def test_complemento_de_un_afnd(self):
        solo_a = self.automatas["SoloA"]
        resultado = complemento(solo_a, "C")
        for cadena in CADENAS:
            self.assertEqual(acepta(resultado, cadena), not acepta(solo_a, cadena), cadena)

    def test_doble_complemento_es_equivalente(self):
        self.assertIsNone(diferencia_minima(self.a, complemento(complemento(self.a, "C1"), "C2")))

    def test_concatenar(self):
        resultado = concatenar(self.a, self.b, "K")
        self.assertTrue(acepta(resultado, "ab"))
        self.assertTrue(acepta(resultado, "aabab"))
        self.assertFalse(acepta(resultado, "b"))
        self.assertFalse(acepta(resultado, "a"))

    def test_estrella(self):
        resultado = estrella(self.b, "E")
        self.assertTrue(acepta(resultado, ""))
        self.assertTrue(acepta(resultado, "abb"))
        self.assertFalse(acepta(resultado, "ba"))

    def test_programa_completo_sin_pendientes(self):
        from automatalang.compilador import compilar_y_ejecutar
        resultado = compilar_y_ejecutar(EMPIEZA_A + TERMINA_B + "union EmpiezaA, TerminaB como U\nprobar U con \"b\"")
        self.assertFalse(any("pendiente" in bloque.titulo for bloque in resultado.bloques))


@unittest.skip("tarea 2 pendiente: quita esta linea cuando la implementes")
class PruebasTarea2Chequeos(unittest.TestCase):
    def test_estados_equivalentes(self):
        resultado, instrucciones = analizar("""
        afd R { alfabeto: {a} estados: {x, y, z} inicial: x finales: {y, z}
                transiciones { (x, a) -> y (y, a) -> z (z, a) -> y } }
        """)
        afd = instrucciones[0].argumentos["automata"]
        self.assertEqual(pares_de_estados_equivalentes(afd), [("y", "z")])

    def test_advertencia_de_estados_equivalentes_en_el_programa(self):
        mensajes = advertencias("""
        afd R { alfabeto: {a} estados: {x, y, z} inicial: x finales: {y, z}
                transiciones { (x, a) -> y (y, a) -> z (z, a) -> y } }
        """)
        self.assertTrue(any("y y z" in m and "equivalentes" in m for m in mensajes))

    def test_ap_determinista_y_no_determinista(self):
        _, instrucciones = analizar("""
        ap D { alfabeto: {a, b} estados: {q} inicial: q finales: {q} pila: {Z, A} fondo: Z
               transiciones { (q, a, Z) -> (q, AZ) (q, b, A) -> (q, ε) } }
        ap N { alfabeto: {a} estados: {q, r} inicial: q finales: {r} pila: {Z} fondo: Z
               transiciones { (q, a, Z) -> (q, Z) (q, a, Z) -> (r, Z) } }
        ap E { alfabeto: {a} estados: {q, r} inicial: q finales: {r} pila: {Z} fondo: Z
               transiciones { (q, a, Z) -> (q, Z) (q, ε, Z) -> (r, Z) } }
        """)
        ap_d, ap_n, ap_e = (i.argumentos["automata"] for i in instrucciones)
        self.assertTrue(ap_es_determinista(ap_d))
        self.assertFalse(ap_es_determinista(ap_n))
        self.assertFalse(ap_es_determinista(ap_e))

    def test_maquina_que_nunca_se_detiene(self):
        _, instrucciones = analizar("""
        mt M { alfabeto: {0} cinta: {0, _} blanco: _ estados: {s, h} inicial: s finales: {h}
               transiciones { (s, 0) -> (s, 0, D) (s, _) -> (s, _, D) } }
        """)
        self.assertEqual(estados_que_nunca_se_detienen(instrucciones[0].argumentos["automata"]), ["s"])

    def test_cadenas_repetidas(self):
        self.assertEqual(cadenas_repetidas(["ab", "b", "ab", "", ""]), ["ab", ""])


@unittest.skip("tarea 3 pendiente: quita esta linea cuando la implementes")
class PruebasTarea3Generador(unittest.TestCase):
    def setUp(self):
        self.afd = automatas()["TerminaB"]

    def test_python_generado_se_comporta_igual(self):
        espacio = {}
        exec(generar_python(self.afd), espacio)
        for cadena in CADENAS:
            self.assertEqual(espacio["acepta"](cadena), acepta(self.afd, cadena), cadena)

    def test_python_rechaza_simbolos_fuera_del_alfabeto(self):
        espacio = {}
        exec(generar_python(self.afd), espacio)
        self.assertFalse(espacio["acepta"]("abc"))

    @unittest.skipUnless(shutil.which("node"), "requiere Node.js")
    def test_javascript_generado_se_comporta_igual(self):
        codigo = generar_javascript(self.afd)
        for cadena in CADENAS:
            programa = codigo + f"\nconsole.log(acepta({cadena!r}));"
            salida = subprocess.run(["node", "-e", programa], capture_output=True, text=True, check=True).stdout.strip()
            self.assertEqual(salida, "true" if acepta(self.afd, cadena) else "false", cadena)


if __name__ == "__main__":
    unittest.main()
