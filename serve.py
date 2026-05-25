#!/usr/bin/env python3
# /// script
# requires-python = ">=3.8"
# ///

import http.server
import os
import webbrowser
from functools import partial

PORT = 8080
ROOT = os.path.dirname(os.path.abspath(__file__))


def main():
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    with http.server.HTTPServer(("", PORT), handler) as httpd:
        url = f"http://localhost:{PORT}"
        print(f"Serving at {url}  (Ctrl+C to stop)")
        webbrowser.open(url)
        httpd.serve_forever()


if __name__ == "__main__":
    main()
