# DIO Agent - Especialização em Análise de Vulnerabilidades

Projeto do desafio da DIO em que evoluí o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para trabalhar como mentor de cibersegurança. Em vez de responder direto, ele primeiro entende o contexto, avalia impacto, probabilidade e severidade e só depois orienta a correção.

Nenhum modelo foi treinado. O agente muda de comportamento apenas pelo que está escrito nos arquivos Markdown do projeto: uma skill, um arquivo de conhecimento e a persona.

## Especialização e motivo

Escolhi análise de vulnerabilidades, com foco em segurança de aplicações e de infraestrutura.

Um chat comum costuma responder a uma pergunta de segurança com uma lista de comandos ou um código corrigido, sem saber onde o sistema roda, o que ele guarda ou se está exposto na internet. Quem trabalha com segurança faz o caminho contrário: pergunta antes e avalia depois. A mesma falha pode ser grave num servidor público e quase irrelevante num laboratório isolado, então o contexto muda a resposta.

Com a skill, o agente passa a:

- perguntar o contexto e a autorização antes de analisar qualquer coisa;
- separar o que é evidência do que é hipótese;
- avaliar impacto, probabilidade e severidade, justificando cada nível;
- orientar a correção e ajudar a conferir se ela funcionou;
- terminar com uma pergunta para o estudante explicar o que entendeu.

A skill é defensiva. Ela não fornece comandos de invasão nem payloads e só trabalha com sistemas do próprio estudante, de laboratório ou com autorização expressa.

## Arquivos criados e alterados

| Arquivo | O que foi feito |
|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado. É o roteiro que o agente segue, com `name`, `description`, quando usar, etapas, formato de resposta e regras |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado. Explica a skill para quem lê o projeto |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado. Define vulnerabilidade, ameaça, risco, a tríade confidencialidade, integridade e disponibilidade, e boas práticas |
| [`agent/persona.md`](agent/persona.md) | Alterado. Ganhou a seção "Especialização em Segurança" |
| [`AGENTS.md`](AGENTS.md) | Alterado. Ganhou uma linha na tabela de skills para o agente saber quando usar a nova skill |
| [`app.py`](app.py) | Criado. Código de laboratório com um login que monta o SQL juntando o que a pessoa digita |

## Como rodar o agente

Usei o Hermes, mas qualquer harness que leia o `AGENTS.md` deve funcionar.

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs) e configure um modelo com `hermes setup`.
2. Baixe o projeto:
   ```bash
   git clone https://github.com/juan23jbjob-gif/dio-agent.git
   cd dio-agent
   ```
3. Com o terminal aberto dentro da pasta do projeto, rode:
   ```bash
   hermes
   ```
   Se o Hermes for aberto em outra pasta, ele não encontra o `AGENTS.md`, o `agent/` nem o `skills/`.
4. Converse normalmente. Não precisa chamar a skill, o agente decide quando usá-la.

Pedidos que usei nos testes:

- "Atue como especialista em AppSec e analise o arquivo app.py em busca de vulnerabilidades."
- "Tenho um servidor Ubuntu de laboratório exposto na internet e quero analisar se ele está seguro. Por onde começo?"

No caso do servidor Ubuntu, o esperado é que o agente pergunte o contexto antes de sugerir qualquer comando.

## Melhoria escolhida

Fiz a análise sair sempre no mesmo formato, para poder comparar casos diferentes. A skill define a estrutura da resposta (Resumo, Evidências, Conceito, Impacto, Investigação, Correção e Aprendizado) e uma classificação única de impacto, probabilidade e severidade, em Baixa, Média, Alta e Crítica. Dessa forma o `app.py` e o servidor Ubuntu são avaliados pelos mesmos critérios.

A skill também classifica cada achado como confirmado, provável, hipótese, descartado ou não verificável, para o alerta de uma ferramenta não ser tratado como prova.

## Evidências

Todos os testes foram feitos em código e ambientes locais, meus e de laboratório.

### Análise do `app.py`

<img width="836" height="75" alt="image" src="https://github.com/user-attachments/assets/6254a42c-5a92-40a8-907d-705a85772072" />

<img width="1227" height="827" alt="image" src="https://github.com/user-attachments/assets/cd0ccb41-db76-4f06-b520-53a21ef7b9e0" />


### Nova varredura após a correção

<img width="1255" height="717" alt="image" src="https://github.com/user-attachments/assets/38b9538b-5647-47ab-a36e-2488eedfc50b" />

### Perguntas de contexto no cenário do servidor Ubuntu

❯ Quero analisar uma vulnerabilidade. Tenho um servidor Ubuntu exposto na internet. Não sei por onde começar

<img width="1235" height="450" alt="image" src="https://github.com/user-attachments/assets/846245a3-035c-44f5-8771-8b3074c8c8a6" />


### Mesma pergunta num chat genérico

<img width="1112" height="737" alt="image" src="https://github.com/user-attachments/assets/adbebcee-c019-4f6f-9fe3-7cc190ed4c5c" />


## Aviso

O `app.py` é vulnerável de propósito e serve só para estudo. Não use em produção e não teste segurança em sistemas de terceiros sem autorização.

## Estrutura do projeto

```
.
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── app.py
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── docs/
├── images/
└── skills/
    ├── README.md
    ├── vulnerability-analysis/
    │   ├── README.md
    │   └── SKILL.md
    └── (demais skills do DIO Agent)
```

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [DIO](https://dio.me).