from http.server import HTTPServer, SimpleHTTPRequestHandler
from http.cookies import SimpleCookie
from urllib.parse import urlparse, parse_qs
import json
import re
import secrets

import crud_clientes
import crud_productos
import crud_usuarios_usss020425

port = 3000
crudClientes = crud_clientes.crud_clientes()
crudProductos = crud_productos.crud_productos()
crudUsuarios = crud_usuarios_usss020425.crud_usuarios_usss020425()

# Sesiones activas en memoria: token -> datos del usuario
sesiones = {}


class miServidor(SimpleHTTPRequestHandler):
    def responder_json(self, datos, codigo=200, cookie=None):
        cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.end_headers()
        self.wfile.write(cuerpo)

    def redirigir(self, destino):
        self.send_response(302)
        self.send_header("Location", destino)
        self.end_headers()

    def leer_datos(self):
        try:
            longitud = int(self.headers.get("Content-Length", 0))
            if longitud <= 0:
                return None
            return json.loads(self.rfile.read(longitud).decode("utf-8"))
        except (ValueError, json.JSONDecodeError):
            return None

    def token_sesion(self):
        try:
            cookies = SimpleCookie()
            cookies.load(self.headers.get("Cookie", ""))
            return cookies["sesion"].value if "sesion" in cookies else None
        except Exception:
            return None

    def sesion_activa(self):
        return sesiones.get(self.token_sesion())

    def autenticado(self):
        return self.sesion_activa() is not None

    def do_POST(self):
        ruta = urlparse(self.path).path

        if ruta == "/login":
            datos = self.leer_datos()
            if not isinstance(datos, dict) or not datos.get("usuario") or not datos.get("clave"):
                self.responder_json({"msg": "Debe ingresar usuario y clave"}, 400)
                return

            usuario = crudUsuarios.autenticar(
                datos["usuario"].strip(), datos["clave"]
            )
            if usuario is None:
                self.responder_json({"msg": "Usuario o clave incorrectos"}, 401)
                return

            token = secrets.token_hex(24)
            sesiones[token] = usuario
            self.responder_json(
                {"msg": "ok", "usuario": usuario["usuario"]},
                cookie=f"sesion={token}; HttpOnly; Path=/; SameSite=Lax"
            )
            return

        if ruta == "/logout":
            token = self.token_sesion()
            if token:
                sesiones.pop(token, None)
            self.responder_json(
                {"msg": "ok"},
                cookie="sesion=; HttpOnly; Path=/; Max-Age=0; SameSite=Lax"
            )
            return

        if not self.autenticado():
            self.responder_json({"msg": "Sesión no iniciada"}, 401)
            return

        datos = self.leer_datos()
        if not isinstance(datos, dict):
            self.responder_json({"msg": "Datos inválidos"}, 400)
            return

        if datos.get("modulo") == "cliente":
            respuesta = crudClientes.administrar(datos)
        elif datos.get("modulo") == "producto":
            respuesta = crudProductos.administrar(datos)
        elif datos.get("modulo") == "usuario":
            respuesta = crudUsuarios.administrar(datos)
        else:
            self.responder_json({"msg": "Módulo no válido"}, 400)
            return

        self.responder_json({"msg": respuesta})

    def do_GET(self):
        urlParse = urlparse(self.path)
        qs = parse_qs(urlParse.query)
        ruta = urlParse.path

        if ruta == "/":
            self.path = "/index.html"
            return SimpleHTTPRequestHandler.do_GET(self)

        if ruta == "/sistema":
            if not self.autenticado():
                self.redirigir("/")
                return
            self.path = "/sistema.html"
            return SimpleHTTPRequestHandler.do_GET(self)

        if ruta == "/vistas":
            if not self.autenticado():
                self.redirigir("/")
                return
            form = qs.get('form', [''])[0]
            if not re.fullmatch(r"[A-Za-z0-9_]+", form):
                self.send_error(404, "Formulario no encontrado")
                return
            self.path = f"/modulos/{form}.html"
            return SimpleHTTPRequestHandler.do_GET(self)

        if ruta in ("/clientes", "/productos", "/usuarios"):
            if not self.autenticado():
                self.responder_json({"msg": "Sesión no iniciada"}, 401)
                return

            buscar = qs.get('buscar', [''])[0]
            if ruta == "/clientes":
                datos = crudClientes.consultar(buscar)
            elif ruta == "/productos":
                datos = crudProductos.consultar(buscar)
            else:
                datos = crudUsuarios.consultar(buscar)
            self.responder_json(datos or [])
            return

        # Evitar exponer archivos del servidor o de la base de datos
        if ruta.endswith((".py", ".sql", ".pyc")) or ruta.startswith("/.") or "/__pycache__/" in ruta:
            self.send_error(404)
            return

        # Las páginas del sistema requieren una sesión iniciada
        if (ruta.endswith(".html") and ruta != "/index.html") or ruta.startswith("/modulos/"):
            if not self.autenticado():
                self.redirigir("/")
                return

        return SimpleHTTPRequestHandler.do_GET(self)


if __name__ == "__main__":
    print(f"Servidor corriendo en el puerto {port}")
    server = HTTPServer(("localhost", port), miServidor)
    server.serve_forever()
