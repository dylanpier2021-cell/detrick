"""Preview the built site with clean URLs, the way Netlify/Cloudflare Pages serve it.

    python3 src/serve.py [port]     ->  http://localhost:8000
"""
import http.server
import os
import sys

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=SITE, **kw)

    def send_head(self):
        path = self.path.split("?")[0].split("#")[0]
        full = os.path.join(SITE, path.lstrip("/"))
        if path != "/" and not os.path.exists(full) and os.path.isfile(full + ".html"):
            self.path = path + ".html"
        elif path != "/" and not os.path.exists(full):
            body = open(os.path.join(SITE, "404.html"), "rb").read()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            import io
            return io.BytesIO(body)
        return super().send_head()

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    print(f"http://localhost:{port}")
    http.server.ThreadingHTTPServer(("", port), Handler).serve_forever()
