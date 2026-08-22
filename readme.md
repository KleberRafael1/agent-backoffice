# 🤖 Agent-Backoffice

### Sistema Multiagente de IA para Processos de Backoffice

O **Agent-Backoffice** é um sistema experimental de inteligência artificial baseado em uma arquitetura **multiagente**, desenvolvido para apoiar processos operacionais de backoffice por meio de agentes especializados.

O projeto utiliza o **Google ADK (Agent Development Kit)** e modelos Gemini para coordenar agentes responsáveis por coleta de informações, validação, análise, explicação de resultados, recomendações, acompanhamento de metas e gerenciamento de tarefas.

Além da camada de inteligência, o sistema possui integração real com o **Trello**, permitindo que o agente responsável pelo gerenciamento de tarefas consulte, crie e movimente atividades entre diferentes etapas de um quadro.

---

## 🎯 Objetivo

O objetivo do projeto é demonstrar como uma arquitetura multiagente pode dividir responsabilidades complexas em agentes especializados, coordenados por um agente principal.

Em vez de concentrar toda a lógica em um único agente, o sistema utiliza agentes com responsabilidades específicas:

* coleta de informações;
* normalização e validação;
* análise de dados;
* explicação dos resultados;
* geração de recomendações;
* acompanhamento de metas e indicadores;
* gerenciamento de tarefas.

A proposta é criar uma arquitetura organizada, rastreável e extensível para processos de backoffice.

---

## 🏗️ Arquitetura

O sistema possui um **Orchestrator**, responsável por receber a solicitação do usuário e delegar a demanda ao agente especializado adequado.

```text
                         ┌─────────────────────────┐
                         │   BACKOFFICE            │
                         │   ORCHESTRATOR          │
                         └────────────┬────────────┘
                                      │
          ┌───────────────────────────┼───────────────────────────┐
          │                           │                           │
          ▼                           ▼                           ▼
   ┌─────────────┐             ┌─────────────┐            ┌───────────────┐
   │    INTAKE   │             │ TASK MANAGER│            │ GOAL &        │
   │    AGENT    │             │    AGENT    │            │ PERFORMANCE   │
   └──────┬──────┘             └──────┬──────┘            └───────────────┘
          │                           │
          ▼                           ▼
   ┌──────────────┐              ┌─────────────┐
   │ NORMALIZATION│              │   TRELLO    │
   │ & VALIDATION │              │ INTEGRATION │
   └──────┬───────┘              └─────────────┘
          │
          ▼
   ┌─────────────┐
   │   ANALYSIS  │
   │    AGENT    │
   └──────┬──────┘
          │
     ┌────┴───────────────┐
     │                    │
     ▼                    ▼
┌──────────────┐    ┌──────────────┐
│EXPLAINABILITY│    │    ADVISOR   │
│    AGENT     │    │     AGENT    │
└──────────────┘    └──────────────┘
```

### Fluxo conceitual

```text
Usuário
   │
   ▼
Orchestrator
   │
   ├──► Task Manager ──► Trello
   │
   ├──► Goal & Performance
   │
   └──► Fluxo analítico
            │
            ▼
         Intake
            │
            ▼
   Normalization & Validation
            │
            ▼
         Analysis
            │
       ┌────┴────┐
       ▼         ▼
Explainability  Advisor
```

---

# 🧠 Agentes

## 1. Orchestrator Agent

Responsável pela coordenação geral do sistema.

### Responsabilidades

* interpretar a solicitação;
* identificar o agente especializado adequado;
* delegar tarefas;
* manter o contexto da interação;
* evitar execução direta de operações que pertencem aos agentes especializados.

---

## 2. Intake Agent

Responsável pela coleta e estruturação das informações fornecidas pelo usuário.

### Responsabilidades

* identificar informações necessárias;
* solicitar dados ausentes;
* evitar perguntas redundantes;
* identificar ambiguidades;
* estruturar os dados coletados;
* encaminhar informações completas para as próximas etapas.

---

## 3. Normalization & Validation Agent

Responsável pela preparação e validação dos dados.

### Responsabilidades

* validar campos obrigatórios;
* identificar valores inválidos;
* detectar inconsistências;
* normalizar formatos;
* padronizar datas, números e códigos;
* preservar os valores originais;
* sinalizar informações que precisam de correção.

Exemplo:

```text
15/08/2026
      ↓
2026-08-15
```

---

## 4. Analysis Agent

Responsável pela análise dos dados previamente validados.

### Responsabilidades

