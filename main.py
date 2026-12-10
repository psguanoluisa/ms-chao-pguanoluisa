from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class ChaoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"chao"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8000), ChaoHandler)
    print("Servicio disponible en http://localhost:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
