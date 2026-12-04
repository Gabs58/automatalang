import json
import threading
import unittest
import urllib.error
import urllib.request

from automatalang.servidor import crear_servidor


class PruebasDelServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = crear_servidor(0)
        cls.direccion = f"http://127.0.0.1:{cls.servidor.server_address[1]}"
        cls.hilo = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.hilo.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()
        cls.servidor.server_close()

    def ejecutar(self, codigo):
        datos = json.dumps({"codigo": codigo}).encode("utf-8")
        peticion = urllib.request.Request(self.direccion + "/api/ejecutar", data=datos, method="POST")
        with urllib.request.urlopen(peticion) as respuesta:
            return json.loads(respuesta.read().decode("utf-8"))

    def test_pagina_principal(self):
        with urllib.request.urlopen(self.direccion + "/") as respuesta:
            self.assertIn("AutómataLang", respuesta.read().decode("utf-8"))

    def test_lista_de_ejemplos(self):
        with urllib.request.urlopen(self.direccion + "/api/ejemplos") as respuesta:
            ejemplos = json.loads(respuesta.read().decode("utf-8"))
        nombres = []
        for ejemplo in ejemplos:
            nombres.append(ejemplo["nombre"])
        self.assertIn("01_afd_basico", nombres)

    def test_ejecutar_programa_valido(self):
        resultado = self.ejecutar('afnd R = regex "ab*" sobre {a, b}\nprobar R con "abb", "ba"\ngraficar R')
        self.assertFalse(resultado["tiene_errores"])
        self.assertEqual(len(resultado["bloques"]), 3)
        self.assertIn("digraph", resultado["bloques"][2]["dot"])

    def test_ejecutar_programa_con_errores(self):
        resultado = self.ejecutar("graficar NoExiste")
        self.assertTrue(resultado["tiene_errores"])
        self.assertEqual(resultado["diagnosticos"][0]["linea"], 1)

    def test_peticion_invalida(self):
        peticion = urllib.request.Request(self.direccion + "/api/ejecutar", data=b"no es json", method="POST")
        with self.assertRaises(urllib.error.HTTPError) as contexto:
            urllib.request.urlopen(peticion)
        self.assertEqual(contexto.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