* realizar cálculos;
* comparar valores;
* identificar divergências;
* gerar métricas;
* identificar padrões;
* detectar anomalias;
* classificar ocorrências;
* apresentar evidências utilizadas na análise.

O agente deve diferenciar claramente:

* fatos;
* cálculos;
* hipóteses;
* conclusões.

---

## 5. Explainability Agent

Responsável por transformar resultados técnicos em explicações compreensíveis.

### Responsabilidades

* explicar resultados;
* apresentar indicadores;
* destacar divergências;
* contextualizar termos técnicos;
* apresentar evidências;
* comunicar incertezas;
* adaptar a linguagem ao contexto do usuário.

O agente não refaz a análise nem altera os resultados produzidos pelo Analysis Agent.

---

## 6. Advisor Agent

Responsável por transformar resultados analíticos em recomendações práticas.

### Responsabilidades

* sugerir ações;
* priorizar recomendações;
* avaliar impacto;
* considerar esforço e urgência;
* apresentar evidências;
* identificar necessidade de aprovação humana.

O Advisor **não executa as recomendações**.

---

## 7. Goal & Performance Agent

Responsável pelo acompanhamento de metas e indicadores.

### Responsabilidades

* criar estruturas de metas;
* definir indicadores;
* registrar baseline;
* acompanhar valores atuais;
* calcular progresso quando aplicável;
* identificar metas atingidas;
* identificar metas em andamento;
* identificar riscos;
* analisar tendências quando houver histórico suficiente.

Exemplo de cálculo para uma meta em que menor é melhor:

```text
Baseline = 20
Atual    = 10
Meta     = 5

Progresso = (20 - 10) / (20 - 5)

Progresso = 66,7%
```

---

# 📋 Task Manager Agent

O Task Manager possui uma responsabilidade diferente dos agentes analíticos.

Ele é responsável pelo gerenciamento operacional de tarefas e possui integração com o **Trello**.

### Operações validadas

* listar tarefas;
* consultar tarefas por status;
* criar tarefas;
* identificar o quadro;
* identificar listas;
* movimentar tarefas entre listas.

### Fluxo validado

```text
Task Manager Agent
        │
        ▼
      Trello
        │
        ├── A fazer
        ├── Em andamento
        └── Concluído
```

A integração foi testada com sucesso utilizando uma tarefa real no quadro do Trello.

---

# 🛠️ Tecnologias

* **Python**
* **Google ADK**
* **Gemini API**
* **Trello API**
* **python-dotenv**
* **Git**
* **GitHub**

A arquitetura foi desenvolvida com foco em separação de responsabilidades entre agentes.

---

# 📁 Estrutura do Projeto

```text
Agent-Backoffice/
│
├── agentCoder/
│   ├── .env.exemplo
│   ├── __init__.py
│   └── agent.py
│
├── agents/
│   │
│   ├── 00.orchestrator-agent.md
│   ├── 01.instake-agent.md
│   ├── 02.normalization-validation-agent.md
│   ├── 03.analysis-agent.md
│   ├── 04.explainability-agent.md
│   ├── 05.adivisor-agent.md
│   ├── 06.goal-performance-agent.md
│   │
│   └── backoffice_agents/
│       │
│       ├── advisor/
│       ├── agenttaskmanager/
│       ├── analysis/
│       ├── explainability/
│       ├── goal_performance/
│       ├── intake/
│       ├── normalization_validation/
│       ├── orchestrator/
│       │
│       ├── agent.py
│       ├── readme.md
│       └── requirements.txt
│
├── .gitignore
└── readme.md
```

---

# ⚙️ Configuração

## 1. Clonar o projeto

```bash
git clone https://github.com/KleberRafael1/Agent-Backoffice.git
cd Agent-Backoffice
```

## 2. Criar ambiente virtual

```powershell
python -m venv .venv
```

Ativação no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

## 3. Instalar dependências

```powershell
pip install -r .\agents\backoffice_agents\requirements.txt
```

---

# 🔐 Variáveis de ambiente

O projeto utiliza variáveis de ambiente para armazenar credenciais.

Crie um arquivo:

```text
agents/backoffice_agents/agenttaskmanager/.env
```

A estrutura esperada é:

```env
GOOGLE_GENAI_USE_VERTEXAI=0
GOOGLE_API_KEY=sua-chave-do-google
TRELLO_API_KEY=sua-chave-do-trello
TRELLO_API_SECRET=seu-segredo-do-trello
TRELLO_TOKEN=seu-token-do-trello
```

**Nunca publique o arquivo `.env` real.**

