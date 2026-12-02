#!/usr/bin/env python3
"""Serve the simulation locally, telling the browser never to cache files."""
import functools, http.server, os

class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def send_head(self):
        del self.headers["If-Modified-Since"]
        return super().send_head()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

here = os.path.dirname(os.path.abspath(__file__))
site = os.path.join(here, "src")
handler = functools.partial(NoCacheHandler, directory=site)
print("Open http://localhost:8001 (Ctrl+C to stop)")
http.server.ThreadingHTTPServer(("127.0.0.1", 8001), handler).serve_forever()
