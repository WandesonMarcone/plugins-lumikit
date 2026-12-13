#!/usr/bin/env python3
# Ponte Art-Net -> celular (Plugins LumiKit)
# Uso no notebook:  python ponte.py
# No Lumikit: ative a saída Art-Net apontando para o IP deste notebook (porta 6454).
# No celular (mesma rede): abra http://IP-DO-NOTEBOOK:8080
import socket, threading, json, base64, time, math
from http.server import BaseHTTPRequestHandler, HTTPServer
import os

universes = {i: bytearray(512) for i in range(16)}
last_packet = [0.0]

def artnet():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("0.0.0.0", 6454))
    print("Escutando Art-Net na porta 6454...")
    while True:
        data, _ = s.recvfrom(2048)
        if len(data) < 18 or data[:8] != b"Art-Net\x00":
            continue
        opcode = data[8] | (data[9] << 8)
        if opcode != 0x5000:  # ArtDmx
            continue
        universe = data[14] | (data[15] << 8)
        length = (data[16] << 8) | data[17]
        payload = data[18:18 + length]
        buf = universes.setdefault(universe, bytearray(512))
        buf[:len(payload)] = payload
        last_packet[0] = time.time()

class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass
    def do_GET(self):
        if self.path.startswith("/dmx.json"):
            body = json.dumps({
                "universes": {str(k): base64.b64encode(bytes(v)).decode()
                              for k, v in universes.items()},
                "age": time.time() - last_packet[0] if last_packet[0] else None,
            }).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers(); self.wfile.write(body); return
        name = "3d.html" if self.path in ("/", "/3d.html") else None
        if name and os.path.exists(name):
            body = open(name, "rb").read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers(); self.wfile.write(body); return
        self.send_response(404); self.end_headers()
        self.wfile.write(b"Coloque o arquivo 3d.html na mesma pasta da ponte.py")

if __name__ == "__main__":
    threading.Thread(target=artnet, daemon=True).start()
    ip = socket.gethostbyname(socket.gethostname())
    print(f"Ponte no ar. No celular (mesma rede) abra: http://{ip}:8080")
    print("No Lumikit, ative a saida Art-Net para este notebook (porta 6454).")
    HTTPServer(("0.0.0.0", 8080), H).serve_forever()
