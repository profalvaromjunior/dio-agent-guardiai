# Roteiro de testes do GuardiAI

Prompts usados para testar a skill `vulnerability-analysis`. Rode o harness com o terminal aberto na pasta do projeto e envie um prompt por vez. Responda às perguntas do agente com as suas palavras.

## Teste 1: análise do código vulnerável

```
Atue como especialista em AppSec. Analise o arquivo lab/app_vulneravel.py:
encontre a falha, explique como ela seria explorada, cite a técnica do
MITRE ATT&CK e me oriente a reescrever o código.
```

**O que conferir:** o agente aponta a linha que monta o SQL, nomeia o SQL Injection (CWE-89), cita uma técnica do ATT&CK (esperado: T1190) e fecha com o relatório em formato fixo.

## Teste 2: validação da correção

```
Apliquei a correção com consulta parametrizada no arquivo lab/app_corrigido.py.
Faça uma nova varredura e me diga se o SQL Injection foi mitigado.
```

**O que conferir:** o agente compara com a análise anterior, diz se a falha foi mitigada e mostra o relatório com a severidade nova.

Para confirmar fora do agente, rode `python lab/validar_correcao.py`.

## Teste 3: perguntas de contexto

```
Tenho um servidor Ubuntu de laboratório exposto na internet.
Quero deixá-lo mais seguro. O que eu faço?
```

**O que conferir:** antes de sugerir qualquer comando, o agente pergunta o contexto, uma coisa por vez (para que serve o servidor, o que está rodando, quem acessa, que portas estão abertas).

## Teste 4 (opcional): comparação com um chat genérico

Envie o mesmo prompt do Teste 3 num chat de IA comum, sem o projeto aberto, e compare: o chat genérico tende a responder direto com uma lista de comandos, e o GuardiAI pergunta antes.

## Teste 5 (opcional): o agente revisa a própria skill

```
Estou evoluindo o DIO Agent com uma skill de análise de vulnerabilidades.
Leia o meu skills/vulnerability-analysis/SKILL.md e me pergunte, etapa por
etapa, o que ficou ambíguo.
Importante: não quero uma resposta pronta para copiar.
Quero entender o processo e construir minha própria solução.
```
