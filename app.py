import sqlite3


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    conexao = sqlite3.connect('banco_de_dados.db')
    try:
        cursor = conexao.cursor()
        # Parâmetros: o driver trata os valores como dados, nunca como SQL.
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        )
        return "Acesso Permitido!" if cursor.fetchone() else "Acesso Negado."
    finally:
        conexao.close()