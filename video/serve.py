#!/usr/bin/env python3
"""Serves this project folder on this computer (localhost only) for the intro video, and saves what
intro.html sends: /save/frames/<number>.jpg into work/frames/, /save/stills/<name>.jpg into work/stills/,
and /save/<name>.json or .png into work/.

    python3 video/serve.py      # then http://127.0.0.1:8768/video/intro.html?t=10
"""
import functools, http.server, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, "video", "work")


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args):
        pass

    def do_POST(self):
        m = re.fullmatch(r"/save/(?:(frames|stills)/)?([\w.-]+\.(?:jpg|json|png))", self.path)
        if not m:
            self.send_error(400)
            return
        out = os.path.join(WORK, m.group(1) or "")
        os.makedirs(out, exist_ok=True)
        data = self.rfile.read(int(self.headers["Content-Length"]))
        with open(os.path.join(out, m.group(2)), "wb") as f:
            f.write(data)
        self.send_response(200)
        self.end_headers()


if __name__ == "__main__":
    http.server.ThreadingHTTPServer(("127.0.0.1", int(os.environ.get("VIDEO_PORT", 8768))), functools.partial(Handler, directory=ROOT)).serve_forever()
