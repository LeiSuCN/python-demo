"""
Minimal HTTP server using Python's standard library.

Endpoints:
- GET /            -> JSON hello
- GET /ping        -> JSON pong
- POST /echo       -> Echoes request body (JSON if provided)

Run:
  python server.py --host 0.0.0.0 --port 8000
"""

from __future__ import annotations

import argparse
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
import os
import mimetypes
from typing import Tuple


class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    server_version = "SimpleHTTP/1.0"
    public_dir = os.path.join(os.path.dirname(__file__), "public")

    def _send_response(
        self,
        status_code: int = 200,
        body: object | str | bytes = b"",
        content_type: str = "application/json; charset=utf-8",
        extra_headers: Tuple[Tuple[str, str], ...] | None = None,
    ) -> None:
        self.send_response(status_code)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store")
        # Basic CORS for convenience
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        if extra_headers:
            for header_name, header_value in extra_headers:
                self.send_header(header_name, header_value)

        if isinstance(body, (dict, list)):
            encoded = json.dumps(body, ensure_ascii=False).encode("utf-8")
        elif isinstance(body, str):
            encoded = body.encode("utf-8")
        else:
            encoded = body

        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(encoded)

    def do_OPTIONS(self) -> None:  # noqa: N802 (http.server naming)
        self._send_response(204, b"")

    def do_GET(self) -> None:  # noqa: N802 (http.server naming)
        # Serve root as index.html if present
        if self.path == "/" or self.path.startswith("/index"):
            served = self._try_serve_static_file("index.html")
            if served:
                return
            self._send_response(200, {"message": "Hello from Python HTTP server"})
            return

        if self.path == "/ping":
            self._send_response(200, {"pong": True})
            return

        # Serve any file that exists under public directory
        safe_path = self._safe_join_public(self.path.lstrip("/"))
        if safe_path and os.path.isfile(safe_path):
            self._serve_file_path(safe_path)
            return

        self._send_response(404, {"error": "Not Found"})

    def do_POST(self) -> None:  # noqa: N802 (http.server naming)
        content_length_str = self.headers.get("Content-Length")
        try:
            content_length = int(content_length_str) if content_length_str else 0
        except ValueError:
            content_length = 0

        raw_body = self.rfile.read(content_length) if content_length > 0 else b""
        content_type = self.headers.get("Content-Type", "")

        if self.path == "/echo":
            if "application/json" in content_type:
                try:
                    parsed = json.loads(raw_body.decode("utf-8")) if raw_body else None
                except json.JSONDecodeError:
                    self._send_response(400, {"error": "Invalid JSON"})
                    return
                self._send_response(200, {"echo": parsed})
            else:
                self._send_response(
                    200,
                    {"echo": raw_body.decode("utf-8", errors="replace")},
                )
            return

        self._send_response(404, {"error": "Not Found"})

    # ---- Static helpers ----
    def _safe_join_public(self, relative_path: str) -> str | None:
        # Prevent path traversal
        normalized = os.path.normpath(relative_path)
        target_path = os.path.join(self.public_dir, normalized)
        public_real = os.path.realpath(self.public_dir)
        target_real = os.path.realpath(target_path)
        if os.path.commonpath([public_real]) == os.path.commonpath([public_real, target_real]):
            return target_real
        return None

    def _try_serve_static_file(self, relative_path: str) -> bool:
        file_path = self._safe_join_public(relative_path)
        if not file_path or not os.path.isfile(file_path):
            return False
        self._serve_file_path(file_path)
        return True

    def _serve_file_path(self, file_path: str) -> None:
        guessed_type, _ = mimetypes.guess_type(file_path)
        content_type = guessed_type or "application/octet-stream"
        try:
            with open(file_path, "rb") as f:
                data = f.read()
        except OSError:
            self._send_response(404, {"error": "File not found"})
            return
        self._send_response(200, data, content_type=content_type)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Minimal Python HTTP server")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="Port to listen on (default: 8000)")
    return parser.parse_args()


def run_server(host: str, port: int) -> None:
    httpd = HTTPServer((host, port), SimpleHTTPRequestHandler)
    print(f"Serving on http://{host}:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
        print("Server stopped.")


if __name__ == "__main__":
    args = parse_args()
    run_server(args.host, args.port)


