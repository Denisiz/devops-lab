import json
import os
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

START_TIME = time.time()
APP_NAME = os.getenv("APP_NAME", "devops-lab")
APP_PORT = int(os.getenv("APP_PORT", "8080"))


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload):
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send_json(200, {"status": "ok", "service": APP_NAME})
            return

        if self.path == "/metrics":
            uptime = int(time.time() - START_TIME)
            body = (
                "# HELP devops_lab_app_up Application availability\n"
                "# TYPE devops_lab_app_up gauge\n"
                "devops_lab_app_up 1\n"
                "# HELP devops_lab_app_uptime_seconds Application uptime\n"
                "# TYPE devops_lab_app_uptime_seconds counter\n"
                f"devops_lab_app_uptime_seconds {uptime}\n"
            ).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; version=0.0.4")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        self._send_json(
            200,
            {
                "service": APP_NAME,
                "message": "Hello from DevOps Lab",
                "endpoints": ["/", "/health", "/metrics"],
            },
        )

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args), flush=True)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", APP_PORT), Handler)
    print(f"{APP_NAME} listening on {APP_PORT}", flush=True)
    server.serve_forever()
