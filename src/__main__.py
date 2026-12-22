import os
from http.server import BaseHTTPRequestHandler, HTTPServer


class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"Hello, DevOps!\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    host = os.environ.get("HELLO_BIND", "127.0.0.1")
    port = 8080
    with HTTPServer((host, port), HelloHandler) as server:
        print(f"Listening at http://{host}:{port}", flush=True)
        server.serve_forever()
