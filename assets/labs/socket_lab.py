"""Small HTTP service for the ss and curl lessons. Run with Python 3.8+.

It listens only on this computer and serves no files. Stop with Ctrl+C.

/berths    an answer at once          /slow      the same after five seconds
/old       moved to /berths           /busy      "busy" three times, then an answer
/book      POST: books a room, but answers only after five seconds
/bookings  the rooms that are booked
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from time import sleep

TAG = '"harbor-1"'
PAGE = b'{"berths":7}\n'
bookings = []
busy_calls = 0


class Harbor(BaseHTTPRequestHandler):
    def do_HEAD(self):
        self.reply()

    def do_GET(self):
        self.reply()

    def do_POST(self):
        room = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path == "/book":
            bookings.append(room.decode(errors="replace"))
            sleep(5)
        try:
            self.say(200 if self.path == "/book" else 404, "booked\n")
        except OSError:
            pass  # The caller did not wait for the answer.

    def say(self, code, text, **headers):
        self.send_response(code)
        for name, value in headers.items():
            self.send_header(name.replace("_", "-"), value)
        self.send_header("Content-Length", str(len(text)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(text.encode())

    def reply(self):
        global busy_calls
        if self.path == "/bookings":
            return self.say(200, f"{len(bookings)} bookings: {', '.join(bookings)}\n")
        if self.path == "/busy":
            busy_calls += 1
            if busy_calls % 4:
                return self.say(503, "busy\n", Retry_After="1")
            return self.say(200, "here you are\n")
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
