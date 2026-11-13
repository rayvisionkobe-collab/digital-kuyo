# ローカルでPWAを出すための小さなサーバー
# 使い方: python3 serve.py  -> http://localhost:8000
import http.server, socketserver, os
PORT = 8000
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # PWAがオフラインでも動くように、キャッシュを短めに
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()
with socketserver.TCPServer(("", PORT), H) as httpd:
    print(f"Digital Kuyo - http://localhost:8000")
    print("止める時は Ctrl+C")
    httpd.serve_forever()
