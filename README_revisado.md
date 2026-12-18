# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/analise_vulnerabilidades/SKILL.md) | Ensina a identificar vulnerabilidades, avaliar riscos e recomendar correções defensivas | "Analise a segurança deste código e explique os riscos." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           Base de conhecimento do agente
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── base-segurança.md
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀


---

## 🔐 Especialização: análise de vulnerabilidades

Este repositório contém uma especialização do DIO Agent voltada ao aprendizado de análise de vulnerabilidades e segurança defensiva. A proposta é atuar como mentor: compreender o contexto antes de analisar, explicar as falhas encontradas, avaliar os riscos e orientar correções.

### O que foi adicionado

- `skills/analise_vulnerabilidades/SKILL.md`: define quando a especialização deve ser acionada e o fluxo de análise, incluindo contexto, explicação técnica, avaliação de risco, investigação e recomendações defensivas.
- `skills/analise_vulnerabilidades/README.md`: apresenta o objetivo e o fluxo da skill.
- `agent/knowledge/base-segurança.md`: reúne fundamentos sobre vulnerabilidades, ameaças, riscos, princípios de confidencialidade, integridade e disponibilidade, além de boas práticas.
- `agent/persona.md`: incorpora a especialização em segurança à identidade e à postura de mentoria do agente.
- `AGENTS.md`: registra a nova skill para que o agente saiba quando consultá-la.

### Demonstração realizada

A especialização foi utilizada em uma análise estática de uma aplicação Python com SQLite, em um laboratório local. O agente identificou uma possível injeção SQL causada pela interpolação de entradas do usuário na consulta, explicou o impacto sobre a autenticação e recomendou o uso de consultas parametrizadas.

A análise também diferenciou a fraqueza técnica **CWE-89 (SQL Injection)** da técnica **MITRE ATT&CK T1190 (Exploit Public-Facing Application)**, cuja pertinência depende de a aplicação estar exposta e acessível a um adversário.

Após a alteração da consulta para utilizar parâmetros separados, uma nova análise reconheceu que a causa da injeção SQL havia sido removida no trecho revisado. O agente também apontou riscos residuais que dependem de outras partes da aplicação, como o armazenamento de senhas e o gerenciamento de sessão.

### Melhoria implementada

A skill passou a exigir um formato padronizado para os relatórios de vulnerabilidade, com:

- identificação técnica e localização da falha;
- impacto, probabilidade e severidade, acompanhados de justificativa;
- evidências e limitações da análise;
- recomendações e formas de validação;
- priorização das vulnerabilidades.

O agente também foi orientado a distinguir vulnerabilidades confirmadas de hipóteses e a não inventar classificações quando faltarem informações.

### Como executar

1. Abra a pasta raiz deste repositório no harness escolhido, como o Hermes.
2. Inicie o harness conforme a documentação oficial correspondente.
3. Solicite uma análise de segurança e informe o código ou caminho, o objetivo da análise e se o ambiente é de estudo, teste ou produção.
4. Para obter uma análise mais precisa, forneça o contexto e os arquivos relevantes.

Use a especialização somente em códigos, sistemas e ambientes próprios ou para os quais você tenha autorização. Os testes descritos neste projeto foram realizados em ambiente local de laboratório.

> **Observação:** a análise estática de um trecho de código não comprova a segurança de toda a aplicação. As conclusões devem considerar o escopo inspecionado e os testes efetivamente executados.

