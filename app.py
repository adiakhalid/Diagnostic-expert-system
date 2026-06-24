"""
app.py — run the expert system on your own computer.

There is no Flask here and nothing to install. This just starts Python's
built-in web server so the browser can open index.html and read its data
file the normal way.

Why we need it at all: if you open index.html by double-clicking it, the
browser treats it as a local file and refuses to let it load
data/knowledge_base.json (a security rule about local files). Serving the
folder through a real address like http://localhost:8000 avoids that, and
it's also exactly how the page behaves once it's live on GitHub Pages.

    Run it:   python app.py
    Stop it:  press Ctrl+C
"""

import http.server
import os
import socketserver
import webbrowser

PORT = 8000

# Serve files relative to this script, so it works no matter where you
# run it from.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), handler) as server:
    url = f"http://localhost:{PORT}"
    print(f"Expert system is running at {url}")
    print("Leave this window open while you use it. Press Ctrl+C to stop.")
    webbrowser.open(url)          # pop the page open automatically
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")