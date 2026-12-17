"""
Laboratório de AppSec - VERSÃO CORRIGIDA

Mesmo login de estudo, agora com consulta parametrizada: o banco recebe
o comando e os dados separados, então o texto digitado nunca vira SQL.
"""
import sqlite3


def criar_banco():
    """Cria um banco em memória com um usuário de teste."""
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conexao.execute("INSERT INTO usuarios VALUES ('admin', 'senha-de-laboratorio')")
    conexao.commit()
    return conexao


def login(conexao, usuario, senha):
    # CORREÇÃO: os "?" são preenchidos pelo driver como dados, nunca como código
    consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    resultado = conexao.execute(consulta, (usuario, senha)).fetchone()
    return resultado is not None


if __name__ == "__main__":
    banco = criar_banco()
    nome = input("Usuário: ")
    senha = input("Senha: ")
    if login(banco, nome, senha):
        print("Login aceito")
    else:
        print("Usuário ou senha inválidos")
