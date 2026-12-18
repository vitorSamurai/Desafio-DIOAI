
import sqlite3
from flask import Flask, request

app = Flask(__name__)

def conectar():
    return sqlite3.connect("usuarios.db")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form["usuario"]
        senha = request.form["senha"]

        conexao = conectar()
        cursor = conexao.cursor()

        # Consulta vulnerável: concatenação de entradas do usuário
        consulta = (
            "SELECT * FROM usuarios WHERE "
            f"usuario = '{usuario}' AND senha = '{senha}'"
        )

        cursor.execute(consulta)
        resultado = cursor.fetchone()
        conexao.close()

        if resultado:
            return "Login realizado!"
        return "Credenciais inválidas."

    return """
        <form method="POST">
            <input name="usuario" placeholder="Usuário">
            <input name="senha" type="password" placeholder="Senha">
            <button type="submit">Entrar</button>
        </form>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
