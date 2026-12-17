"""Local HTTP server: 127.0.0.1 only, stdlib http.server."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import PORTA_PADRAO, entrada_demo, monitorar
from .web import PAGINA_HTML


def make_handler():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _json(self, status, data):
            body = json.dumps(data).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/":
                body = PAGINA_HTML.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            elif self.path == "/api/health":
                self._json(200, {"ok": True, "agente": "ara1030", "porta": PORTA_PADRAO})
            elif self.path == "/api/demo":
                self._json(200, monitorar(entrada_demo()))
            else:
                self._json(404, {"error": "not found"})

        def do_POST(self):
            if self.path != "/api/monitorar":
                self._json(404, {"error": "not found"})
                return
            try:
                length = min(int(self.headers.get("Content-Length") or 0), 1024 * 1024)
                data = json.loads(self.rfile.read(length).decode("utf-8"))
                self._json(200, monitorar(data))
            except (ValueError, UnicodeDecodeError) as err:
                self._json(400, {"error": str(err)})

    return Handler


def serve(port=PORTA_PADRAO):
    server = ThreadingHTTPServer(("127.0.0.1", port), make_handler())
    print(f"ARA 1030 Biodiversity Monitor at http://127.0.0.1:{port}")
    server.serve_forever()
