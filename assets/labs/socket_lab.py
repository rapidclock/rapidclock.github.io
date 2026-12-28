"""Small HTTP service for the ss and curl lessons. Run with Python 3.8+.

Only loopback, fixed responses, no files served. Stop with Ctrl+C.
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from time import sleep

TAG = '"harbor-1"'
PAGE = b'{"berths":7}\n'


class Harbor(BaseHTTPRequestHandler):
    def do_HEAD(self):
        self.reply()

    def do_GET(self):
        self.reply()

    def reply(self):
        if self.path == "/old":
            self.send_response(302)
            self.send_header("Location", "/berths")
            self.end_headers()
            return
        if self.path == "/slow":
            sleep(5)
        if self.path in ("/berths", "/slow"):
            # This lab supports the exact single tag produced by curl's --etag-save.
            fresh = self.headers.get("If-None-Match") == TAG
            self.send_response(304 if fresh else 200)
            self.send_header("ETag", TAG)
            self.send_header("Cache-Control", "no-cache")
            body = PAGE
        else:
            fresh = False
            self.send_response(404)
            body = b'{"error":"unknown path"}\n'
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command == "GET" and not fresh:
            self.wfile.write(body)

    def log_message(self, *args):
        pass  # Keep request targets out of terminal logs.


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8765), Harbor) as server:
        print("Harbor is listening on http://127.0.0.1:8765/berths")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
