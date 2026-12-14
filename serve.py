#!/usr/bin/env python3
"""Lightweight local test server for MakeoverMonday 2026 Week 50 Data App."""
import http.server
import socket
import socketserver

HOST = '127.0.0.1'
PORT = 8080

class CleanHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        '': 'application/octet-stream',
        '.html': 'text/html; charset=utf-8',
        '.json': 'application/json; charset=utf-8',
        '.css': 'text/css; charset=utf-8',
        '.js': 'application/javascript; charset=utf-8',
        '.svg': 'image/svg+xml',
        '.png': 'image/png',
    }

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()

class FastTCPServer(socketserver.TCPServer):
    allow_reuse_address = True
    def server_bind(self):
        self.socket.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        super().server_bind()

if __name__ == '__main__':
    with FastTCPServer((HOST, PORT), CleanHandler) as httpd:
        print(f'Serving MakeoverMonday 2026 Week 50 Data App at http://{HOST}:{PORT}/')
        print('Press Ctrl+C to stop.')
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print('\nStopped.')
