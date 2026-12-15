import sqlite3
from contextlib import closing


def fazer_login(usuario, senha):
    query = "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1"

    # Os valores são enviados separadamente da instrução SQL. Assim, conteúdo
    # fornecido pelo usuário é tratado como dado, não como parte da consulta.
    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        cursor = conexao.cursor()
        cursor.execute(query, (usuario, senha))
        resultado = cursor.fetchone()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."