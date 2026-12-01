import sqlite3
import subprocess
import ipaddress
from flask import Flask, request

app = Flask(__name__)

# Corrección 1: SQL Injection (CWE-89)
@app.route("/usuario")
def obtener_usuario():
    username = request.args.get("username", "")

    with sqlite3.connect("usuarios.db") as conn:
        cursor = conn.cursor()
        query = "SELECT * FROM users WHERE username = ?"
        cursor.execute(query, (username,))
        usuarios = cursor.fetchall()

    return str(usuarios)


# Corrección 2: Command Injection (CWE-78)
@app.route("/ping")
def hacer_ping():
    ip = request.args.get("ip", "")

    try:
        direccion = ipaddress.ip_address(ip)
    except ValueError:
        return "Dirección IP no válida", 400

    resultado = subprocess.run(
        ["ping", "-c", "1", str(direccion)],
        capture_output=True,
        text=True,
        timeout=5,
        check=False
    )

    return resultado.stdout


# Corrección 3: Desactivar modo debug
if __name__ == "__main__":
    app.run(debug=False)
