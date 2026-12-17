# Fundamentos de segurança da informação

Base de conhecimento usada pela skill `vulnerability-analysis`. Use estes termos de forma consistente e explique-os ao estudante com as analogias abaixo quando ele for iniciante.

## Os três conceitos que mais se confundem

| Conceito | O que é | Analogia |
|----------|---------|----------|
| **Vulnerabilidade** | Uma fraqueza no sistema: uma falha de código, uma configuração errada, um software desatualizado. | A janela da casa que fecha mal. |
| **Ameaça** | Algo ou alguém que pode se aproveitar da fraqueza: um atacante, um malware, um erro humano. | O ladrão que passa na rua. |
| **Risco** | A chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causaria. | A chance de o ladrão notar a janela e o quanto ele levaria. |

Resumo para o estudante: **risco = probabilidade x impacto**. Sem vulnerabilidade ou sem ameaça, o risco cai.

Outros termos úteis:

- **Exploit:** a forma concreta de se aproveitar de uma vulnerabilidade.
- **Mitigação:** a medida que reduz o risco (corrigir a falha, limitar o acesso, monitorar).
- **Superfície de ataque:** tudo o que fica exposto e pode ser atacado (portas abertas, formulários, APIs).

## A tríade CIA

Toda falha afeta pelo menos um destes três pilares:

| Pilar | Pergunta | Exemplo de quebra |
|-------|----------|-------------------|
| **Confidencialidade** | Só quem pode vê a informação? | Senhas vazadas por um SQL Injection. |
| **Integridade** | A informação continua correta, sem alteração indevida? | Um atacante muda o saldo de uma conta no banco de dados. |
| **Disponibilidade** | O sistema funciona quando precisa? | Um ataque derruba o site ou um ransomware trava os arquivos. |

## Como classificar impacto, probabilidade e severidade

**Impacto** (o estrago se acontecer):
- **Baixo:** dado sem importância, sem efeito para pessoas ou negócio.
- **Médio:** exposição ou alteração limitada, recuperável.
- **Alto:** dados pessoais, credenciais ou funções importantes comprometidas.
- **Crítico:** controle total do sistema ou do banco de dados, vazamento em massa.

**Probabilidade** (a chance de acontecer):
- **Baixa:** exige acesso interno, condição rara ou muito conhecimento.
- **Média:** exige algum acesso ou conhecimento, mas é viável.
- **Alta:** exposto na internet, fácil de achar e de explorar.

**Severidade** (combinação dos dois):

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Baixo** | Baixa | Baixa | Média |
| **Médio** | Baixa | Média | Alta |
| **Alto** | Média | Alta | Crítica |
| **Crítico** | Alta | Crítica | Crítica |

Explique sempre a escolha com base no contexto. Um laboratório isolado na máquina do estudante tem probabilidade menor que o mesmo código publicado na internet.

## Referências que o agente cita

- **OWASP Top 10:** a lista das falhas mais comuns em aplicações web (https://owasp.org/www-project-top-ten/).
- **CWE:** o catálogo de tipos de fraqueza de software. Exemplo: CWE-89, SQL Injection (https://cwe.mitre.org).
- **MITRE ATT&CK:** o catálogo de técnicas usadas por atacantes. Exemplo: T1190, Exploit Public-Facing Application (https://attack.mitre.org).

Se não tiver certeza de um ID, diga isso ao estudante e oriente a conferir no site oficial.

## Boas práticas que valem para quase tudo

**No código**
- Nunca monte comandos (SQL, shell) juntando texto digitado pelo usuário. Use consultas parametrizadas.
- Valide e limite toda entrada: tipo, tamanho e formato.
- Guarde senhas com hash forte e salt (bcrypt, scrypt ou Argon2), nunca em texto puro.
- Mostre mensagens de erro genéricas ao usuário e registre os detalhes só no log.
- Não deixe senhas e chaves dentro do código. Use variáveis de ambiente ou um cofre de segredos.

**No servidor**
- Mantenha o sistema e os pacotes atualizados.
- Exponha só o necessário: feche portas que não usa e restrinja o acesso por firewall.
- Use autenticação por chave no SSH, desative login direto do root e limite tentativas.
- Dê a cada usuário e serviço só a permissão de que ele precisa (menor privilégio).
- Ative logs, acompanhe-os e tenha backups testados.

**No processo**
- Revise a segurança de cada mudança antes de ir para produção (DevSecOps).
- Teste só o que é seu ou o que você tem autorização por escrito para testar.
