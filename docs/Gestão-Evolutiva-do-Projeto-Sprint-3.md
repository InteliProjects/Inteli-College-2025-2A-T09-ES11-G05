# Gestão Evolutiva do Projeto Sprint 3

# Sumário

- [1. Organização da Sprint 3](#1-organização-da-sprint-3)
    - [1.1 Estruturação do Backlog](#11-estruturação-do-backlog)
    - [1.2 Épicos](#12-épicos)
    - [1.3 User Stories](#13-user-stories)
    - [1.4 Tasks](#14-tasks)
    - [1.5 Status Consolidado](#15-status-consolidado)
- [2. Métricas da Sprint 3](#2-métricas-da-sprint-3)
    - [2.1 Throughput](#21-throughput)
    - [2.2 Cycle Time](#22-cycle-time)
    - [2.3 Burndown Chart](#23-burndown-chart)
    - [2.4 Burnup Chart](#24-burnup-chart)
    - [2.5 Análise Consolidada](#25-análise-consolidada)
- [3. Planejamento da Sprint 4](#3-planejamento-da-sprint-4)
    - [3.1. Objetivos da Sprint 4](#31-objetivos-da-sprint-4)
    - [3.2. User Stories Selecionadas](#32-user-stories-selecionadas)
    - [3.3. Tasks Planejadas por Story](#33-tasks-planejadas-por-story)
    - [3.4. Critérios de Pronto (Definition of Done)](#34-critérios-de-pronto-definition-of-done)
    - [3.5. Distribuição da Carga de Trabalho entre os Membros](#35-distribuição-da-carga-de-trabalho-entre-os-membros)
- [4. Conformidade com os Critérios do Escritório de Projetos](#4-conformidade-com-os-critérios-do-escritório-de-projetos)
- [5. Políticas de Gestão de Configuração](#5-políticas-de-gestão-de-configuração)

# 1. Organização da Sprint 3

## 1.1 Estruturação do Backlog

Na Sprint 3, a equipe priorizou a construção técnica do Pipeline ETL, consolidando aprendizados das sprints anteriores e evoluindo tanto no desenvolvimento quanto na governança do projeto.
As principais diretrizes foram:

* **Implementação técnica acelerada**: migração das definições arquiteturais e de modelagem para execução prática.
* **Gestão evolutiva e governança**: manutenção da rastreabilidade e atualização contínua dos artefatos.
* **Qualidade e automação**: inclusão de testes (unitários e de integração) e práticas de CI/CD para assegurar confiabilidade e sustentabilidade.

O fluxo Kanban manteve as colunas: **Épicos → Sprint Backlog → Em Desenvolvimento → Aguardando Review → Em Review → Concluído**.
Essa estrutura garantiu transparência, rastreabilidade e visão clara do progresso.


## 1.2 Épicos

Os épicos da Sprint 3 foram definidos e priorizados com base em impacto, urgência e dependências técnicas.

| ID  | Épico / Feature                | Objetivo                                                                                     | Status       | Prioridade | Data-Alvo  | Justificativa                                                                       |
| --- | ------------------------------ | -------------------------------------------------------------------------------------------- | ------------ | ---------- | ---------- | ----------------------------------------------------------------------------------- |
| F01 | Pipeline ETL - versão 1        | Construir a primeira versão funcional do pipeline (extração, testes, CI/CD e monitoramento). | Concluído | Alta       | 12/09/2025 | Entrega central, essencial para viabilizar processamento e visualização de dados.   |
| F02 | Governança de Dados - versão 2 | Atualizar artefatos de governança corrigindo apontamentos da versão anterior.                | Concluído    | Alta       | 08/09/2025 | Garante conformidade com as diretrizes de qualidade e boas práticas institucionais. |
| F03 | Gestão Evolutiva - Parte 3     | Consolidar documentação da Sprint 3 e planejar a Sprint 4.                                   | Concluído    | Média      | 10/09/2025 | Transparência e alinhamento com escritório de projetos.                             |

![Épico: Pipeline ETL - versão 1](./images/épicoETLL.png)

![Épico: Governança de Dados do Projeto - versão 2](./images/épicoGOV.png)

![Épico: Gestão Evolutiva do Projeto - Parte 3](./images/ÉpicoSprin3.png)

## 1.3 User Stories

As US foram definidas com datas-alvo e critérios mensuráveis, garantindo clareza e rastreabilidade.

| User Story / Atividade                            | Critérios de Aceitação (mensuráveis)                                                                                | Data-Alvo  |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ---------- |
| **Definir arquitetura e design do pipeline**      | Diagramas UML (casos de uso, classes, componentes) entregues e revisados; Visões ISO geradas e aprovadas pelo time. | 09/09/2025 |
| **Garantir qualidade do código**                  | Boas práticas documentadas; >80% de cobertura de testes unitários; Testes de integração executados sem falhas.      | 11/09/2025 |
| **Automatizar CI/CD**                             | Pipeline GitHub Actions configurado; Build, testes e deploy executados automaticamente em cada PR.                  | 10/09/2025 |
| **Implementar extração e monitoramento de dados** | Dados extraídos do MinIO carregados no ClickHouse; Dashboard Grafana com métricas de execução disponível.           | 12/09/2025 |
| **Planejamento estratégico da sprint**            | Documento de planejamento da Sprint 4 revisado e aprovado em reunião.                                               | 10/09/2025 |
| **Manter governança de dados**                    | Correções de artefatos validadas pelo time e registradas em repositório oficial.                                    | 08/09/2025 |

## 1.4 Tasks

As tasks foram detalhadas com status, responsável, peso e rastreabilidade ao épico.

| Task                                                   | Épico Relacionado | Status    | Categoria | Responsável | Peso    | Data-Alvo |
| :----------------------------------------------------- | :---------------- | :-------- | :-------- | :---------- | :------ | :-------- |
| \[Pipeline ETL] Esteira CI/CD com Deploy               | F01               | Concluído | CODE      | Bianca      | SIZE\_G | 10/09     |
| \[Pipeline ETL] Métricas e Grafana                     | F01               | Concluído | CODE      | Raphaela    | SIZE\_P | 12/09     |
| \[Pipeline ETL] Transformação com ClickHouse           | F01               | Concluído | CODE      | Raphaela    | SIZE\_M | 09/09     |
| \[Pipeline ETL] Documentação de Arquitetura em Camadas | F01               | Concluído | DOC       | Thomas      | SIZE\_P | 09/09     |
| \[Governança] Correção de artefatos                    | F02               | Concluído | DOC       | Raphaela    | SIZE\_G | 08/09     |
| \[Gestão Evolutiva] Sumário Sprint 3                   | F03               | Concluído | DOC       | Theo        | SIZE\_G | 10/09     |
| \[Pipeline ETL] Boas práticas de código                | F01               | Em Dev    | DOC       | Theo        | SIZE\_P | 11/09     |
| \[Pipeline ETL] Testes unitários                       | F01               | Em Dev    | CODE      | Bruna       | SIZE\_G | 11/09     |
| \[Pipeline ETL] UML de classes                         | F01               | Em Dev    | DOC       | Joselito    | SIZE\_P | 09/09     |
| \[Pipeline ETL] 5 visões arquiteturais ISO             | F01               | Em Dev    | DOC       | Theo        | SIZE\_G | 09/09     |
| \[Gestão Evolutiva] Gestão da Sprint 3                 | F03               | Em Dev    | DOC       | Bianca      | SIZE\_G | 10/09     |
| \[Pipeline ETL] UML de casos de uso                    | F01               | Backlog   | DOC       | Bruna       | SIZE\_P | 12/09     |
| \[Gestão Evolutiva] Planejamento Sprint 4              | F03               | Backlog   | DOC       | Bruna       | SIZE\_G | 12/09     |

## 1.5 Status Consolidado da Sprint 3

* **Governança de Dados**: concluída com sucesso.
* **Modelagem e ETL**: em progresso, com parte crítica entregue (transformação + CI/CD), mas ainda pendente UML de casos de uso.
* **Dashboards**: implementados parcialmente; consolidação prevista para Sprint 4.
* **Documentação Evolutiva**: concluída e alinhada com PMO.

A Sprint 3 representou um avanço significativo na maturidade técnica do pipeline e consolidou a governança, ainda que alguns itens de backlog tenham sido reprogramados para a Sprint 4.

# 2. Métricas da Sprint 3

## 2.1 Throughput

O throughput da Sprint 3 foi acompanhado através da extensão Corrello com análise da quantidade de entregas e tipos de atividades:

* **Cards Velocity:** 8
* **Cards entregues dentro do prazo:** 8
* **Cards entregues fora do prazo:** 0
* **Total de cards concluídos:** 8
* **Distribuição por categoria:**

  * Documentação: 6
  * Testes: 2
  * Código: 0 (sem entregas novas nesta sprint)
* **Distribuição por tamanho:** 5 (SIZE G), 2 (SIZE M), 1 (SIZE P)

**Análise de Performance:**

* Houve **100% de pontualidade**, com todas as entregas dentro do prazo.
* A ênfase foi na **documentação e validação técnica**, em especial UMLs, práticas de código e testes automatizados.
* O volume total de entregas foi **menor do que na Sprint 2 (11 → 8)**, mas mais focado em **qualidade técnica**.

## 2.2 Cycle Time

O **Cycle Time** da Sprint 3 apresentou estabilidade, com boa previsibilidade dos tempos de execução.

**Resumo estatístico (tempo total em progresso):**

* 50% dos cards concluídos em até **7 dias**
* 85% dos cards concluídos em até **9 dias**
* 95% dos cards concluídos em até **9 dias**

**Tempo médio em cada fase do fluxo:**

* **Em Desenvolvimento:** 50% ≤ 4 dias, 95% ≤ 8 dias
* **Aguardando Review:** 50% ≤ 2 dias, 95% ≤ 5 dias
* **Em Review:** 100% concluídos em ≤ 1 dia

### Série diária reprodutível (01/09 a 14/09/2025)

| Data  | Cards em Desenvolvimento | Cards em Review | Cards Concluídos (acumulado) |
| ----- | ------------------------ | --------------- | ---------------------------- |
| 01/09 | 0                        | 0               | 0                            |
| 02/09 | 2                        | 0               | 0                            |
| 03/09 | 3                        | 0               | 0                            |
| 04/09 | 4                        | 0               | 0                            |
| 05/09 | 5                        | 0               | 0                            |
| 08/09 | 6                        | 1               | 1                            |
| 09/09 | 5                        | 2               | 2                            |
| 10/09 | 4                        | 2               | 4                            |
| 11/09 | 3                        | 1               | 6                            |
| 12/09 | 2                        | 0               | 7                            |
| 13/09 | 1                        | 0               | 8                            |
| 14/09 | 0                        | 0               | 8                            |

**Interpretação dos fatores:**

* A maior parte do tempo concentrou-se em **desenvolvimento (até 8 dias)** devido à complexidade das tasks de arquitetura e UML.
* O tempo em **review foi mínimo (1 dia)**, confirmando um processo de validação rápido.
* O tempo em **aguardando review** chegou a até 5 dias, o que sugere necessidade de maior paralelismo de revisores.

## 2.3 Burndown Chart

![Burndown](./images/buldown3.png)

O **Burndown da Sprint 3** mostrou um comportamento mais estável do que na Sprint 2:

* O escopo inicial foi mantido, sem inclusão significativa de novos cards durante a sprint.
* As entregas ocorreram de forma **mais distribuída** (entre 08/09 e 13/09), mas ainda com leve concentração no final.
* A linha de progresso real acompanhou de forma próxima a linha ideal, indicando bom planejamento.

## 2.4 Burnup Chart

![Burnup](./images/Burnup3.png)

O **Burnup Chart** da Sprint 3 reforça a análise do burndown:

* O escopo total permaneceu estável, refletindo um **planejamento bem controlado**.
* A linha de entregas concluídas subiu de forma incremental, embora com aceleração nos últimos 3 dias da sprint.
* O padrão de concentração no final ainda existe, mas menos intenso do que na Sprint 2.

## 2.5 Limites de WIP

Para a Sprint 3, foram definidos limites de WIP (Work In Progress) no quadro Kanban:

| Lista              | Limite WIP | Maior valor registrado | Observação                                                              |
| ------------------ | ---------- | ---------------------- | ----------------------------------------------------------------------- |
| Em Desenvolvimento | 5          | 6                      | Houve um estouro no dia 08/09, refletindo acúmulo de tarefas complexas. |
| Aguardando Review  | 3          | 2                      | Sempre dentro do limite, mas com espera de até 5 dias.                  |
| Em Review          | 2          | 2                      | Operou exatamente no limite em alguns momentos, mas sem gerar gargalo.  |

**Interpretação:**

* O **estouro de WIP em desenvolvimento** foi o principal fator que estendeu o cycle time total.
* O controle de WIP em review foi adequado, permitindo que essa etapa permanecesse ágil.

## 2.6 Análise Consolidada

**Pontos fortes:**

* 100% das entregas dentro do prazo.
* Revisão rápida (≤ 1 dia), sem gargalos.
* Escopo estável, sem mudanças disruptivas no backlog.
* Melhor equilíbrio de entregas em comparação à Sprint 2.

**Pontos de atenção:**

* Volume de entregas menor em relação à Sprint 2 (11 → 8).
* Concentração de esforços em desenvolvimento, com estouro do limite WIP.
* Necessidade de distribuir revisões para evitar acúmulo em “Aguardando Review”.

**Melhorias para a Sprint 4:**

1. **Manter a disciplina de WIP em desenvolvimento**, evitando estouros.
2. **Balancear a carga de revisores**, reduzindo tempo em “Aguardando Review”.
3. **Garantir configuração dos gráficos de Burnup e Burndown** desde o início da sprint.
4. Incentivar entregas **mais incrementais**, reduzindo concentração nos últimos dias.

# 3. Planejamento da Sprint 4

## 3.1 Objetivos da Sprint 4

A Sprint 4 tem como objetivos principais:

* Consolidar o **módulo ETL** em Python, aplicando arquitetura em camadas e orquestração por DAGs, garantindo modularidade, rastreabilidade e confiabilidade.
* Implementar **observabilidade**, com coleta de métricas, logs e traces, para assegurar monitoramento contínuo de desempenho e disponibilidade.
* Desenvolver e validar **reports em Power BI**, conectados diretamente aos cubos do Data Warehouse, com foco em usabilidade e integridade analítica.
* Reforçar a **gestão evolutiva do projeto**, atualizando backlog, métricas e políticas de configuração em conformidade com os critérios do Escritório de Projetos.


## 3.2 Backlog da Sprint 4

### Épicos e User Stories

| ID    | Épico              | User Story                                                                                                                             | Critérios de Aceitação                                                                             | Prioridade |
| ----- | ------------------ | -------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- | ---------- |
| US4.1 | ETL & Orquestração | Como engenheiro de dados, quero um módulo ETL modular em Python orquestrado por DAGs, para que a execução seja confiável e rastreável. | Código organizado em camadas; DAGs agendados; logs de execução disponíveis.                        | Alta       |
| US4.2 | Observabilidade    | Como operador, quero monitorar métricas e logs do pipeline, para diagnosticar falhas e otimizar desempenho.                            | Métricas expostas; visualização em Grafana; alertas configurados.                                  | Alta       |
| US4.3 | Reports Analíticos | Como analista, quero acessar dashboards conectados aos cubos de dados, para explorar indicadores e dimensões de negócio.               | Relatórios interativos publicados; filtros e drill-down funcionais; medidas DAX documentadas.      | Média      |
| US4.4 | Governança         | Como PO, quero manter o backlog atualizado e aplicar métricas da sprint, para garantir rastreabilidade e evolução do projeto.          | Backlog revisado em docs/; burndown e throughput apresentados; políticas de configuração seguidas. | Alta       |


## 3.3 Tasks Planejadas por User Story

### US4.1 – ETL & Orquestração

* Refatorar as camadas de **extração, transformação e carga**.
* Configurar orquestrador (Airflow, Prefect ou n8n).
* Criar DAGs de exemplo e agendamento automático.
* Documentar instalação e operação no repositório (`docs/etl_orquestracao.md`).

### US4.2 – Observabilidade

* Instrumentar o ETL com **Prometheus** ou **OpenTelemetry**.
* Configurar exportadores de métricas para coleta automatizada.
* Construir dashboards em Grafana com KPIs: latência, volume de dados, status das DAGs.
* Documentar painéis e métricas em `docs/observabilidade.md`.

### US4.3 – Reports Analíticos

* Conectar Power BI aos cubos analíticos do DW.
* Criar medidas DAX personalizadas e hierarquias.
* Elaborar **plano de tarefas de usabilidade** para validação (ex.: drill-down, filtros hierárquicos, segmentações cruzadas).
* Executar os testes e registrar evidências em `docs/solucao_dashboard.md`.

### US4.4 – Governança

* Revisar backlog com features, user stories e tasks.
* Calcular métricas da sprint: throughput, cycle time, burndown.
* Atualizar documento de gestão evolutiva (`docs/Gestao-Evolutiva-do-Projeto-Sprint-4.md`).
* Evidenciar políticas de configuração (commits, PRs revisados, tags de versão).


## 3.4 Definition of Done (DoD)

Para que uma entrega seja considerada concluída, ela deve atender aos seguintes critérios:

* Código **versionado no Git**, revisado via pull request e com mensagens padronizadas.
* Cobertura mínima de testes **≥ 70%**, incluindo testes unitários e de integração.
* Documentação técnica atualizada em `/docs` (ETL, orquestração, observabilidade, reports e gestão evolutiva).
* **Dashboards em Power BI** conectados corretamente aos cubos, validados em testes de usabilidade.
* **Métricas da sprint** registradas e interpretadas (throughput, cycle time, burndown).
* Conformidade com **políticas de configuração** (tags, releases, convenções de pastas).


## 3.5 Distribuição da Carga de Trabalho

Atribuição balanceada, considerando especializações:

* **ETL & Orquestração** → Engenheiros de dados (2 membros).
* **Observabilidade** → Engenheiros de dados + DevOps (2 membros).
* **Reports Analíticos** → Cientistas de dados + Analistas BI (1–2 membros).
* **Governança** → Product Owner + apoio de todos (1 membro dedicado à documentação).


## 3.6 Capacidade Estimada do Time

| Item                    | Valor |
| ----------------------- | ----- |
| Membros do time         | 6     |
| Dias úteis na sprint    | 10    |
| Horas/dia por membro    | 6h    |
| **Capacidade bruta**    | 360h  |
| **Fator de foco (70%)** | 250h  |

Além da estimativa em horas, foi utilizada a média histórica de throughput:

* Sprint 2: **11 cards concluídos**
* Sprint 3: **8 cards concluídos**
* Média: **9–10 cards**

**Capacidade estimada da Sprint 4:** \~250h de trabalho ou 9–10 cards entregues.


## 3.7 Sequenciamento e Dependências

O sequenciamento das entregas foi definido considerando dependências técnicas e de negócio:

1. **UML e Visões ISO/IEC 10746** → base para arquitetura e comunicação com stakeholders.
2. **ETL & Orquestração** → etapa crítica, pois garante o fluxo de dados que alimenta observabilidade e dashboards.
3. **Observabilidade** → depende do pipeline funcional para instrumentação.
4. **Reports em Power BI** → só podem ser validados com cubos populados pelo ETL.
5. **Governança (backlog, métricas, políticas de configuração)** → atividade contínua, consolidada ao final.


## 3.8 Integração com Critérios do Escritório de Projetos

Durante a Sprint 4, serão seguidos os seguintes critérios de governança:

* **Backlog revisado e priorizado** → atualizado em `docs/`.
* **Métricas da Sprint 4 coletadas e interpretadas** → throughput, cycle time e burndown documentados.
* **Gestão de Configuração aplicada** → Git como controle de versão, PRs revisados, uso de tags e convenções padronizadas.
* **Aderência a critérios de qualidade** → code review, documentação obrigatória, dashboards testados em usabilidade.

# 4. Conformidade com os Critérios do Escritório de Projetos

Para manter a conformidade com o Escritório de projetos, realizamos os seguintes itens já na sprint 1:

- Criação do `readme.md` do repositório, contendo integrantes, professores, visão geral do projeto, histórico de lançamento e licença. O mesmo será atualizado a cada sprint.
- Estruturação inicial das pastas presentes no repositório, seguindo sempre o modelo de ter uma pasta específica para documentação, imagens, etc. O mesmo será atualizado a cada sprint.

Itens que serão atualizados no futuro, ao decorrer do projeto:

- Explicação de cada um dos arquivos markdown presentes no repositório, de forma a facilitar a compreensão do parceiro ao receber o projeto.
- Explicação da estrutura de pastas quando a parte de programação estiver efetivamente iniciada.
- Explicação de como rodar o projeto, quando a parte de programação estiver efetivamente iniciada.
- Explicação de como rodar os testes, quando a parte de programação estiver efetivamente iniciada.

# 5. Políticas de Gestão de Configuração

Para versionarmos o projeto, tanto a parte de documentação quanto a futura parte de código, iremos utilizar o sistema de versionamento Git, uma vez que o mesmo é o mais utilizado e confiável no mercado. Em conjunto com o Git, vamos usar o GitHub. Dessa forma, utilizaremos as seguintes práticas:

* Criação de branchs com nomenclatura começando com `feature/`, `hotfix/`, `release/`, `bugfix/`, `refactor/`, `test/` e `docs/`
* Todos os commits devem conter uma mensagem descritiva e objetiva, também tendo a nomenclatura iniciada com `feat/`, `fix/`, `docs/`, `test/` etc.
* Para que um item seja aceito na `main`, o mesmo deve passar por um processo de review, onde deve ser aprovado por no mínimo 1 pessoa do grupo. 
* Antes de algum item ir para a `main`, ele precisa passar pela `develop`. 

Abaixo há uma imagem que evidencia o processo de branchs:

![Branchs](./images/branchs.png)


Abaixo há uma imagem que evidencia o processo de commits:

![Commits](./images/commits.png)


Outro ponto importante é que a cada final de sprint, quando os itens forem mergeados na `main`, criaremos uma release, a qual será nomeada com o pré-fixo `v` seguido do número da sprint.

Abaixo há uma imagem que evidencia o processo de release da sprint 1:

![Releases](./images/release.png)



> Chat Utilizado: [ChatGPT](https://chatgpt.com/)
