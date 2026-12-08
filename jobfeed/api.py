
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json
import os

from jobfeed.feed import load, search


class JobFeedHandler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def do_GET(self):
        parsed_url = urlparse(self.path)

        if parsed_url.path != "/jobs":
            self.send_json(404, {"error": "Endpoint not found"})
            return

        params = parse_qs(parsed_url.query)

        city = params.get("city", [None])[0]
        role = params.get("q", [None])[0]

        try:
            jobs = load()

            results = search(
                jobs,
                city=city,
                role_contains=role,
                fresher_only=True
            )

            self.send_json(200, results)

        except (OSError, json.JSONDecodeError):
            self.send_json(
                500,
                {"error": "Unable to load job data"}
            )


def run():
    host = "0.0.0.0"
    port = int(os.environ.get("PORT", 8000))

    server = HTTPServer((host, port), JobFeedHandler)

    print("\n====================================")
    print("          JOB FEED API")
    print("====================================")
    print(f"Server listening on: {host}:{port}")
    print(f"Open in browser: http://localhost:{port}/jobs")
    print("\nAvailable endpoints:")
    print(f"All fresher jobs: http://localhost:{port}/jobs")
    print(f"Hyderabad: http://localhost:{port}/jobs?city=Hyderabad")
    print(f"Pune analysts: http://localhost:{port}/jobs?city=Pune&q=analyst")
    print("====================================")
    print("Press Ctrl+C to stop the server.\n")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Job Feed API...")
    finally:
        server.server_close()


if __name__ == "__main__":
    run()
