# 🛡️ DIO Agent — GuardAI (Mentor de Cibersegurança)

> Especialização do **DIO Agent** para atuar como um mentor de cibersegurança, conduzindo análises de vulnerabilidades de forma estruturada, perguntando contexto antes de agir e orientando boas práticas defensivas.

---

## 🎯 Sobre a Especialização

O agente base da DIO foi especializado para atuar como um **analista e mentor de cibersegurança (GuardAI)**. Em vez de entregar respostas prontas ou comandos genéricos, ele:

1. **Entende o contexto** (faz perguntas objetivas antes de concluir, como exposição à internet vs. rede interna).
2. **Identifica e mapeia falhas** associando-as a padrões de mercado (**OWASP Top 10** e **CWE**).
3. **Classifica risco e impacto** considerando severidade e a **Tríade CIA** (Confidencialidade, Integridade e Disponibilidade).
4. **Orienta a remediação e o hardening** com foco estritamente defensivo e educacional.

### Arquivos criados e alterados

- **Skill (`skills/vulnerability-analysis/SKILL.md` e `skills/vulnerability-analysis/README.MD`):** roteiro passo a passo para auditoria de código, configurações de rede/infraestrutura e interpretação de saídas de ferramentas de segurança.
- **Base de conhecimento (`agent/knowledge/security-basic.md`):** conceitos fundamentais de vulnerabilidade, ameaça, risco, Tríade CIA e boas práticas defensivas.
- **Persona (`agent/persona.md`):** adição da seção `# Especialização em Segurança`, definindo a postura de mentor que questiona antes de responder.
- **Orquestração (`AGENTS.md`):** inclusão do arquivo `agent/knowledge/security-basic.md` na base de conhecimento e da skill `vulnerability-analysis` na tabela de skills.
- **Laboratório de teste (`agent/app.py`):** código de exemplo utilizado nos testes de identificação de SQL Injection e validação da correção com consulta parametrizada.

### Melhoria escolhida

Além da skill de análise de vulnerabilidades, a saída foi padronizada em etapas fixas (Triagem e Contexto → Identificação/Mapeamento OWASP & CWE → Classificação de Risco e Tríade CIA → Plano de Remediação e Hardening), permitindo comparar diferentes cenários com consistência.

---

## ▶️ Como rodar no Harness (Hermes)

1. Instale o harness desejado (ex.: [Hermes](https://hermes-agent.nousresearch.com/docs) ou [Google Antigravity](https://antigravity.google/docs)).
2. Abra o terminal **dentro da pasta raiz do projeto** (onde está o arquivo `AGENTS.md`).
3. Inicie o `hermes` na pasta do projeto para que ele carregue automaticamente `AGENTS.md`, `agent/persona.md`, `agent/knowledge/` e `skills/`.

---

## 📸 Evidências (Prints)

Os prints dos testes realizados estão disponíveis na pasta [`prints/`](prints/):

- [Criando Especialista em AppSec](prints/Criando%20Especialista%20em%20AppSec.png)
- [O Agent encontra e corrige a vulnerabilidade](prints/O%20Agent%20econtra%20e%20corrige%20a%20vulnerabilidade.png)
- [Correção e Validação](prints/Correção%20e%20Validação.png)
- [Analisando vulnerabilidade com o Agent](prints/Analisando%20vulnerabilidade%20com%20o%20Agent.png)
- [Analisando vulnerabilidade com o Agent (parte 2)](prints/Analisando%20vulnerabilidade%20com%20o%20Agent%20parte2.png)

---

# 🤖 DIO Agent (Documentação Base)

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
dio-agent-cybersec/
├── README.md                              Este guia
├── AGENTS.md                              Definição do agente e tabela de skills (lida pelo harness)
├── CLAUDE.md                              Atalho para o Claude Code
├── agent/
│   ├── app.py                             Código de laboratório usado nos testes de AppSec
│   ├── persona.md                         A personalidade, o tom e a especialização em segurança
│   └── knowledge/
│       ├── dio-platform.md                O que é a DIO
│       ├── learning-experiences.md        Experiências educacionais da DIO
│       └── security-basic.md              Conceitos base de cibersegurança e Tríade CIA
├── skills/
│   ├── README.md                          Guia de criação de skills
│   ├── ai-builder-path/                   Skill de trilha AI Builder
│   ├── explain-concept/                   Skill de explicação de conceitos
│   ├── portfolio-review/                  Skill de revisão de portfólio
│   ├── study-plan/                        Skill de plano de estudos
│   ├── unblock-challenge/                 Skill para desbloqueio de desafios
│   ├── vulnerability-analysis/            Skill de análise de vulnerabilidades (SKILL.md + README.MD)
│   └── web-search/                        Skill de busca na web
├── prints/                                Evidências dos testes e análises no Hermes
└── docs/
    ├── glossary.md                        Glossário de termos
    └── youcom-mcp.md                      Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
