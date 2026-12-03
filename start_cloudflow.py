from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from functools import partial
import threading
import webbrowser

folder = Path(__file__).resolve().parent
try:
    server = ThreadingHTTPServer(("127.0.0.1", 8765), partial(SimpleHTTPRequestHandler, directory=str(folder)))
except OSError as error:
    print(f"Could not start CloudFlow on port 8765: {error}")
    print("Close any previous CloudFlow server window and try again. The fixed address keeps your browser progress in one place.")
    raise SystemExit(1)
url = f"http://127.0.0.1:{server.server_port}/CloudFlow_Video_Studio.html"
print(f"CloudFlow is running at {url}\nKeep this window open. Press Ctrl+C to stop.", flush=True)
threading.Timer(0.5, lambda: webbrowser.open(url)).start()
try:
    server.serve_forever()
except KeyboardInterrupt:
    pass
finally:
    server.server_close()
