from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class HolaMundoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body = "OK\n".encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if self.path != "/":
            self.send_error(404, "Ruta no encontrada")
            return

        body = "¡Hola, mundo!\n".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8000), HolaMundoHandler)
    print("Servidor escuchando en el puerto 8000", flush=True)
    server.serve_forever()
