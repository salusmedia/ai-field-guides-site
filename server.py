#!/usr/bin/env python3
"""Zero-dependency UTF-8 static server for AI Field Guides marketing site."""

import os
import posixpath
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlsplit

ROOT_DIR = os.path.abspath(os.path.dirname(__file__))

CONTENT_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".md": "text/markdown; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".xml": "application/xml; charset=utf-8",
    ".txt": "text/plain; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".svg": "image/svg+xml; charset=utf-8",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".ico": "image/x-icon",
    ".woff2": "font/woff2",
}

BLOCKED_BASENAMES = {
    "server.py",
    "dockerfile",
    "railway.json",
    ".dockerignore",
    ".gitignore",
    "deploy_readme.md",
}


class StaticHandler(BaseHTTPRequestHandler):
    server_version = "AIFieldGuidesStatic/1.0"

    def do_GET(self) -> None:
        self._serve(send_body=True)

    def do_HEAD(self) -> None:
        self._serve(send_body=False)

    def _send_bytes(
        self, status: int, content_type: str, data: bytes, send_body: bool
    ) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        if send_body:
            self.wfile.write(data)

    def _send_404(self, send_body: bool) -> None:
        self._send_bytes(404, "text/plain; charset=utf-8", b"Not Found\n", send_body)

    def _send_redirect(self, location: str, send_body: bool) -> None:
        self.send_response(301)
        self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()

    def _is_blocked(self, rel_path: str) -> bool:
        parts = [p for p in rel_path.split("/") if p]
        for part in parts:
            if part.startswith(".") or part.lower() == "__pycache__":
                return True
        if parts and parts[-1].lower() in BLOCKED_BASENAMES:
            return True
        return False

    def _serve(self, send_body: bool) -> None:
        parsed = urlsplit(self.path)
        raw_path = unquote(parsed.path)
        query = f"?{parsed.query}" if parsed.query else ""

        if raw_path == "/health":
            self._send_bytes(200, "text/plain; charset=utf-8", b"OK\n", send_body)
            return

        if raw_path == "/zh":
            self._send_redirect(f"/zh/{query}", send_body)
            return

        normalized = posixpath.normpath(raw_path).lstrip("/")
        if normalized == ".":
            normalized = ""

        # Block hidden files, config files, and traversal attempts
        if ".." in normalized.split("/") or self._is_blocked(normalized):
            self._send_404(send_body)
            return

        fs_path = os.path.abspath(os.path.join(ROOT_DIR, normalized))
        if os.path.commonpath([ROOT_DIR, fs_path]) != ROOT_DIR:
            self._send_404(send_body)
            return

        if os.path.isdir(fs_path):
            if not raw_path.endswith("/"):
                self._send_redirect(f"{raw_path}/{query}", send_body)
                return
            index_path = os.path.join(fs_path, "index.html")
            if not os.path.isfile(index_path):
                self._send_404(send_body)
                return
            fs_path = index_path

        if not os.path.isfile(fs_path):
            self._send_404(send_body)
            return

        _, ext = os.path.splitext(fs_path)
        content_type = CONTENT_TYPES.get(ext.lower(), "application/octet-stream")

        try:
            with open(fs_path, "rb") as f:
                data = f.read()
        except OSError:
            self._send_404(send_body)
            return

        self._send_bytes(200, content_type, data, send_body)

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    port = int(os.environ.get("PORT", "8080"))
    server = ThreadingHTTPServer(("0.0.0.0", port), StaticHandler)
    print(f"Serving {ROOT_DIR} on 0.0.0.0:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
