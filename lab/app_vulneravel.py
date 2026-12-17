"""
Laboratório de AppSec - VERSÃO VULNERÁVEL (de propósito)

Login de estudo que monta o SQL juntando o texto digitado pela pessoa.
Serve apenas para testar a skill vulnerability-analysis do DIO Agent.
Use somente na sua máquina. Não publique este código como sistema real.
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
    # FALHA: o texto digitado entra direto no comando SQL
    consulta = (
        "SELECT * FROM usuarios WHERE usuario = '" + usuario +
        "' AND senha = '" + senha + "'"
    )
    resultado = conexao.execute(consulta).fetchone()
    return resultado is not None


if __name__ == "__main__":
    banco = criar_banco()
    nome = input("Usuário: ")
    senha = input("Senha: ")
    if login(banco, nome, senha):
        print("Login aceito")
    else:
        print("Usuário ou senha inválidos")
