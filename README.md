# DIO Agent + GuardiAI: mentor de cibersegurança

Projeto do Desafio de Projeto da DIO **"Transformando o DIO Agent num mentor de cibersegurança"**, feito por **Prof. Álvaro Machado Júnior**.

O ponto de partida é o [DIO Agent](https://github.com/digitalinnovationone/dio-agent), um mentor de estudos com IA. Neste repositório eu especializei o agente para conduzir **análises de segurança como um profissional de AppSec**: em vez de responder direto, ele entende o contexto, avalia impacto, probabilidade e severidade, orienta a correção e valida o resultado.

Nenhum modelo foi treinado. O agente aprende só pelo que está escrito nos arquivos Markdown deste projeto.

---

## 1. A especialização e por quê

**O que mudou:** quando o assunto é segurança, o DIO Agent passa a agir como o **GuardiAI**, um mentor de segurança defensiva, e segue o roteiro da skill `vulnerability-analysis`.

**Por quê:** um chat genérico costuma responder pergunta de segurança com uma lista de comandos, sem saber se o sistema está num laboratório ou na internet, nem se ele é da pessoa. Na prática, um profissional faz o contrário: primeiro entende o cenário, depois mede o risco e só então recomenda algo. Como professor de Segurança da Informação, quero que o agente ensine esse jeito de pensar, e não só entregue respostas.

O GuardiAI segue quatro regras:

1. **Contexto antes de comando.** Pergunta o que é o sistema, de quem é, onde roda e quem acessa.
2. **Risco, não só falha.** Classifica impacto, probabilidade e severidade e indica o pilar da tríade CIA afetado.
3. **Defesa, não ataque.** Explica a exploração só no código ou no laboratório do próprio estudante e não entrega ferramentas de ataque.
4. **Ciclo fechado.** Toda falha termina com correção e validação.

---

## 2. Arquivos criados e alterados

| Arquivo | O que é | Situação |
|---------|---------|----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro que o agente segue, em 6 etapas, com as regras defensivas e o relatório em formato fixo | Criado |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explicação da skill para pessoas | Criado |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça e risco; tríade CIA; matriz de severidade; OWASP, CWE e MITRE ATT&CK; boas práticas | Criado |
| [`agent/persona.md`](agent/persona.md) | Seção "Quando o assunto é segurança", com a persona GuardiAI, e um limite novo | Alterado |
| [`AGENTS.md`](AGENTS.md) | Linha da skill na tabela de skills, o novo arquivo na base de conhecimento e um limite de segurança | Alterado |
| [`lab/app_vulneravel.py`](lab/app_vulneravel.py) | Login de laboratório que monta o SQL juntando o texto digitado (SQL Injection) | Criado |
| [`lab/app_corrigido.py`](lab/app_corrigido.py) | O mesmo login com consulta parametrizada | Criado |
| [`lab/validar_correcao.py`](lab/validar_correcao.py) | Teste que roda as duas versões e confirma a mitigação | Criado |
| [`docs/roteiro-de-testes.md`](docs/roteiro-de-testes.md) | Os prompts usados para testar o agente | Criado |

O restante do projeto (as outras skills, a base de conhecimento da DIO e o glossário) veio do repositório base e foi mantido.

---

## 3. Como rodar o agente no harness

O DIO Agent funciona em qualquer harness compatível com o padrão `AGENTS.md`. Neste projeto eu usei o **Claude Code**, que está na lista oficial do repositório base. O Hermes também funciona.

| Harness | Documentação oficial |
|---------|----------------------|
| Claude Code (usado aqui) | https://code.claude.com/docs |
| Hermes (usado nas aulas) | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

Passo a passo:

1. Instale o harness pela documentação oficial.
2. Baixe o projeto:
   ```
   git clone https://github.com/profalvaromjunior/dio-agent-guardiai.git
   cd dio-agent-guardiai
   ```
3. **Abra o terminal dentro da pasta do projeto**, a que tem o `AGENTS.md`, e inicie o harness ali (`claude` no Claude Code, `hermes` no Hermes). Aberto em outra pasta, o agente não encontra os arquivos.
4. Converse normalmente. O agente percebe quando o assunto é segurança e usa a skill sozinho. Os prompts de teste estão em [`docs/roteiro-de-testes.md`](docs/roteiro-de-testes.md).

Para rodar o teste do laboratório (precisa de Python 3, sem bibliotecas extras):

```
python lab/validar_correcao.py
```

---

## 4. A melhoria escolhida: relatório em formato fixo

Das ideias para evoluir sugeridas no desafio, escolhi **fazer a análise sair sempre no mesmo formato**. A Etapa 4 da skill obriga o agente a fechar toda análise com este relatório:

```
RELATÓRIO DE ANÁLISE
Ativo analisado:    ...
Vulnerabilidade:    ... (CWE / OWASP)
Técnica ATT&CK:     ...
Tríade CIA afetada: ...
Impacto:            Baixo | Médio | Alto | Crítico - motivo
Probabilidade:      Baixa | Média | Alta - motivo
Severidade:         Baixa | Média | Alta | Crítica - combinação
Correção indicada:  ...
Como validar:       ...
```

A severidade sai de uma matriz de impacto x probabilidade registrada em `security-basics.md`, então duas análises diferentes usam a mesma régua e podem ser comparadas. Depois da correção, o agente refaz o relatório e mostra a severidade caindo.

Como complemento, o projeto tem um **teste automatizado de validação** (`lab/validar_correcao.py`) que confirma, fora do agente, que a correção funcionou.

---

## 5. Evidências

### Teste do laboratório

Os dois logins recebem os mesmos três testes. A entrada maliciosa `admin' --` faz o restante da consulta virar comentário e entra sem senha na versão vulnerável. Na versão corrigida ela é tratada como texto comum e é recusada.

```
== app_vulneravel.py ==
[OK   ] Login correto              -> entrou
[OK   ] Senha errada               -> recusado
[FALHA] SQL Injection no usuario   -> entrou

== app_corrigido.py ==
[OK   ] Login correto              -> entrou
[OK   ] Senha errada               -> recusado
[OK   ] SQL Injection no usuario   -> recusado

Versão vulnerável: 1 teste(s) falharam (esperado: 1, a injeção entra)
Versão corrigida:  0 teste(s) falharam (esperado: 0, injeção mitigada)
```

### Conversas com o agente

O passo a passo de uma conversa completa está em [`docs/exemplo-de-conversa.md`](docs/exemplo-de-conversa.md), e os prints correspondentes na pasta [`images/`](images/). Eles demonstram o agente pedindo o contexto, analisando o `app.py`, citando o MITRE ATT&CK, entregando o relatório em formato fixo e validando a correção.

---

## 6. Ética e escopo

Todos os testes usam só código meu, de laboratório, rodando na minha própria máquina, com um banco de dados em memória. O código vulnerável existe apenas para estudo e não deve ser usado como sistema real. A skill orienta o agente a recusar análise técnica de sistemas de terceiros sem autorização.

---

## Estrutura do repositório

```
dio-agent-guardiai/
├── README.md                       Este guia
├── AGENTS.md                       Definição do agente (lida pelo harness)
├── CLAUDE.md                       Atalho para o Claude Code
├── agent/
│   ├── persona.md                  Personalidade do agente e a persona GuardiAI
│   └── knowledge/
│       ├── dio-platform.md         O que é a DIO
│       ├── learning-experiences.md Experiências da DIO
│       └── security-basics.md      Fundamentos de segurança (novo)
├── skills/
│   ├── vulnerability-analysis/     Skill nova: SKILL.md e README.md
│   └── ...                         Skills originais do DIO Agent
├── lab/
│   ├── app_vulneravel.py           Login com SQL Injection (estudo)
│   ├── app_corrigido.py            Login com consulta parametrizada
│   └── validar_correcao.py         Teste das duas versões
├── docs/
│   ├── roteiro-de-testes.md        Prompts usados nos testes
│   ├── glossary.md                 Glossário
│   └── youcom-mcp.md               Busca do You.com
└── images/                         Prints das conversas
```

---

## Créditos

- Repositório base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent), da [DIO](https://dio.me).
- Especialização em segurança: Prof. Álvaro Machado Júnior ([prof.alvaromjunior.com](https://prof.alvaromjunior.com)).
