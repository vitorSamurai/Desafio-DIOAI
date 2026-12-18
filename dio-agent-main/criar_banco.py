
import sqlite3

conexao = sqlite3.connect("usuarios.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY,
    usuario TEXT,
    senha TEXT
)
""")

cursor.execute(
    "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
    ("aluno", "senha123")
)

conexao.commit()
conexao.close()

print("Banco de dados de laboratório criado.")
