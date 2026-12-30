"""Read-only SOC dashboard with synthetic alerts."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

ALERTS = {"low": 7, "medium": 3, "high": 1, "critical": 0}


def route(path):
    if path == "/health":
        return 200, {"status": "ok"}
    if path == "/alerts/summary":
        return 200, {"counts": ALERTS, "total": sum(ALERTS.values())}
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, payload = route(self.path)
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
