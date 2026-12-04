import json
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .compilador import compilar_y_ejecutar

CARPETA_DEL_PAQUETE = Path(__file__).resolve().parent
PAGINA_PRINCIPAL = CARPETA_DEL_PAQUETE / "web" / "index.html"
BIBLIOTECA_VIZ = CARPETA_DEL_PAQUETE / "recursos" / "viz-standalone.js"
CARPETA_DE_EJEMPLOS = CARPETA_DEL_PAQUETE.parent / "ejemplos"
TAMANO_MAXIMO_DE_PROGRAMA = 200_000


def resultado_a_diccionario(resultado):
    diagnosticos = []
    for diagnostico in resultado.diagnosticos:
        diagnosticos.append({
            "gravedad": diagnostico.gravedad,
            "linea": diagnostico.linea,
            "columna": diagnostico.columna,
            "mensaje": diagnostico.mensaje,
        })
    bloques = []
    for bloque in resultado.bloques:
        bloques.append({
            "titulo": bloque.titulo,
            "linea": bloque.linea,
            "lineas": bloque.lineas,
            "dot": bloque.dot,
        })
    return {"diagnosticos": diagnosticos, "bloques": bloques, "tiene_errores": resultado.tiene_errores}


def leer_ejemplos():
    ejemplos = []
    if not CARPETA_DE_EJEMPLOS.exists():
        return ejemplos
    for archivo in sorted(CARPETA_DE_EJEMPLOS.glob("*.aut")):
        ejemplos.append({"nombre": archivo.stem, "codigo": archivo.read_text(encoding="utf-8")})
    return ejemplos


class ManejadorDePeticiones(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.responder(200, PAGINA_PRINCIPAL.read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/viz.js":
            self.responder(200, BIBLIOTECA_VIZ.read_bytes(), "application/javascript; charset=utf-8")
        elif self.path == "/api/ejemplos":
            self.responder_json(200, leer_ejemplos())
        elif self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
        else:
            self.responder_json(404, {"error": "no encontrado"})

    def do_POST(self):
        if self.path != "/api/ejecutar":
            self.responder_json(404, {"error": "no encontrado"})
            return
        longitud = int(self.headers.get("Content-Length", 0))
        if longitud > TAMANO_MAXIMO_DE_PROGRAMA:
            self.responder_json(413, {"error": "el programa es demasiado grande"})
            return
        try:
            datos = json.loads(self.rfile.read(longitud).decode("utf-8"))
            codigo = datos["codigo"]
        except (ValueError, KeyError):
            self.responder_json(400, {"error": "se esperaba un JSON con el campo 'codigo'"})
            return
        resultado = compilar_y_ejecutar(codigo)
        self.responder_json(200, resultado_a_diccionario(resultado))

    def responder(self, codigo, contenido, tipo):
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(contenido)))
        self.end_headers()
        self.wfile.write(contenido)

    def responder_json(self, codigo, datos):
        contenido = json.dumps(datos, ensure_ascii=False).encode("utf-8")
        self.responder(codigo, contenido, "application/json; charset=utf-8")

    def log_message(self, formato, *argumentos):
        return


def crear_servidor(puerto):
    return ThreadingHTTPServer(("127.0.0.1", puerto), ManejadorDePeticiones)


def iniciar_servidor(puerto, abrir_navegador=True):
    servidor = crear_servidor(puerto)
    direccion = f"http://localhost:{puerto}"
    print(f"AutómataLang corriendo en {direccion}  (Ctrl+C para detener)")
    if abrir_navegador:
        webbrowser.open(direccion)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nservidor detenido")
    finally:
        servidor.server_close()
