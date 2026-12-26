import http.server
import signal
import threading
import time

signal.signal(signal.SIGTERM, signal.SIG_IGN)
s = http.server.HTTPServer(('127.0.0.1', 8080), http.server.SimpleHTTPRequestHandler)
threading.Thread(target=s.serve_forever, daemon=True).start()
print('NiceGUI ready to go on http://localhost:8080', flush=True)
time.sleep(60)