O projeto possui arquivos `.env.exemplo` para orientar a configuração.

O `.gitignore` foi configurado para impedir o versionamento das credenciais.

---

# 🚀 Executando o projeto

Com o ambiente virtual ativado:

```powershell
python -m google.adk.cli web .\agents\backoffice_agents\orchestrator
```

O ADK disponibiliza a interface web localmente em:

```text
http://127.0.0.1:8000
```

No Windows, o ADK pode desabilitar automaticamente o `--reload` devido às limitações relacionadas à execução de subprocessos.

---

# 🧪 Testes e validação

Durante o desenvolvimento foram realizados testes individuais e de integração.

### Agentes validados

```text
intake_agent                    ✅
normalization_validation_agent  ✅
analysis_agent                  ✅
explainability_agent            ✅
advisor_agent                   ✅
goal_performance_agent          ✅
task_manager_agent              ✅
```

### Orchestrator

O carregamento do Orchestrator confirmou os sete agentes especializados:

```text
backoffice_orchestrator

Agentes: 7

[
    'intake_agent',
    'normalization_validation_agent',
    'analysis_agent',
    'explainability_agent',
    'advisor_agent',
    'goal_performance_agent',
    'task_manager_agent'
]
```

### Trello

A integração foi validada com sucesso:

```text
Conexão OK

Board encontrado: Dio

Listas:
- A fazer
- Em andamento
- Concluído
```

Também foram validadas operações de:

* criação de tarefa;
* listagem;
* filtragem por status;
* movimentação entre listas.

---

# 📊 Exemplo de acompanhamento de meta

O Goal & Performance Agent foi testado com uma meta de redução de pedidos atrasados.

```text
Indicador: Pedidos atrasados

Baseline: 20
Atual: 14
Meta: 5
Deadline: 30/09/2026
```

Resultado:

```text
Progresso: 40,0%
```

O agente também foi instruído a não classificar uma meta como `on_track` ou `at_risk` sem dados históricos suficientes para justificar a conclusão.

---

# 🔒 Segurança e princípios de projeto

Os agentes foram desenvolvidos seguindo algumas regras fundamentais:

* não inventar dados;
* não inventar resultados;
* preservar informações fornecidas;
* diferenciar fatos de hipóteses;
* evitar alterações silenciosas;
* separar análise de recomendação;
* separar recomendação de execução;
* exigir aprovação quando aplicável;
* não expor credenciais;
* não executar ações externas sem autorização.

A separação de responsabilidades é uma das principais características da arquitetura.

---

# ⚠️ Limitações atuais

O projeto utiliza a API do Gemini em ambiente de desenvolvimento.

Durante os testes, a conta utilizada atingiu a cota disponível do **Free Tier**, ocasionando respostas `429 RESOURCE_EXHAUSTED`.

Essa limitação é relacionada à disponibilidade/quota da API e **não representa uma falha na arquitetura dos agentes**.

Além disso, testes ponta a ponta dependem da disponibilidade do modelo e das cotas da API utilizadas.

---

# 🔮 Próximos passos

Possíveis evoluções do projeto:

* persistência de histórico de análises;
* memória de longo prazo;
* autenticação de usuários;
* observabilidade dos agentes;
* logging estruturado;
* métricas de desempenho;
* novos agentes especializados;
* integração com outros sistemas de backoffice;
* execução de workflows mais complexos;
* mecanismos de aprovação humana;
* testes automatizados;
* implantação em ambiente cloud.

---

# 📌 Status do Projeto

**MVP funcional — implementação concluída.**

### Implementado

* ✅ Arquitetura multiagente
* ✅ Orchestrator
* ✅ 7 agentes especializados
* ✅ Integração com Trello
* ✅ Gerenciamento de tarefas
* ✅ Análise de metas e indicadores
* ✅ Validação individual dos agentes
* ✅ Delegação entre agentes
* ✅ Proteção de credenciais
* ✅ Versionamento Git

### Observação

A execução depende da disponibilidade e das cotas da API Gemini configurada no ambiente.

---

# 👨‍💻 Autor

**Kleber Rafael**

Analista Fiscal Tech | Analista de Sistemas | Inteligência Tributária com Dados e IA

Profissional com experiência na integração entre **processos fiscais, tecnologia, automação, dados e inteligência artificial**.

---

## 📄 Licença

Este projeto foi desenvolvido para fins de estudo, experimentação e portfólio profissional.

---

⭐ Se este projeto foi útil ou interessante, considere deixar uma estrela no repositório.
