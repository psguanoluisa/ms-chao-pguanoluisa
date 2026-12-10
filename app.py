from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = "hola pguanoluisa proyecto".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8000), HelloHandler)
    print("Servicio disponible en http://localhost:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nCerrando el servicio...")
    finally:
        server.server_close()
