from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs, urlparse
import json

BASE_DIR = Path(__file__).resolve().parent
PORT = 3000


def calcular_temperaturas(valor_celsius: float) -> dict:
    fahrenheit = round(valor_celsius * 1.8 + 32, 2)
    kelvin = round(valor_celsius + 273.15, 2)

    return {
        "grados": fahrenheit,
        "fahrenheit": fahrenheit,
        "kelvin": kelvin,
    }


class MiServidor(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def _enviar_json(self, payload: dict, status_code: int = 200):
        cuerpo = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        ruta = urlparse(self.path).path
        if ruta == "/":
            self.path = "/chat/index.html"
        return super().do_GET()

    def do_POST(self):
        try:
            longitud = int(self.headers.get("Content-Length", 0))
            cuerpo_raw = self.rfile.read(longitud).decode("utf-8").strip()

            if cuerpo_raw.startswith("{"):
                datos = json.loads(cuerpo_raw)
            else:
                parsed = parse_qs(cuerpo_raw)
                datos = {k: v[0] for k, v in parsed.items()}

            if "celsius" not in datos:
                self._enviar_json({"error": "Falta el campo 'celsius'."}, status_code=400)
                return

            c = float(datos["celsius"])
            resultado = calcular_temperaturas(c)
            self._enviar_json(resultado, status_code=200)

        except ValueError:
            self._enviar_json(
                {"error": "El valor de 'celsius' debe ser numérico."},
                status_code=400,
            )
        except Exception as exc:
            self._enviar_json({"error": str(exc)}, status_code=500)

if __name__ == "__main__":
    print(f"Servidor ejecutándose en http://localhost:{PORT}")
    servidor = HTTPServer(("localhost", PORT), MiServidor)
    servidor.serve_forever()