#!/usr/bin/env python3
"""
Jóga Permanentky — mini HTTP server
────────────────────────────────────
Spuštění:  python3 server.py
           (nebo dvojklik na start.command)

Server zobrazí URL pro Mac i iPhone.
Mac a iPhone musí být na stejné WiFi síti.
"""

import json
import os
import socket
import shutil
import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler

PORT      = 8080
DATA_FILE = 'yoga_data.json'
HTML_FILE = 'index.html'

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def backup():
    if os.path.exists(DATA_FILE):
        ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        shutil.copy(DATA_FILE, f'{DATA_FILE}.bak_{ts}')


def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return '127.0.0.1'


class Handler(BaseHTTPRequestHandler):

    def _cors(self):
        self.send_header('Access-Control-Allow-Origin',  '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_GET(self):
        if self.path in ('/', '/index.html'):
            try:
                with open(HTML_FILE, 'rb') as f:
                    body = f.read()
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self._cors()
                self.end_headers()
                self.wfile.write(body)
            except FileNotFoundError:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'index.html not found')

        elif self.path == '/data':
            try:
                with open(DATA_FILE, 'rb') as f:
                    body = f.read()
            except FileNotFoundError:
                body = b'{}'
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self._cors()
            self.end_headers()
            self.wfile.write(body)

        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == '/data':
            length = int(self.headers.get('Content-Length', 0))
            body   = self.rfile.read(length)
            try:
                json.loads(body)          # validate before writing
                backup()
                with open(DATA_FILE, 'wb') as f:
                    f.write(body)
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self._cors()
                self.end_headers()
                self.wfile.write(b'{"ok":true}')
            except (json.JSONDecodeError, IOError) as e:
                self.send_response(400)
                self._cors()
                self.end_headers()
                self.wfile.write(str(e).encode())
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, *_):
        pass   # tiché logy — zakomentuj pro debug


if __name__ == '__main__':
    ip     = get_local_ip()
    server = HTTPServer(('0.0.0.0', PORT), Handler)
    print()
    print('🧘 Jóga Permanentky server běží')
    print(f'   Mac:    http://localhost:{PORT}')
    print(f'   iPhone: http://{ip}:{PORT}')
    print()
    print('Data:   yoga_data.json  (v tomto adresáři)')
    print('Konec:  Ctrl+C')
    print()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nServer zastaven.')
