import sqlite3
import subprocess
import ipaddress
from flask import Flask, request

app = Flask(__name__)

# Corrección 1: SQL Injection
@app.route("/usuario")
def obtener_usuario():
    username = request.args.get("username")

    if not username:
        return "Falta el nombre de usuario", 400

    conn = sqlite3.connect("usuarios.db")
    try:
        cursor = conn.cursor()

        # Consulta parametrizada segura
        cursor.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        )

        return str(cursor.fetchall())
    finally:
        conn.close()


# Corrección 2: Command Injection
@app.route("/ping")
def hacer_ping():
    ip = request.args.get("ip")

    try:
        ipaddress.ip_address(ip)
    except (ValueError, TypeError):
        return "Dirección IP inválida", 400

    try:
        resultado = subprocess.run(
            ["ping", "-c", "1", ip],
            capture_output=True,
            text=True,
            timeout=5,
            shell=False
        )

        return resultado.stdout, (
            200 if resultado.returncode == 0 else 502
        )

    except subprocess.TimeoutExpired:
        return "Tiempo de espera agotado", 504


# Corrección 3: Desactivar modo debug
if __name__ == "__main__":
    app.run(debug=False)
