"""HTTP endpoint: GET /jobs?city=Pune&q=analyst[&fresher_only=false]. Standard library only."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from jobfeed.feed import load, search

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "jobs.json")
JOBS = load(DATA_PATH)


def _flag(value, default):
    if value is None:
        return default
    return value.strip().lower() not in ("0", "false", "no", "off")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/jobs":
            return self._send(404, {"error": "not found"})
        params = parse_qs(url.query)
        result = search(
            JOBS,
            city=(params.get("city") or [None])[0],
            role_contains=(params.get("q") or [None])[0],
            fresher_only=_flag((params.get("fresher_only") or [None])[0], True),
        )
        self._send(200, result)

    def _send(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def main():
    port = int(os.environ.get("PORT", "8000"))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
