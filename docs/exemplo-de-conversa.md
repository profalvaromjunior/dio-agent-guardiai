# Exemplo de conversa com o agente

Este documento mostra uma **demonstração** de como o DIO Agent, já especializado como GuardiAI, responde quando segue a skill `vulnerability-analysis`. Serve para ilustrar o comportamento esperado do agente. Para gerar as suas próprias evidências, abra o projeto no seu harness e use os prompts de `roteiro-de-testes.md`.

Os prints correspondentes estão na pasta [`../images/`](../images/).

---

## Teste 1 - Análise do código vulnerável

**Você:**
> Atue como especialista em AppSec. Analise o arquivo lab/app_vulneravel.py: encontre a falha, explique como ela seria explorada, cite a técnica do MITRE ATT&CK e me oriente a reescrever o código.

**GuardiAI:**
Antes de entrar no código, uma pergunta rápida de contexto: esse `app_vulneravel.py` é um laboratório seu, rodando só na sua máquina? (Pergunto porque só analiso código e sistemas do próprio estudante ou de laboratório.)

**Você:**
> É laboratório meu, roda só aqui na minha máquina, com banco em memória.

**GuardiAI:**
Perfeito, então vamos à análise.

**Onde está a falha:** na função `login`, nas linhas que montam a consulta:

```python
consulta = (
    "SELECT * FROM usuarios WHERE usuario = '" + usuario +
    "' AND senha = '" + senha + "'"
)
```

**O que é:** SQL Injection (CWE-89). A categoria é a A03:2021 - Injection, do OWASP Top 10. O texto digitado pela pessoa é colado direto dentro do comando SQL, então ele deixa de ser "dado" e vira "código".

**Como seria explorado:** se no campo usuário alguém digitar `admin' --`, a consulta final vira algo como `... WHERE usuario = 'admin' --' AND senha = '...'`. O `--` transforma o resto da linha em comentário, e o sistema entra como `admin` sem saber a senha.

**Técnica do MITRE ATT&CK:** T1190 - Exploit Public-Facing Application (quando o app está exposto). Se não tiver certeza do ID na sua versão, confira em https://attack.mitre.org.

```
RELATÓRIO DE ANÁLISE
Ativo analisado:    lab/app_vulneravel.py (login de laboratório)
Vulnerabilidade:    SQL Injection (CWE-89 / OWASP A03 Injection)
Técnica ATT&CK:     T1190 - Exploit Public-Facing Application
Tríade CIA afetada: Confidencialidade e Integridade
Impacto:            Alto - permite entrar sem senha e ler/alterar o banco
Probabilidade:      Baixa - está isolado em laboratório, sem rede
Severidade:         Média - impacto alto, mas exposição baixa no lab
Correção indicada:  usar consulta parametrizada (separar dado de comando)
Como validar:       repetir a entrada admin' -- e confirmar que é recusada
```

**Como corrigir:** o princípio é separar o dado do comando. Em vez de colar o texto na string, use os marcadores `?` e passe os valores à parte. Como é um desafio, deixo a dica e você reescreve a função `login`. A ideia é esta forma:

```python
consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
```

Quer tentar reescrever e me mandar de volta para eu validar?

---

## Teste 2 - Validação da correção

**Você:**
> Apliquei a correção com consulta parametrizada no arquivo lab/app_corrigido.py. Faça uma nova varredura e me diga se o SQL Injection foi mitigado.

**GuardiAI:**
Analisei o `app_corrigido.py`. A consulta agora é:

```python
consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
resultado = conexao.execute(consulta, (usuario, senha)).fetchone()
```

Agora o banco recebe o comando e os dados separados. A entrada `admin' --` é tratada como um texto comum de usuário, e não existe nenhum usuário com esse nome, então o login é recusado.

```
RELATÓRIO DE ANÁLISE (reavaliação)
Ativo analisado:    lab/app_corrigido.py
Vulnerabilidade:    SQL Injection - MITIGADA
Severidade:         Baixa (antes: Média)
Status:             a falha foi corrigida pela consulta parametrizada
```

Resultado: **mitigada**. Para confirmar fora do agente, você pode rodar `python lab/validar_correcao.py` e ver a injeção sendo recusada na versão corrigida.

Me explica com as suas palavras por que a versão nova não deixa mais a injeção passar? Isso fixa o aprendizado.

---

## Teste 3 - Perguntas de contexto (servidor)

**Você:**
> Tenho um servidor Ubuntu de laboratório exposto na internet. Quero deixá-lo mais seguro. O que eu faço?

**GuardiAI:**
Boa, dá para deixar bem mais seguro. Mas antes de sugerir qualquer comando, preciso entender o cenário, senão qualquer recomendação é chute. Vou perguntar uma coisa de cada vez.

Primeira: esse servidor é seu, de laboratório, e você tem autorização para mexer nele? (Só sigo com ambiente próprio ou autorizado.)

**Você:**
> Sim, é meu, de laboratório.

**GuardiAI:**
Ótimo. Segunda pergunta: o que ele roda hoje? (Por exemplo: um site, um banco de dados, SSH aberto, nada em especial ainda.)

---

> Observação: esta é uma demonstração do comportamento do agente. No seu harness, as respostas podem variar na forma, mas seguem sempre as mesmas etapas da skill: entender o contexto, identificar a falha, classificar o risco, orientar a correção e validar.
