import os, socket
from flask import Flask, request, jsonify

app = Flask(__name__)
IP = os.environ.get("SERVER_IP", "")
PORT = int(os.environ.get("SERVER_PORT", "30122"))
RCON = os.environ.get("RCON_PASSWORD", "")
PIN = os.environ.get("ADMIN_PIN", "")

def rcon(cmd):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(3)
    msg = f"\xff\xff\xff\xffrcon {RCON} {cmd}".encode('latin1')
    s.sendto(msg, (IP, PORT))
    try:
        data, _ = s.recvfrom(8192)
        return data.decode('latin1', errors='ignore').replace('\xff','')
    except:
        return 'Sin respuesta - revisa IP / puerto / contraseña'

@app.route("/")
def home():
    return open("index.html").read()

@app.route("/api", methods=["POST"])
def api():
    d = request.json
    if d.get("pin") != PIN:
        return jsonify({"reply": "PIN incorrecto"})
    return jsonify({"reply": rcon(d.get("cmd","status"))})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
