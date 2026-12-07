#!/usr/bin/env python3
"""Serve the enquiry filter demo page and proxy /n8n/ to the local n8n.

Run from this folder:  python3 serve.py 8477
Then open http://localhost:8477/
The demo page calls /n8n/webhook/enquiry and /n8n/webhook/digest,
which this server forwards to n8n on port 5678 on the same machine.
No keys, no outside services, everything stays local.
"""
import http.server
import os
import sys
import urllib.request

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8477
N8N_BASE = os.environ.get("N8N_BASE", "http://127.0.0.1:5678")


class Handler(http.server.SimpleHTTPRequestHandler):
    def proxy(self, method):
        target = N8N_BASE + self.path[len("/n8n"):]
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else None
        req = urllib.request.Request(target, data=body, method=method)
        ctype = self.headers.get("Content-Type")
        if ctype:
            req.add_header("Content-Type", ctype)
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = resp.read()
                self.send_response(resp.status)
                self.send_header("Content-Type", resp.headers.get("Content-Type", "application/json"))
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
        except Exception as e:
            msg = ("The filter is not running. Start n8n, then try again. " + str(e)).encode()
            self.send_response(502)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(msg)))
            self.end_headers()
            self.wfile.write(msg)

    def do_GET(self):
        if self.path.startswith("/n8n/"):
            self.proxy("GET")
        else:
            super().do_GET()

    def do_POST(self):
        if self.path.startswith("/n8n/"):
            self.proxy("POST")
        else:
            self.send_error(404)

    def log_message(self, *args):
        pass


os.chdir(os.path.dirname(os.path.abspath(__file__)))
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
