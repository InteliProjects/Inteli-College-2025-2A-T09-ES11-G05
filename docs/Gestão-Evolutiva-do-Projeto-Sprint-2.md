# Gestão Evolutiva do Projeto Sprint 2

# Sumário

- [1. Organização da Sprint 2](#1-organização-da-sprint-2)
    - [1.1 Estruturação do Backlog](#11-estruturação-do-backlog)
    - [1.2 Épicos](#12-épicos)
    - [1.3 User Stories](#13-user-stories)
    - [1.4 Tasks](#14-tasks)
    - [1.5 Status Consolidado](#15-status-consolidado)
- [2. Métricas da Sprint 2](#2-métricas-da-sprint-2)
    - [2.1 Throughput](#21-throughput)
    - [2.2 Cycle Time](#22-cycle-time)
    - [2.3 Burndown Chart](#23-burndown-chart)
    - [2.4 Burnup Chart](#24-burnup-chart)
    - [2.5 Análise Consolidada](#25-análise-consolidada)
- [3. Planejamento da Sprint 3](#3-planejamento-da-sprint-3)
    - [3.1. Objetivos da Sprint 3](#31-objetivos-da-sprint-3)
    - [3.2. User Stories Selecionadas](#32-user-stories-selecionadas)
    - [3.3. Tasks Planejadas por Story](#33-tasks-planejadas-por-story)
    - [3.4. Critérios de Pronto (Definition of Done)](#34-critérios-de-pronto-definition-of-done)
    - [3.5. Distribuição da Carga de Trabalho entre os Membros](#35-distribuição-da-carga-de-trabalho-entre-os-membros)
- [4. Conformidade com os Critérios do Escritório de Projetos](#4-conformidade-com-os-critérios-do-escritório-de-projetos)
- [5. Políticas de Gestão de Configuração](#5-políticas-de-gestão-de-configuração)

# 1. Organização da Sprint 2

## 1.1 Estruturação do Backlog

Durante a Sprint 2, o backlog do projeto foi refinado com base nas lições aprendidas da Sprint 1 e no feedback do grupo avaliador, as quais foram:
* Precisamos nos organizar melhor para começar as tasks na primeira semana da sprint;
* Manter o processo de planning e distribuição de esforços nas tarefas;
* Continuar seguindo fielmente os artefatos solicitados na Adalove. 


Dessa forma, o quadro do Trello foi estruturado em colunas representando o fluxo de trabalho: **Sprint Backlog → Em Desenvolvimento → Aguardando Review → Em Review → Concluído**, além da coluna **Épicos**, que consolida os objetivos de alto nível do projeto.

Essa organização visual permitiu identificar de forma imediata o status de cada atividade e reforçar a rastreabilidade entre épicos, user stories e tasks. Diferente da Sprint 1, foram incorporados **critérios de aceitação explícitos** em diversas user stories e checklists, permitindo validar entregas de forma mais objetiva. Também foi estabelecida a padronização de **labels de prioridade** (alta, média e baixa), para justificar a ordem de execução das tasks.

## 1.2 Épicos

Os épicos foram atualizados e organizados em uma lista própria, de forma a garantir clareza e rastreabilidade. Abaixo estão os principais épicos que direcionaram as entregas da Sprint 2:

| ID  | Épico / Feature                                   | Objetivo                                                               | Status       | Prioridade | Justificativa                                                                  |
| --- | ------------------------------------------------- | ---------------------------------------------------------------------- | ------------ | ---------- | ------------------------------------------------------------------------------ |
| F01 | Contextualização e Especificação de Requisitos v2 | Consolidar requisitos funcionais e não funcionais com base em feedback | Concluído    | Alta       | Essencial para orientar demais entregas e evitar divergência com stakeholders  |
| F02 | Governança de Dados do Projeto v2                 | Detalhar políticas de qualidade, ciclo de vida, segurança e compliance | Concluído    | Alta       | Necessário para garantir alinhamento a boas práticas e à LGPD                  |
| F03 | Gestão Evolutiva do Projeto – Sprint 2            | Registrar evolução da sprint e planejar sprint seguinte                | Concluído    | Alta       | Requisito do Escritório de Projetos, garante transparência e visibilidade      |
| F04 | Gestão Evolutiva do Projeto – Sprint 3            | Antecipar diretrizes e escopo técnico da próxima sprint                | Em andamento | Média      | Permite preparar o time para maior complexidade técnica (ETL, observabilidade) |
| F05 | Modelagem Dimensional do Data Warehouse v2        | Refinar tabelas de fato e dimensão com granularidade definida          | Em andamento | Alta       | Base técnica para implementação do módulo ETL                                  |
| F06 | Especificação de Dashboards em Power BI v2        | Refinar visão analítica, KPIs e relatórios de negócio                  | Em andamento | Média      | Antecipar feedback dos stakeholders e validar hipóteses analíticas             |

![Quadro Trello](./images/tasks_list.png)

![Épico: Modelagem Dimensional do Data Warehouse - versão 2](./images/warehouse.png)

![Épico: Contextualização e Especificação de Requisitos do Projeto - versão 2](./images/requisitos_projeto.png)

![Épico: Especificação dos Dashboards em Power BI - versão 2](./images/dash_powerbi_especificacao.png)

![Épico: Governança de Dados do Projeto - versão 2](./images/governanca_de_dados.png)

![Épico: Gestão Evolutiva do Projeto - versão 2](./images/gestao_evolutiva.png)

## 1.3 User Stories

Na Sprint 2, cada user story foi refinada com critérios de aceitação e vinculada aos épicos correspondentes. Esse refinamento tornou possível validar entregas de forma rastreável e transparente.

Exemplo:
**User Story:**
*Como analista de dados, quero revisar as tabelas de fato e dimensões para garantir consistência e rastreabilidade das análises.*

**Critérios de Aceitação:**

* Todas as dimensões devem ter atributos e hierarquias documentadas.
* A granularidade das tabelas de fato deve estar clara e validada.
* Deve haver link direto com requisitos funcionais revisados.

Tabela de user stories observadas na Sprint 2:

| User Story / Atividade                                | Critérios de Aceitação (resumidos)                             | Status             | Responsável    |
| ----------------------------------------------------- | -------------------------------------------------------------- | ------------------ | -------------- |
| Criar dashboard com tabela estabelecida               | Dashboard criado, validado com requisitos de governança        | Backlog            | \[Responsável] |
| Validação do cubo (Modelagem)                         | Cubo validado, granularidade consistente                       | Em desenvolvimento | \[Responsável] |
| Implementar script de ETL                             | Script executando extração e transformação básica              | Em desenvolvimento | \[Responsável] |
| Atualizar documentação da Dimensão de Fato            | Documento atualizado com campos, chaves e métricas             | Aguardando Review  | \[Responsável] |
| Revisão dos Requisitos Funcionais                     | Requisitos revistos e aceitos pelo time                        | Em Review          | \[Responsável] |
| Políticas de Qualidade de Dados                       | Atributos definidos (acurácia, consistência, completude, etc.) | Concluído          | \[Responsável] |
| Ciclo de Vida dos Dados                               | Modelagem do ciclo com ingestão, uso e descarte                | Concluído          | \[Responsável] |
| Segurança e Acesso aos Dados                          | Perfis de acesso definidos; criptografia e logs implementados  | Concluído          | \[Responsável] |
| Avaliação de Maturidade em Governança (parcial/final) | Diagnóstico feito com base em modelo de referência             | Concluído          | \[Responsável] |

## 1.4 Tasks

As tasks detalham as entregas associadas às user stories e foram movimentadas ao longo da sprint pelas colunas do quadro. Diferente da Sprint 1, na Sprint 2 foram adicionadas **estimativas de esforço** e **responsáveis definidos**, o que facilitou acompanhar a capacidade do time.

| Task                                       | Descrição Resumida                                               | User Story Relacionada                  | Status             | Estimativa | 
| ------------------------------------------ | ---------------------------------------------------------------- | --------------------------------------- | ------------------ | ---------- | 
| Revisar RFs e RNFs                         | Atualizar requisitos e inserir critérios de aceitação            | Revisão dos Requisitos Funcionais       | Em Review          | 5 pts      | 
| Refinar tabelas de fato                    | Ajustar granularidade e medidas                                  | Validação do Cubo                       | Em desenvolvimento | 8 pts      | 
| Estruturar tabelas de dimensão             | Incluir atributos e hierarquias                                  | Validação do Cubo                       | Em desenvolvimento | 5 pts      | 
| Script de ETL                              | Implementar rotina inicial de extração e transformação           | Implementar script de ETL               | Em desenvolvimento | 8 pts      | 
| Corrigir apontamentos de revisão           | Ajustes corretivos de atividades já avaliadas                    | Corrigir Rans                           | Em desenvolvimento | 3 pts      | 
| Documentação de dashboards                 | Especificar visões, KPIs e prints                                | Criar dashboard com tabela estabelecida | Backlog            | 5 pts      | 
| Documentar políticas de qualidade de dados | Criar seção no arquivo de Governança com atributos e indicadores | Governança – Qualidade de Dados         | Concluído          | 5 pts      | 
| Documentar ciclo de vida dos dados         | Esquematizar ingestão → uso → arquivamento → descarte            | Governança – Ciclo de Vida              | Concluído          | 5 pts      | 
| Documentar segurança e acessos             | Definir perfis e controles técnicos                              | Governança – Segurança                  | Concluído          | 5 pts      | 
| Avaliação de maturidade                    | Diagnosticar nível de governança segundo framework               | Governança – Avaliação de Maturidade    | Concluído          | 8 pts      |

## 1.5 Status Consolidado

O andamento da Sprint 2 pode ser resumido da seguinte forma:

* **Governança de Dados:** concluída com sucesso em todas as frentes (qualidade, ciclo de vida, segurança e maturidade).
* **Modelagem e ETL:** em progresso; tarefas mais complexas (script de ETL e refino de tabelas) permaneceram em desenvolvimento, revelando dependência técnica.
* **Dashboards:** parcialmente desenvolvidos; ainda em backlog e aguardando maior prioridade na Sprint 3.
* **Documentação Evolutiva:** concluída para Sprint 2 e parcialmente antecipada para Sprint 3.

Essa distribuição mostrou **maior maturidade na documentação e governança** e **maior complexidade técnica na modelagem e ETL**, demandando atenção no planejamento da Sprint 3.

# 2. Métricas da Sprint 2

## 2.1 Throughput

O throughput da Sprint 2 foi acompanhado através da extensão **Corrello**, que permite visualizar de forma clara o desempenho da equipe ao longo do ciclo.

* **Cards Velocity:** 11
* **Cards entregues dentro do prazo:** 10
* **Cards entregues fora do prazo:** 1
* **Total de cards concluídos:** 11
* **Cards de documentação:** 19
* **Cards de código:** 3
* **Tamanho total de tarefas:** 22

Ao comparar com a Sprint 1, percebe-se uma redução na velocidade (de 16 para 11 cards concluídos). No entanto, a equipe manteve consistência no fluxo de entregas, com apenas 1 atraso, o que representa **\~91% de entregas no prazo**.

**Análise de Performance:**

* O throughput da Sprint 2 não foi perfeito como o da Sprint 1, mas mostra evolução na diversificação do trabalho, incluindo mais tarefas de documentação (19 cards).
* A presença de 3 cards de código representa uma ampliação no escopo técnico da equipe, que até então estava mais focada em governança e documentação.
* O único atraso registrado serve como ponto de atenção para o planejamento da Sprint 3, especialmente em relação à estimativa de esforço.

![Acompanhamento](./images/throughtput.jpg)

## 2.2 Cycle Time

O **Cycle Time** da Sprint 2 foi monitorado em detalhes, considerando o tempo desde a criação até a conclusão dos cards.

**Tempo total em progresso:**

* 50% dos cards concluídos em até **9 dias**
* 85% dos cards concluídos em até **9 dias**
* 95% dos cards concluídos em até **9 dias**

**Tempo médio em cada fase do fluxo:**

* **Em Desenvolvimento:** 50% em até 2 dias, 95% em até 6 dias
* **Aguardando Review:** extremamente ágil, todos os percentis entre 1 e 2 dias
* **Em Review:** o maior gargalo, com 50% em até 6 dias e 95% em até 7 dias

Esse comportamento evidencia que, apesar de a equipe conseguir desenvolver rapidamente os itens, o tempo em **revisão técnica e validação** representou o principal ponto de lentidão.

![Ciclo de tempo](./images/cycle_time.jpg)
![Ciclo de tempo](./images/cycle_time2.jpg)


## 2.3 Burndown Chart

![Burndown](./images/burndown.png)

O gráfico de **Burndown** da Sprint 2 mostra que o progresso real (linha azul sólida) não acompanhou de perto a linha ideal (linha tracejada).

* Nos primeiros dias, houve aumento do trabalho em aberto, indicando que novos itens foram adicionados ao backlog da sprint após o planejamento inicial.
* Entre os dias 21 e 22, o volume de tarefas aumentou de forma significativa, estabilizando-se em torno de 18 cards pendentes.
* A partir do dia 25, a curva se manteve praticamente estável, com pequenas reduções, sugerindo que as entregas foram concentradas no final da sprint.

Diferente da Sprint 1, em que o burndown mostrou ritmo acelerado na metade do ciclo, a Sprint 2 apresentou oscilações e estabilidade em excesso, indicando a necessidade de melhorar o fluxo contínuo de entregas.

## 2.4 Burnup Chart

![Burndown](./images/burnup.png)

O **Burnup Chart** da Sprint 2 reforça a análise anterior.

* A linha amarela (escopo total) permaneceu praticamente estável, com leve crescimento.
* A linha azul (entregas concluídas) mostra progresso lento nos primeiros dias, acelerando apenas no final da sprint.

Esse padrão sugere que a equipe priorizou grandes blocos de trabalho que foram concluídos juntos, em vez de manter entregas incrementais ao longo do período.


## 2.5 Análise Consolidada

* **Pontos fortes:**

  * Aumento da diversidade de tarefas (incluindo código e documentação).
  * Consistência no throughput, com apenas 1 atraso.
  * Revisão rápida na fase “Aguardando Review”, mostrando eficiência na validação inicial.

* **Pontos de atenção:**

  * Tempo excessivo na fase “Em Review” (até 7 dias).
  * Burndown irregular, com entregas concentradas no final da sprint.
  * Redução da velocidade em relação à Sprint 1 (de 16 para 11 cards).

* **Recomendações para a Sprint 3:**

  1. Distribuir melhor as entregas ao longo da sprint, reduzindo concentração no fim.
  2. Reduzir o tempo em “Em Review” com revisões mais rápidas e paralelas.
  3. Refinar estimativas de esforço para evitar novos atrasos.

# 3. Planejamento da Sprint 3

## 3.1. Objetivos da Sprint 3

Nesta seção, são apresentados os objetivos da Sprint 3. Para facilitar a organização, criamos uma coluna de Épicos no Trello, que agrupa as funcionalidades de alto nível contempladas nesta sprint. Os épicos refletem três grandes frentes: desenvolvimento técnico do pipeline ETL, evolução das práticas de governança de dados e acompanhamento da gestão ágil do projeto.

* **Épico F06 — Pipeline ETL – versão 1**: implementação de pipeline robusta em Python com CI/CD, testes e boas práticas de desenvolvimento.
* **Épico F07 — Governança de Dados – versão 2**: definição da estrutura organizacional, políticas de qualidade, metadados, classificação, segurança e ciclo de vida dos dados.
* **Épico F08 — Gestão Evolutiva do Projeto**: acompanhamento das métricas da sprint 3 (throughput, cycle time e burndown) e planejamento da sprint 4.

**Link do Trello:**: https://trello.com/b/wpCszV50/sprint-3

<div align="center">

**Imagem do Épico Pipeline ETL – versão 1**  

![Épico Pipeline ETL](./images/épicoETL.png)

</div>

<div align="center">

**Imagem do Épico Governança de Dados – versão 2**  

![Épico Governança de Dados](./images/épicoGovernança.png)

</div>

<div align="center">

**Imagem do Épico Gestão Evolutiva do Projeto**  

![Épico Gestão Evolutiva](./images/épicoGestão.png)

</div>


## 3.2. User Stories Selecionadas

As user stories desta sprint foram derivadas diretamente dos épicos priorizados. Cada história descreve, sob a ótica do usuário, o valor que será entregue e a necessidade que será atendida. Essa abordagem garante que as funcionalidades sejam desenvolvidas com foco em resultados práticos e alinhados aos objetivos do projeto.

| Nome do Card                                                             | User Story                                                                                                                                                                                           |
| ------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **\[Pipeline ETL] 1. Módulo de Processamento e Integração – ETL**        | Como membro da equipe, quero implementar um módulo de ETL em Python que extraia, transforme e carregue dados, para garantir integração automatizada, segura e escalável com o Data Warehouse. |
| **\[Pipeline ETL] 2. Pipeline de Deploy com Observabilidade**            | Como membro da equipe, quero um pipeline de CI/CD com observabilidade integrada, para detectar falhas rapidamente e garantir eficiência no fluxo de deploy.                                     |
| **\[Pipeline ETL] 3. Testagem com Framework de Testes**                  | Como membro da equipe, quero automatizar testes (unitários, integração e sistema) do ETL, para garantir confiabilidade e qualidade contínua do sistema.                                                |
| **\[Pipeline ETL] 4. Utilização de Framework em Arquitetura em Camadas** | Como membro da equipe, quero estruturar o módulo ETL em arquitetura em camadas (domínio, dados, aplicação), para manter o código manutenível, escalável e organizado.                               |
| **\[Pipeline ETL] 5. Melhores Práticas de Código**                       | Como membro da equipe, quero que o código siga padrões de qualidade (PEP8, lint, revisão), para garantir escalabilidade, manutenção futura e legibilidade.                                          |
| **\[Governança] 1. Estrutura Organizacional da Governança de Dados**     | Como membro da equipe, quero mapear papéis e responsabilidades (Owner, Steward, Custodian), para assegurar clareza no ciclo de governança de dados.                                               |
| **\[Governança] 2. Política de Qualidade de Dados**                      | Como membro da equipe, quero definir atributos, metas e indicadores de qualidade de dados, para garantir confiabilidade e consistência da informação.                                                |
| **\[Governança] 3. Gestão de Metadados e Catálogo de Dados**             | Como membro da equipe, quero organizar metadados e catálogo, para promover rastreabilidade e reuso de dados.                                                                                       |
| **\[Governança] 4. Classificação de Dados e Proteção**                   | Como membro da equipe, quero classificar e proteger os dados conforme LGPD, para assegurar conformidade legal e segurança.                                                              |
| **\[Governança] 5. Segurança e Acesso aos Dados**                        | Como membro da equipe, quero definir políticas de acesso e autenticação, para garantir segurança e segregação adequada de ambientes.                                                       |
| **\[Governança] 6. Ciclo de Vida dos Dados**                             | Como membro da equipe, quero modelar o ciclo de vida dos dados (ingestão → descarte), para garantir rastreabilidade e retenção adequada.                                                             |
| **\[Governança] 7. Avaliação de Maturidade em Governança**               | Como membro da equipe, quero avaliar o nível de maturidade da governança de dados, para mapear lacunas e propor plano de evolução.                                                              |
| **\[Gestão Evolutiva] Gestão Evolutiva da Sprint 3**                     | Como membro da equipe, quero revisar backlog e analisar métricas (throughput, cycle time, burndown), para identificar melhorias no processo.                                                         |
| **\[Gestão Evolutiva] Planejamento da Sprint 4**                         | Como membro da equipe, quero planejar a sprint 4 com base nos aprendizados da sprint 3, para garantir eficiência e entrega de valor alinhada aos objetivos do projeto.                    |


## 3.3. Tasks Planejadas por Story

Com base nas user stories selecionadas, as tasks foram detalhadas para orientar a execução prática da sprint. Cada task corresponde a uma atividade técnica ou documental necessária para completar a user story, permitindo rastreabilidade e clareza no planejamento.

| User Story (Card)                                                 | Tasks Planejadas                                                                                                                                                      |
| ----------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **\[Pipeline ETL] 1. Módulo de Processamento e Integração – ETL** | Criar conectores de extração · Implementar transformações · Configurar carregamento no DW · Implementar logs de rastreabilidade · Documentar fluxos de dados          |
| **\[Pipeline ETL] 2. Pipeline de Deploy com Observabilidade**     | Configurar CI/CD · Automatizar build/test/deploy · Integrar métricas em Grafana · Implementar rollback seguro                                                         |
| **\[Pipeline ETL] 3. Testagem com Framework de Testes**           | Selecionar framework (pytest) · Criar testes unitários · Criar testes de integração · Criar testes de sistema · Configurar relatórios de cobertura                    |
| **\[Pipeline ETL] 4. Arquitetura em Camadas**                     | Definir camadas (aplicação, domínio, dados) · Separar responsabilidades · Validar modularidade · Garantir desempenho                                                  |
| **\[Pipeline ETL] 5. Melhores Práticas de Código**                | Definir guia de estilo · Configurar linters (flake8, black) · Revisar PRs · Documentar código · Automatizar checagens de qualidade                                    |
| **\[Governança] 1. Estrutura Organizacional**                     | Definir papéis (Owner, Steward, Custodian) · Identificar responsáveis por qualidade, metadados e segurança · Criar organograma · Validar com time                     |
| **\[Governança] 2. Política de Qualidade**                        | Selecionar atributos de qualidade (acurácia, completude etc.) · Definir como mensurar · Estabelecer KPIs · Propor plano de ações corretivas                           |
| **\[Governança] 3. Gestão de Metadados e Catálogo**               | Definir estratégia de catalogação · Estabelecer metadados obrigatórios · Documentar versionamento · Criar tabela de exemplo                                           |
| **\[Governança] 4. Classificação de Dados e Proteção**            | Criar categorias de dados · Mapear exemplos por categoria · Documentar controles técnicos/organizacionais · Registrar consentimento                                   |
| **\[Governança] 5. Segurança e Acesso aos Dados**                 | Definir perfis de acesso · Descrever segregação de ambientes · Listar práticas de segurança · Definir autenticação                                                    |
| **\[Governança] 6. Ciclo de Vida dos Dados**                      | Modelar ciclo de vida (texto/diagrama) · Definir prazos de retenção e descarte · Descrever auditoria e arquivamento · Especificar regras de reuso e rastreabilidade   |
| **\[Governança] 7. Avaliação de Maturidade**                      | Selecionar framework (DAMA-DMBOK, DCAM etc.) · Realizar diagnóstico · Mapear lacunas, riscos e oportunidades · Elaborar plano de evolução                             |
| **\[Gestão Evolutiva] Gestão Evolutiva da Sprint 3**              | Revisar backlog atualizado · Coletar métricas de throughput · Calcular cycle time · Criar burndown chart · Interpretar resultados                                     |
| **\[Gestão Evolutiva] Planejamento da Sprint 4**                  | Definir objetivos da sprint · Selecionar user stories · Detalhar tasks por story · Definir DoD · Distribuir carga de trabalho · Atualizar quadro Kanban (Trello/Jira) |


## 3.4. Critérios de Pronto (Definition of Done)

O Definition of Done (DoD) estabelece os critérios mínimos que devem ser atendidos para considerar uma entrega concluída. A definição clara desses critérios garante qualidade, consistência e alinhamento entre todos os membros do time. Abaixo, listam-se os DoDs definidos por categoria de épico:

* **Pipeline ETL**:

  * Conectores, transformações e carregamento testados em ambiente de staging
  * Logs de execução implementados
  * CI/CD com build/test/deploy automatizado
  * Cobertura de testes ≥ 80%
  * Código padronizado (PEP8, linting)

* **Governança de Dados**:

  * Estrutura organizacional definida e documentada
  * Atributos e KPIs de qualidade mapeados
  * Estratégia de metadados com exemplo documentado
  * Classificação de dados conforme LGPD
  * Políticas de acesso e ciclo de vida documentados
  * Diagnóstico de maturidade e plano de evolução definidos

* **Gestão Evolutiva**:

  * Backlog revisado e atualizado
  * Métricas de sprint 3 coletadas e documentadas
  * Burndown chart anexado
  * Planejamento da sprint 4 registrado com objetivos, stories e tasks
  * Quadro Kanban atualizado com carga distribuída


## 3.5. Distribuição da Carga de Trabalho entre os Membros

Para garantir equilíbrio na execução, as tasks foram distribuídas entre os seis membros do time, respeitando suas áreas de expertise. Essa divisão visa reduzir sobrecargas, otimizar a entrega e aproveitar ao máximo as competências individuais.

**Bruna**

* \[Pipeline ETL] 1. Módulo de Processamento e Integração – ETL
* \[Pipeline ETL] 4. Utilização de Framework em Arquitetura em Camadas

**Theo**

* \[Pipeline ETL] 2. Pipeline de Deploy com Observabilidade
* \[Governança] 5. Segurança e Acesso aos Dados

**Thomas**

* \[Pipeline ETL] 3. Testagem com Framework de Testes
* \[Governança] 2. Política de Qualidade de Dados

**Raphaela**

* \[Pipeline ETL] 5. Melhores Práticas de Código
* \[Governança] 3. Gestão de Metadados e Catálogo de Dados

**Joselito**

* \[Governança] 1. Estrutura Organizacional da Governança de Dados
* \[Governança] 4. Classificação de Dados e Proteção
* \[Governança] 6. Ciclo de Vida dos Dados

**Bianca**

* \[Governança] 7. Avaliação de Maturidade em Governança
* \[Gestão Evolutiva] Gestão Evolutiva da Sprint 3
* \[Gestão Evolutiva] Planejamento da Sprint 4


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
