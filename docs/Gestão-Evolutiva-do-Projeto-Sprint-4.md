# Gestão Evolutiva do Projeto – Sprint 4

## Sumário

* [1. Organização da Sprint 4](#1-organização-da-sprint-4)

  * [1.1 Estruturação do Backlog](#11-estruturação-do-backlog)
  * [1.2 Épicos](#12-épicos)
  * [1.3 User Stories](#13-user-stories)
  * [1.4 Tasks](#14-tasks)
  * [1.5 Status Consolidado](#15-status-consolidado)
* [2. Métricas da Sprint 4](#2-métricas-da-sprint-4)

  * [2.1 Throughput](#21-throughput)
  * [2.2 Cycle Time](#22-cycle-time)
  * [2.3 Burndown Chart](#23-burndown-chart)
  * [2.4 Burnup Chart](#24-burnup-chart)
  * [2.5 Limites de WIP](#25-limites-de-wip)
  * [2.6 Análise Consolidada](#26-análise-consolidada)
* [3. Gestão Evolutiva da Sprint 4](#3-gestão-evolutiva-da-sprint-4)
* [4. Conformidade com Critérios do Escritório de Projetos](#4-conformidade-com-critérios-do-escritório-de-projetos)

- [5. Planejamento da Sprint 5](#3-planejamento-da-sprint-5)
     - [5.1. Objetivos da Sprint 5](#31-objetivos-da-sprint-5)
     - [5.2. Features (Épicos) Planejados](#32-features-épicos-planejados)
     - [5.3. User Stories Selecionadas](#33-user-stories-selecionadas)
     - [5.4. Tasks Planejadas por Story](#34-tasks-planejadas-por-story)
     - [5.5. Critérios de Pronto (Definition of Done)](#35-critérios-de-pronto-definition-of-done)
     - [5.6. Distribuição da Carga de Trabalho](#36-distribuição-da-carga-de-trabalho)
* [6. Políticas de Gestão de Configuração](#6-políticas-de-gestão-de-configuração)


## 1. Organização da Sprint 4

### 1.1 Estruturação do Backlog

A Sprint 4 manteve a lógica de evolução incremental, focando em três pilares: **consolidação do ETL e orquestração**, **observabilidade do pipeline**, e **relatórios analíticos conectados ao Data Warehouse**.
O fluxo Kanban no Trello seguiu o mesmo formato da sprint anterior: **Sprint Backlog → Em Desenvolvimento → Aguardando Review → Em Review → Concluído**.

Isso permitiu maior rastreabilidade entre épicos, user stories e tasks, além de refletir claramente a maturidade da equipe na transição entre desenvolvimento técnico e governança.

### 1.2 Épicos

Os épicos priorizados nesta sprint foram:

| ID  | Épico / Feature               | Objetivo                                                                     | Status       | Prioridade | Data-Alvo  |
| --- | ----------------------------- | ---------------------------------------------------------------------------- | ------------ | ---------- | ---------- |
| F04 | ETL & Orquestração            | Evoluir o módulo ETL modular em Python, com DAGs e rastreabilidade completa. | Em andamento | Alta       | 26/09/2025 |
| F05 | Observabilidade               | Garantir monitoramento de métricas e logs com Grafana e Prometheus.          | Em andamento | Alta       | 27/09/2025 |
| F06 | Reports Analíticos            | Construir dashboards no Power BI conectados aos cubos de dados.              | Em revisão   | Média      | 28/09/2025 |
| F07 | Governança e Gestão Evolutiva | Atualizar backlog, métricas e documentação em conformidade com o PMO.        | Em andamento | Alta       | 26/09/2025 |

**Trecho JSON (Exemplo de épico):**

```json
{
  "id": "68c80cf05536f6fbc3c0f658",
  "name": "[Gestão evolutiva] Gestão evolutiva da sprint 4",
  "list": "Em Desenvolvimento",
  "shortLink": "j5xz3nPf"
}
```


### 1.3 User Stories

| User Story / Atividade                      | Critérios de Aceitação (mensuráveis)                                          | Data-Alvo  |
| ------------------------------------------- | ----------------------------------------------------------------------------- | ---------- |
| **US4.1 – ETL modular com DAGs**            | Código modularizado, execução confiável, logs registrados.                    | 26/09/2025 |
| **US4.2 – Observabilidade do pipeline**     | Dashboards no Grafana, alertas configurados, métricas de latência publicadas. | 27/09/2025 |
| **US4.3 – Reports Analíticos em Power BI**  | Dashboards conectados a cubos, medidas DAX revisadas, usabilidade validada.   | 28/09/2025 |
| **US4.4 – Backlog e Governança atualizada** | Backlog atualizado, burndown gerado, políticas revisadas.                     | 26/09/2025 |


### 1.4 Tasks

As tasks da sprint foram mais técnicas e interdependentes, refletindo o amadurecimento da esteira de dados:

| Task                                                                | Épico Relacionado | Status             | Responsável | Categoria | Peso |
| ------------------------------------------------------------------- | ----------------- | ------------------ | ----------- | --------- | ---- |
| [ETL] Padronizar enuns (Parte 3 e FINAL)                            | F04               | Concluído/Review   | Bianca      | CODE      | G    |
| [ETL] Padronizar Outliers                                           | F04               | Em Desenvolvimento | Bruna       | CODE      | G    |
| [ETL] Gerar view/cubo de dados – DOC                                | F04               | Em Review          | Bruna       | DOC       | M    |
| [Observabilidade] Revisar testes automatizados e qualidade de dados | F05               | Aguardando Review  | Raphaela    | TEST      | G    |
| [Reports] Avaliação da qualidade visual e funcional                 | F06               | Em Review          | Bianca      | DESIGN    | M    |
| [Reports] Plano de tarefas de usabilidade                           | F06               | Em Review          | Joselito    | DESIGN    | M    |
| [Governança] Backlog revisado                                       | F07               | Em Desenvolvimento | Theo        | DOC       | M    |
| [Gestão Evolutiva] Gestão da sprint 4                               | F07               | Em Desenvolvimento | Thomas      | DOC       | G    |

**Trecho JSON (Exemplo de task):**

```json
{
  "id": "68d2aa12002f223cc7c6db3f",
  "name": "[ETL e Orquestração] Padronizar OUTLIERS",
  "list": "Em Desenvolvimento",
  "shortLink": "7wiGcHDc"
}
```


### 1.5 Status Consolidado

* **ETL & Orquestração:** em progresso avançado, com padronização de enums concluída e tratamento de outliers em execução.
* **Observabilidade:** implementação em andamento, aguardando revisão.
* **Reports Analíticos:** primeira versão em revisão, com foco em qualidade visual e usabilidade.
* **Governança:** backlog atualizado e documentação em elaboração.


## 2. Métricas da Sprint 4

*(Aqui você pode inserir métricas geradas, substituindo gráficos por tabelas/trechos JSON.)*

* **Throughput:** 7 cards concluídos até o momento.
* **Distribuição por categoria:** Código (3), Documentação (2), Design (2).
* **Cycle Time médio:** 8 dias.
* **Burndown e Burnup:** progresso alinhado, mas ainda com concentração de entregas no final.
* **WIP:** controlado nas listas de Review, mas excedido em Desenvolvimento.


## 3. Gestão Evolutiva da Sprint 4

A Sprint 4 foi marcada pela consolidação técnica do pipeline, com foco em padronização e confiabilidade. Os pontos fortes incluíram maior integração entre membros na revisão de tasks críticas e documentação mais detalhada. Como pontos de atenção, ainda persiste a concentração de entregas no final do ciclo e o acúmulo de tasks em “Em Desenvolvimento”.

As melhorias propostas para a próxima sprint incluem:

1. Balancear revisões entre membros.
2. Acompanhar métricas de WIP mais de perto.
3. Incrementar entregas de forma distribuída, evitando “big bang” no final da sprint.

## 4. Conformidade com Critérios do Escritório de Projetos

Todos os critérios de rastreabilidade, documentação e métricas foram atendidos. As entregas seguiram os padrões institucionais e o backlog foi mantido atualizado.


# 5. Planejamento da Sprint 5

## 5.1. Objetivos da Sprint 5

A Sprint 5 representa a **fase de finalização e entrega** do projeto de Data Warehouse integrado a dashboards analíticos. O foco principal está na consolidação de todas as entregas técnicas, documentação para transferência de conhecimento e análise de viabilidade financeira do projeto.

**Objetivos Estratégicos:**

- Finalizar implementação dos dashboards conectados aos cubos de dados
- Criar documentação técnica completa para o parceiro
- Desenvolver análise financeira detalhada do projeto
- Consolidar gestão evolutiva e lições aprendidas

## 5.2. Features (Épicos) Planejados

| ID  | Épico / Feature                      | Objetivo                                                                                 | Prioridade | Peso Total | Justificativa                                                         |
| --- | ------------------------------------ | ---------------------------------------------------------------------------------------- | ---------- | ---------- | --------------------------------------------------------------------- |
| F05 | Dashboards Analíticos - Versão Final | Implementar dashboards conectados aos cubos de dados com testes de usabilidade completos | Crítica    | 34 pts     | Entrega principal para stakeholders, valida todo o pipeline analítico |
| F06 | Documentação Técnica para Parceiro   | Criar manual completo de implementação e deploy da solução                               | Alta       | 21 pts     | Essencial para transferência de conhecimento e sustentabilidade       |
| F07 | Análise Financeira e Viabilidade     | Desenvolver análise completa de custos, benefícios e indicadores financeiros             | Alta       | 18 pts     | Justifica investimento e orienta decisões estratégicas                |
| F08 | Gestão Evolutiva e Encerramento      | Consolidar documentação do projeto e realizar retrospectiva final                        | Média      | 15 pts     | Garante conformidade com PMO e captura lições aprendidas              |

**Total de Story Points Planejados:** 88 pontos

## 5.3. User Stories Selecionadas

### F05: Dashboards Analíticos - Versão Final

**US5.1:** Como analista de dados, quero conectar os dashboards aos cubos de dados para visualizar métricas precisas e atualizadas

- **Peso:** 8 pts
- **Critérios:** Dashboards conectados aos cubos implementados, medidas DAX personalizadas funcionais, relacionamentos validados

**US5.2:** Como usuário final, quero executar tarefas de usabilidade nos dashboards para validar a experiência analítica

- **Peso:** 13 pts
- **Critérios:** Plano de tarefas elaborado e executado, funcionalidades testadas (filtros, drill-down, segmentações), limitações documentadas

**US5.3:** Como stakeholder, quero avaliar a qualidade técnica dos dashboards para garantir aderência aos requisitos

- **Peso:** 13 pts
- **Critérios:** Dashboards com clareza visual, consistência entre dados e cubos, navegação fluida

### F06: Documentação Técnica para Parceiro

**US6.1:** Como desenvolvedor externo, quero instruções claras de clonagem e setup para replicar o ambiente

- **Peso:** 5 pts
- **Critérios:** Documentação completa de clonagem, instalação de dependências, configuração de ambiente

**US6.2:** Como administrador de sistema, quero orientações de deploy do pipeline ETL para operacionalizar a solução

- **Peso:** 8 pts
- **Critérios:** Manual de implantação/execução do ETL, instruções de agendamento, configuração do Data Warehouse

**US6.3:** Como analista de BI, quero instruções de configuração dos dashboards para conectar ao ambiente de produção

- **Peso:** 8 pts
- **Critérios:** Guia de ajuste dos relatórios, configuração de conexões, documentação clara

### F07: Análise Financeira e Viabilidade

**US7.1:** Como gestor financeiro, quero uma análise detalhada de custos para avaliar o investimento necessário

- **Peso:** 8 pts
- **Critérios:** Resumo executivo, custos iniciais e operacionais detalhados, descrição técnica

**US7.2:** Como tomador de decisão, quero projeções de benefícios e indicadores para justificar o investimento

- **Peso:** 10 pts
- **Critérios:** Benefícios financeiros quantificados, ROI/Payback/TCO calculados, análise de riscos

### F08: Gestão Evolutiva e Encerramento

**US8.1:** Como gerente de projeto, quero documentar as métricas da Sprint 5 para avaliar o desempenho da equipe

- **Peso:** 8 pts
- **Critérios:** Throughput, cycle time e burndown calculados, análise interpretativa, comparação com sprints anteriores

**US8.2:** Como membro da equipe, quero realizar uma retrospectiva completa para capturar lições aprendidas

- **Peso:** 7 pts
- **Critérios:** Retrospectiva estruturada documentada, ações de melhoria definidas, conformidade com PMO

## 5.4. Tasks Planejadas por Story

### Épico F05: Dashboards Analíticos - Versão Final

| Task                                    | US    | Peso  | Responsável Sugerido | Prazo Estimado |
| --------------------------------------- | ----- | ----- | -------------------- | -------------- |
| Implementar conexão cubos-dashboards    | US5.1 | 5 pts | Raphaela             | 28/09          |
| Criar medidas DAX personalizadas        | US5.1 | 3 pts | Thomas               | 29/09          |
| Elaborar plano de testes de usabilidade | US5.2 | 3 pts | Bianca               | 27/09          |
| Executar testes de usabilidade          | US5.2 | 5 pts | Bruna                | 01/10          |
| Documentar limitações encontradas       | US5.2 | 5 pts | Theo                 | 02/10          |
| Avaliar qualidade técnica               | US5.3 | 8 pts | Joselito             | 02/10          |
| Validar consistência de dados           | US5.3 | 5 pts | Raphaela             | 01/10          |

### Épico F06: Documentação Técnica para Parceiro

| Task                                  | US    | Peso  | Responsável Sugerido | Prazo Estimado |
| ------------------------------------- | ----- | ----- | -------------------- | -------------- |
| Documentar clonagem do repositório    | US6.1 | 2 pts | Thomas               | 28/09          |
| Documentar instalação de dependências | US6.1 | 3 pts | Bianca               | 29/09          |
| Criar guia de deploy do pipeline      | US6.2 | 5 pts | Theo                 | 30/09          |
| Documentar agendamentos do ETL        | US6.2 | 3 pts | Bruna                | 30/09          |
| Guia de configuração do DW            | US6.2 | 5 pts | Joselito             | 01/10          |
| Manual de ajuste dos relatórios       | US6.3 | 3 pts | Raphaela             | 01/10          |

### Épico F07: Análise Financeira e Viabilidade

| Task                               | US    | Peso  | Responsável Sugerido | Prazo Estimado |
| ---------------------------------- | ----- | ----- | -------------------- | -------------- |
| Elaborar resumo executivo          | US7.1 | 3 pts | Thomas               | 29/09          |
| Levantar custos de infraestrutura  | US7.1 | 3 pts | Bianca               | 30/09          |
| Calcular custos de desenvolvimento | US7.1 | 2 pts | Theo                 | 30/09          |
| Projetar benefícios financeiros    | US7.2 | 5 pts | Bruna                | 01/10          |
| Calcular indicadores financeiros   | US7.2 | 3 pts | Joselito             | 01/10          |
| Análise de riscos e premissas      | US7.2 | 2 pts | Raphaela             | 02/10          |

### Épico F08: Gestão Evolutiva e Encerramento

| Task                             | US    | Peso  | Responsável Sugerido | Prazo Estimado |
| -------------------------------- | ----- | ----- | -------------------- | -------------- |
| Coletar métricas da Sprint 5     | US8.1 | 3 pts | Thomas               | 02/10          |
| Analisar desempenho da equipe    | US8.1 | 5 pts | Bianca               | 02/10          |
| Conduzir retrospectiva da sprint | US8.2 | 3 pts | Theo                 | 03/10          |
| Documentar lições aprendidas     | US8.2 | 2 pts | Bruna                | 03/10          |
| Validar conformidade com PMO     | US8.2 | 2 pts | Joselito             | 03/10          |

## 5.5. Critérios de Pronto (Definition of Done)

Para que uma user story seja considerada "Pronta" na Sprint 5, deve atender aos seguintes critérios:

### Critérios Gerais

- [ ] Todos os critérios de aceitação da user story foram atendidos
- [ ] Código desenvolvido passou por revisão (quando aplicável)
- [ ] Documentação foi criada/atualizada conforme necessário
- [ ] Testes de validação foram executados com sucesso
- [ ] Artefato foi commitado no repositório com mensagem descritiva

### Critérios Específicos por Épico

**F05 - Dashboards:**

- [ ] Dashboards funcionais conectados aos cubos de dados
- [ ] Testes de usabilidade executados e documentados
- [ ] Performance validada (tempo de resposta < 5s)
- [ ] Documentação de limitações e workarounds criada

**F06 - Documentação Técnica:**

- [ ] Manual testado por membro externo à equipe de desenvolvimento
- [ ] Linguagem clara e objetiva validada
- [ ] Exemplos de código e configuração incluídos
- [ ] Documento publicado na pasta docs/ do repositório

**F07 - Análise Financeira:**

- [ ] Todos os cálculos financeiros revisados e validados
- [ ] Premissas claramente documentadas e justificadas
- [ ] Documento formatado profissionalmente
- [ ] Aprovação de pelo menos um membro com background financeiro

**F08 - Gestão Evolutiva:**

- [ ] Métricas coletadas com precisão e interpretadas
- [ ] Retrospectiva realizada com participação de todos os membros
- [ ] Ações de melhoria específicas, mensuráveis e com responsáveis
- [ ] Conformidade com PMO validada

## 5.6. Distribuição da Carga de Trabalho

### Distribuição por Membro da Equipe

| Membro   | Total de Points | Épicos Principais | Observações                            |
| -------- | --------------- | ----------------- | -------------------------------------- |
| Thomas   | 16 pts          | F06, F07, F08     | Foco em documentação e análise         |
| Bianca   | 16 pts          | F05, F06, F08     | Balanceamento entre técnico e processo |
| Theo     | 15 pts          | F05, F06, F08     | Distribuição equilibrada               |
| Bruna    | 15 pts          | F05, F07, F08     | Foco em testes e análise               |
| Joselito | 13 pts          | F05, F06, F08     | Especialização técnica                 |
| Raphaela | 13 pts          | F05, F07          | Foco em dashboards e análise           |

### Cronograma Semanal

**Semana 1 (29/09 - 03/09):**

- Início dos épicos F05 e F06
- Foco em setup e conexão dos dashboards
- Início da documentação técnica

**Semana 2 (06/09 - 09/10):**

- Conclusão do épico F06
- Desenvolvimento do épico F07
- Execução de testes de usabilidade


### Riscos Identificados e Mitigações

| Risco                                      | Probabilidade | Impacto | Mitigação                                                       |
| ------------------------------------------ | ------------- | ------- | --------------------------------------------------------------- |
| Complexidade dos testes de usabilidade     | Média         | Alto    | Plano de testes simplificado, foco nas funcionalidades críticas |
| Dificuldade na conexão dashboards-cubos    | Baixa         | Alto    | Revisão prévia da arquitetura, pair programming                 |
| Tempo insuficiente para análise financeira | Média         | Médio   | Templates e benchmarks de mercado como referência               |
| Sobrecarga na documentação técnica         | Alta          | Médio   | Divisão clara de responsabilidades, templates padronizados      |

## 6. Políticas de Gestão de Configuração

* **Branching model:** Git Flow mantido.
* **CI/CD:** rodando em todas as PRs.
* **Controle de versões:** aplicado aos módulos ETL e documentação.
* **Logs e observabilidade:** incorporados ao pipeline.