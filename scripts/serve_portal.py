#!/usr/bin/env python3
"""
Enterprise Blockchain Security: Local Web Portal Server
Compiles latest portal data and starts a lightweight local HTTP server.
"""

import os
import sys
import argparse
import subprocess
from http.server import HTTPServer, SimpleHTTPRequestHandler

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTAL_DIR = os.path.join(REPO_ROOT, "portal")


class PortalRequestHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=PORTAL_DIR, **kwargs)

    def log_message(self, format, *args):
        # Clean logging
        sys.stderr.write(f"[Portal] {self.address_string()} - {format % args}\n")


def build_portal_data():
    compiler_script = os.path.join(PORTAL_DIR, "build_portal.py")
    res = subprocess.run([sys.executable, compiler_script], cwd=REPO_ROOT, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[ERROR] Failed to compile portal data:\n{res.stderr}")
        sys.exit(1)
    print(res.stdout.strip())


def main():
    parser = argparse.ArgumentParser(description="Serve Enterprise Blockchain Security Web Portal")
    parser.add_argument("--port", type=int, default=8080, help="HTTP Server port (default: 8080)")
    parser.add_argument("--no-build", action="store_true", help="Skip data re-compilation")
    args = parser.parse_args()

    if not args.no_build:
        build_portal_data()

    port = args.port
    server = None
    for p in range(port, port + 20):
        try:
            server = HTTPServer(("127.0.0.1", p), PortalRequestHandler)
            port = p
            break
        except OSError:
            continue

    if not server:
        print(f"[ERROR] Could not bind to port {args.port} or subsequent 20 ports.")
        sys.exit(1)

    url_gateway = f"http://localhost:{port}/#/"
    url_tr = f"http://localhost:{port}/#/tr/home"
    url_en = f"http://localhost:{port}/#/en/home"

    print("\n" + "=" * 80)
    print("ENTERPRISE BLOCKCHAIN SECURITY: DUAL-LANGUAGE WEB PORTAL RUNNING")
    print("=" * 80)
    print(f" -> 🌐 Ana Kapı / Gateway (TR & EN): {url_gateway}")
    print(f" -> 🇹🇷 Türkçe Özellik Menüsü (Hub):  {url_tr}")
    print(f" -> 🇬🇧 English Feature Hub:          {url_en}")
    print(f" -> 🧪 Uygulamalı Lablar (8 Lab):    http://localhost:{port}/#/tr/labs/lab-00-dvp-atomic-settlement")
    print("=" * 80)
    print("Serving from:", PORTAL_DIR)
    print("Press Ctrl+C to stop the server.\n")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPortal server stopped.")
        server.server_close()


if __name__ == "__main__":
    main()
