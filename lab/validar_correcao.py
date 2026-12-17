"""
Valida a correção do laboratório.

Roda os mesmos três testes nas duas versões do login:
1. login correto (deve entrar nas duas);
2. senha errada (deve ser recusado nas duas);
3. entrada maliciosa de SQL Injection no campo usuário
   (entra na versão vulnerável, é recusada na corrigida).

Uso: python lab/validar_correcao.py
"""
import app_corrigido
import app_vulneravel

TESTES = [
    ("Login correto", "admin", "senha-de-laboratorio", True),
    ("Senha errada", "admin", "chute", False),
    ("SQL Injection no usuario", "admin' --", "qualquer", False),
]


def rodar(modulo, nome_versao):
    print(f"\n== {nome_versao} ==")
    falhas = 0
    for descricao, usuario, senha, esperado in TESTES:
        banco = modulo.criar_banco()
        obtido = modulo.login(banco, usuario, senha)
        ok = obtido == esperado
        falhas += 0 if ok else 1
        estado = "OK   " if ok else "FALHA"
        resultado = "entrou" if obtido else "recusado"
        print(f"[{estado}] {descricao:<26} -> {resultado}")
    return falhas


if __name__ == "__main__":
    f1 = rodar(app_vulneravel, "app_vulneravel.py")
    f2 = rodar(app_corrigido, "app_corrigido.py")
    print()
    print(f"Versão vulnerável: {f1} teste(s) falharam (esperado: 1, a injeção entra)")
    print(f"Versão corrigida:  {f2} teste(s) falharam (esperado: 0, injeção mitigada)")
