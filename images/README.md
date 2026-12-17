# Prints das conversas com o agente

Capturas que demonstram o DIO Agent, especializado como GuardiAI, seguindo a skill `vulnerability-analysis`. O passo a passo completo está em [`../docs/exemplo-de-conversa.md`](../docs/exemplo-de-conversa.md) e os prompts em [`../docs/roteiro-de-testes.md`](../docs/roteiro-de-testes.md).

| Arquivo | Teste | O que mostra |
|---------|-------|--------------|
| `01-analise-app-vulneravel.png` | Teste 1 | O agente pergunta o contexto, encontra o SQL Injection, cita o MITRE ATT&CK e entrega o relatório em formato fixo |
| `02-validacao-correcao.png` | Teste 2 | A nova varredura confirmando que a falha foi mitigada |
| `03-perguntas-de-contexto.png` | Teste 3 | O agente pergunta o contexto, uma coisa por vez, antes de sugerir qualquer comando |

Observação: estas imagens ilustram o comportamento esperado do agente ao seguir a skill. Para gerar as suas próprias, abra o projeto no seu harness (Claude Code, Hermes, etc.) e repita os prompts do roteiro.
