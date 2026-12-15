# DIO Agent Security 🛡️

Especialização do **DIO Agent** voltada à cibersegurança, com foco em análise de vulnerabilidades, identificação de riscos e orientação para correções seguras.

O projeto tem como objetivo transformar o agente em um mentor de segurança da informação, ajudando estudantes a compreender vulnerabilidades e desenvolver o raciocínio utilizado por profissionais de segurança.

## 🎯 Objetivo do Projeto

Desenvolver uma especialização para o DIO Agent utilizando skills, arquivos de conhecimento e instruções de persona, sem necessidade de treinamento de um novo modelo.

A proposta é fazer com que o agente não apenas identifique possíveis falhas, mas também compreenda o cenário, avalie os riscos e explique como melhorar a segurança de um sistema.

## 🧠 Especialização Desenvolvida

A especialização principal é a **Vulnerability Analysis**, criada para orientar análises de vulnerabilidades utilizando uma abordagem defensiva e didática.

O agente segue um processo de análise que envolve:

1. Entendimento do cenário e do ambiente.
2. Coleta de informações relevantes.
3. Explicação da vulnerabilidade identificada.
4. Avaliação de impacto, probabilidade e severidade.
5. Apresentação de recomendações de correção.
6. Verificação do aprendizado do estudante.

Uma das principais características é incentivar o agente a fazer perguntas antes de recomendar qualquer ação, evitando suposições sobre o ambiente analisado.

## 📂 Estrutura do Projeto

Os principais arquivos criados e modificados são:

```text
dio-agent-security/
│
├── agent/
│   ├── knowledge/
│   │   └── security-basics.md
│   └── persona.md
│
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md

```

### Arquivos adicionados

- **skills/vulnerability-analysis/SKILL.md:** define as instruções, etapas e regras que o agente deve seguir durante uma análise de vulnerabilidades.
- **skills/vulnerability-analysis/README.md:** documenta o objetivo e o funcionamento da skill.
- **agent/knowledge/security-basics.md:** apresenta conceitos fundamentais de segurança da informação, como vulnerabilidade, ameaça, risco e a tríade CIA (Confidencialidade, Integridade e Disponibilidade).

### Arquivos modificados

- **agent/persona.md:** adiciona orientações para que o agente atue como um mentor de cibersegurança, utilizando uma abordagem investigativa, defensiva e didática.
- **AGENTS.md:** registra a nova skill na tabela de habilidades disponíveis, indicando quando deve ser utilizada.

## 🔍 Melhoria Implementada

A principal melhoria é a padronização do processo de análise de vulnerabilidades.

Em vez de apresentar somente uma resposta direta, o agente deve:

- Perguntar sobre o ambiente antes de iniciar uma investigação.
- Identificar possíveis vulnerabilidades.
- Explicar os riscos envolvidos.
- Classificar a severidade como baixa, média, alta ou crítica.
- Recomendar medidas de correção.
- Explicar o raciocínio por trás de cada recomendação.

Essa abordagem busca desenvolver o pensamento crítico e aproximar o aprendizado da prática profissional em segurança da informação.

## ⚙️ Tecnologias e Ferramentas

- DIO Agent
- Hermes Agent
- Visual Studio Code
- Git e GitHub

Converse com o agente e apresente um cenário de segurança para testar a especialização.

**Importante:** execute o Hermes dentro da pasta do projeto para que ele consiga localizar os arquivos de conhecimento, as skills e as instruções do agente.

## 🧪 Testes

Os testes da especialização podem envolver cenários controlados de laboratório, como:

- Análise de SQL Injection em uma aplicação de teste.
- Identificação de configurações inseguras.
- Avaliação de riscos em servidores de laboratório.
- Recomendações de boas práticas de segurança.

Os testes devem ser realizados somente em sistemas próprios ou ambientes com autorização.

## 📚 Aprendizados

Durante o desenvolvimento deste projeto, são trabalhados conceitos importantes:

- Criação e utilização de skills.
- Especialização de agentes por meio de arquivos Markdown.
- Fundamentos de segurança da informação.
- Análise de vulnerabilidades.
- Avaliação de riscos.
- Mentalidade defensiva em cibersegurança.

## 👩‍💻 Autora

Projeto desenvolvido como parte de um desafio prático da **Digital Innovation One (DIO)**.

---

**Segurança não é apenas identificar falhas, mas compreender os riscos e saber como preveni-los.** 🛡️
