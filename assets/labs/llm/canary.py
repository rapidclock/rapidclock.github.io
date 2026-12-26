import hashlib
import json
import struct
import sys
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread
from time import perf_counter_ns

from serve_suffix import FORMAT, serve, unpack


class Trial:
    def __init__(self, data):
        self.gap = unpack(data)
        self.version = hashlib.sha256(data).hexdigest()[:12]
        self.active = True
        self.seen = self.changed = self.failures = 0

    def predict(self, word, slot):
        self.seen += 1
        if not (isinstance(word, str) and 1 <= len(word) <= 32 and
                word.isascii() and word.isalpha() and word.islower()):
            return ["review", "validation"]
        old = "are" if word.endswith("s") else "is"
        if not self.active or slot % 10 != 0:
            return [old, "rule"]
        new = serve(self.gap, word)
        self.changed += int(new != old)
        return [new, self.version]

    def judge(self, version, answer, expected):
        if version == self.version and answer != expected:
            self.failures += 1
            self.active = False


def exercise(predict, trial):
    assert predict("CAT", 0) == ["review", "validation"]
    assert predict("ships", 1) == ["are", "rule"]
    result = predict("ships", 0)
    assert result[1] == trial.version
    trial.judge(result[1], result[0], "are")
    print("candidate", result, "active", trial.active)
    if result[0] != "are":
        assert predict("ships", 0) == ["are", "rule"]
    trial.active = False
    assert predict("ships", 0) == ["are", "rule"]


def loopback(trial):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if self.path != "/word" or not 0 < length <= 256:
                    raise ValueError
                item = json.loads(self.rfile.read(length))
                if not isinstance(item, dict) or type(item.get("slot")) is not int:
                    raise ValueError
            except ValueError:
                self.send_error(400)
                return
            response = json.dumps(trial.predict(item.get("word"), item["slot"])).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()
            self.wfile.write(response)

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()

        def call(word, slot):
            client = HTTPConnection(*server.server_address, timeout=5)
            try:
                client.request("POST", "/word", json.dumps(dict(word=word, slot=slot)))
                response = client.getresponse()
                assert response.status == 200
                return json.loads(response.read())
            finally:
                client.close()

        try:
            exercise(call, trial)
            times = []
            for _ in range(100):
                start = perf_counter_ns()
                result = call("ships", 0)
                assert result == ["are", "rule"]
                times.append(perf_counter_ns() - start)
            print("fallback p95 ms", sorted(times)[94] / 1e6)
        finally:
            server.shutdown()
            thread.join()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This exercise requires assertions. Run without -O or PYTHONOPTIMIZE.")
    dummy = struct.pack(FORMAT, b"END1", 1., 0., *([0] * 78))
    check = Trial(dummy)
    exercise(check.predict, check)
    assert check.failures == 1 and not check.active
    if "--http" in sys.argv:
        data = Path(sys.argv[2]).read_bytes() if len(sys.argv) == 3 else dummy
        live = Trial(data)
        loopback(live)
        print("requests, changes, failures", live.seen, live.changed, live.failures)
