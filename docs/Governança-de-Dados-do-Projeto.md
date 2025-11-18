# Governança de Dados do Projeto

# Sumário

- [1. Estrutura Organizacional da Governança de Dados](#1-estrutura-organizacional-da-governança-de-dados)
    - [1.1 Papéis-chave e nomeações](#11-papéis-chave-e-nomeações)
    - [1.2 Responsáveis por domínios de governança](#12-responsáveis-por-domínios-de-governança)
        - [1.2.1 Matriz RACI dos processos críticos](#121-matriz-raci-dos-processos-críticos)
    - [1.3 Fluxos decisórios e de escalonamento](#13-fluxos-decisórios-e-de-escalonamento)
- [2. Política de Qualidade de Dados](#2-política-de-qualidade-de-dados)
    - [2.1. Atributos de Qualidade Monitorados](#21-atributos-de-qualidade-monitorados)
        - [2.1.1. Acurácia](#211-acurácia)
    - [2.2. Completude](#22-completude)
    - [2.3. Atualidade](#23-atualidade)
    - [2.4. Consistência](#24-consistência)
    - [2.5. Unicidade](#25-unicidade)
- [3. Gestão de Metadados e Catálogo de Dados](#3-gestão-de-metadados-e-catálogo-de-dados)
    - [3.1. Estratégia de Catalogação dos Dados](#31-estratégia-de-catalogação-dos-dados)
    - [3.2. Metadados Obrigatórios](#32-metadados-obrigatórios)
        - [3.2.1 Metadados Obrigatórios para Tabelas de Fato](#321-metadados-obrigatórios-para-tabelas-de-fato)
        - [3.2.2 Metadados Obrigatórios para Medidas de Fato](#322-metadados-obrigatórios-para-medidas-de-fato)
        - [3.2.3 Metadados Obrigatórios para Tabelas de Dimensão](#323-metadados-obrigatórios-para-tabelas-de-dimensão)
        - [3.2.4 Preenchimento dos Metadados](#324-preenchimento-dos-metadados)
    - [3.3. Procedimentos e Atualização e Versionamento](#33-procedimentos-e-atualização-e-versionamento)
    - [3.4. Exemplo de Cátalogo de Dados](#34-exemplo-de-cátalogo-de-dados)
        - [3.4.1 Exemplo de Catálogo de Dados de uma Tabela Fato: fato_inscricao](#341-exemplo-de-catálogo-de-dados-de-uma-tabela-fato-fato_inscricao)
        - [3.4.2 Exemplo de Catálogo de Dados de uma Tabela Dimensão: dim_inscricao](#342-exemplo-de-catálogo-de-dados-de-uma-tabela-dimensão-dim_inscricao)
- [4. Classificação de Dados e Proteção](#4-classificação-de-dados-e-proteção)
    - [4.1 Categoria dos Dados](#41-categoria-dos-dados)
    - [4.2 Critérios de Classificação](#42-critérios-de-classificação)
    - [4.3. Controles Técnicos e Organizacionais](#43-controles-técnicos-e-organizacionais)
    - [4.4 Registro de Consentimento e Rastreabilidade](#44-registro-de-consentimento-e-rastreabilidade)
- [5. Segurança de Acesso aos Dados](#5-segurança-de-acesso-aos-dados)
    - [5.1. Perfis de Acesso](#51-perfis-de-acesso)
    - [5.2 Segregação por Camadas](#52-segregação-por-camadas)
    - [5.3. Práticas de Segurança Aplicadas](#53-práticas-de-segurança-aplicadas)
    - [5.4 Mecanismos de Autenticação e Controle de Sessões](#54-mecanismos-de-autenticação-e-controle-de-sessões)
- [6. Ciclo de Vida dos Dados](#6-ciclo-de-vida-dos-dados)
    - [6.1. Etapas do Ciclo de Vida](#61-etapas-do-ciclo-de-vida)
    - [6.2 Regras de Reuso e Rastreabilidade](#62-regras-de-reuso-e-rastreabilidade)
- [7. Avaliação de Maturidade em Governança de Dados](#7-avaliação-de-maturidade-em-governança-de-dados)

Este documento apresenta a governança de dados do projeto. Para consultar a análise e interpretação referentes à governança de dados do parceiro, recomenda-se acessar o tópico 1.3 do arquivo Contextualização-e-Especificação-de-Requisitos-do-Projeto.md. Ressalta-se que a governança descrita a seguir constitui uma proposta de recomendação, uma vez que o parceiro ainda não possui essas ferramentas implementadas.

# 1. Estrutura Organizacional da Governança de Dados

A estrutura organizacional de governança de dados define papéis, responsabilidades e fluxos decisórios que sustentam todas as demais políticas deste documento. No contexto do CESB, ela explicita **quem patrocina e prioriza** (Data Owner), **quem garante o significado e a qualidade do que é medido** (Data Steward) e **quem opera a infraestrutura e os controles técnicos** (Data Custodian). Ao distribuir claramente essas atribuições, asseguramos **accountability ponta a ponta** sobre qualidade, segurança, conformidade (LGPD) e valor de uso dos dados nos painéis e relatórios.

Além de se alinhar aos princípios do DAMA-DMBOK e do DCAM, essa seção conecta a governança **ao funcionamento real do nosso projeto**: aponta responsáveis pelos domínios críticos (metadados & catálogo, qualidade, segurança & acesso e compliance), apresenta **matriz RACI** para processos-chave (ex.: mudanças de esquema, autorizações de acesso, tratamento de incidentes) e descreve **canais de escalonamento** e **cadência de comitês**. Como resultado, estabelece-se um **modelo operacional enxuto** que integra DW/ETL/Power BI com o dia a dia do CESB, reduzindo retrabalho, acelerando decisões e garantindo rastreabilidade das mudanças.

## 1.1 Papéis-chave e nomeações

| Papel | Responsável institucional | Pessoa(s) atual(is) | Responsabilidades |
|---|---|---|---|
| **Data Owner** | Diretoria Executiva do CESB | **Luiz Antonio da Silva** (Diretor Executivo) | Patrocinar a governança; aprovar políticas e classificações (tópico 4); decidir sobre acesso a dados confidenciais/sensíveis (tópico 5); resolver conflitos de prioridade; aprovar mudanças estruturais no DW (tópico 3.3). |
| **Data Steward (negócio)** | Coordenação Técnica do CESB | **Lorena Moura** (titular), **João Vitor Ganem** (backup) | Guardiões de qualidade e significado de dados (tópico 2); definir e manter metadados de negócio (tópico 3.2); propor classificações (tópico 4.2); validar KPIs de qualidade; homologar releases do catálogo (tópico 3.4). |
| **Data Custodian (técnico)** | TI do CESB (inclui terceirizada) | **Ivã Braga** (Suporte de TI) + time de TI terceirizado | Operar infraestrutura do DW/ETL/Power BI; implementar controles de segurança (tópico 5.3/5.4); versionar artefatos (tópico 3.3); manter logs e auditoria; executar rotinas de backup e retenção (tópico 6). |
| **Equipe do Projeto (Inteli)** | Time acadêmico | Equipe do grupo | Construir DW/ETL/dashboards; materializar regras de qualidade (tópico 2); documentar metadados no GitHub e refletir no Power BI (tópico 3); apoiar transição operacional para TI do CESB. |

> Observação: nomes e funções estão conforme disponibilizado pelo parceiro na TAPI e podem ser ajustados pelo CESB conforme mudanças organizacionais.

## 1.2 Responsáveis por domínios de governança

| Domínio | Responsável (R) | Coresponsável (C) | Apoio (S) | Artefatos/Entregáveis |
|---|---|---|---|---|
| **Metadados (técnicos & de negócio)** | Data Steward | Data Custodian | Equipe do Projeto | Dicionário no GitHub; campos obrigatórios por fato/dimensão/medida (tópico 3.2); catálogo (tópico 3.4). |
| **Catálogo de dados (Power BI)** | Data Steward | Equipe do Projeto | Data Custodian | Modelos semânticos; glossário; notas de versão (tópico 3.3/3.4). |
| **Qualidade de dados** | Data Steward | Data Custodian | Equipe do Projeto | KPIs e metas (tópico 2); regras de validação no ETL; painéis operacionais. |
| **Segurança & Acesso** | Data Custodian | Data Owner | Data Steward | Políticas de perfis (tópico 5.1); segregação por camadas (tópico 5.2); criptografia, auditoria, backups (tópico 5.3/5.4). |
| **Compliance & LGPD** | Data Owner | Data Steward | Data Custodian | Matriz de classificação (tópico 4.1/4.2); registro de consentimento e rastreabilidade (tópico 4.4). |

### 1.2.1 Matriz RACI dos processos críticos

| Processo | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) |
|---|---|---|---|---|
| Definir padrão de metadados (tópico 3.2) | Steward | Owner | Custodian, Equipe | Stakeholders CESB |
| Atualizar dicionário & catálogo (3.3/3.4) | Steward | Owner | Equipe, Custodian | Stakeholders CESB |
| Monitorar KPIs de qualidade (tópico 2) | Steward | Owner | Custodian | Stakeholders CESB |
| Aprovar classificação de dados (tópico 4) | Steward | Owner | Custodian | Stakeholders CESB |
| Autorizar acessos (tópico 5.1) | Custodian | Owner | Steward | Stakeholders CESB |
| Gerir incidentes (Resistir/Detectar/Recuperar) | Custodian | Owner | Steward, Equipe | Stakeholders CESB |

## 1.3 Fluxos decisórios e de escalonamento

**1) Mudança de esquema (nova dimensão/medida/regra ETL)**

```mermaid
%% 1) Mudança de esquema (nova dimensão/medida/regra ETL)
sequenceDiagram
    autonumber
    actor Steward as Data Steward
    participant Custodian as Data Custodian (TI)
    participant Equipe as Equipe do Projeto
    actor Owner as Data Owner

    Steward->>Custodian: Solicita mudança de esquema
    Steward->>Equipe: Encaminha requisitos de negócio
    Custodian->>Equipe: Análise de impacto técnico (risco, esforço, prazo)
    Equipe-->>Custodian: Resultado da análise
    Custodian-->>Steward: Parecer técnico consolidado
    Steward->>Owner: Submete para aprovação

    Owner-->>Steward: Decisão (aprovado/negado)
    alt Aprovado
        Owner->>Custodian: Autoriza implementação
        Custodian->>Equipe: Implementar mudança (DW/ETL/modelo)
        Equipe-->>Custodian: Entrega implementada
        Custodian->>Custodian: Versionamento + release notes
        Custodian-->>Steward: Comunicação de release
    else Negado
        Owner-->>Steward: Devolve com justificativa/pendências
    end
```

**2) Pedido de acesso a dado confidencial/sensível**

```mermaid
%% 2) Pedido de acesso a dado confidencial/sensível
sequenceDiagram
    autonumber
    actor Usuario as Usuário Solicitante
    actor Steward as Data Steward
    participant Custodian as Data Custodian (TI)
    actor Owner as Data Owner

    Usuario->>Steward: Requisição de acesso (escopo/motivação)
    Steward->>Custodian: Validação de necessidade e impacto
    Custodian->>Custodian: Verifica controles (classificação, LGPD, risco)
    Custodian-->>Steward: Parecer de controles/viabilidade
    Steward->>Owner: Submete decisão

    Owner-->>Custodian: Decisão (conceder/negar)
    alt Conceder
        Custodian->>Custodian: Aplicar mascaramento/anonimização necessários
        Custodian->>Usuario: Concede acesso e registra log de auditoria
    else Negar
        Custodian->>Usuario: Comunica negativa e motivo
    end
```

**3) Incidente de qualidade/segurança (Detectar/Recuperar)**

```mermaid
%% 3) Incidente de qualidade/segurança (Detectar/Recuperar)
sequenceDiagram
    autonumber
    participant KPIs as KPIs/Logs/Monitoramento
    participant Custodian as Data Custodian (TI)
    actor Steward as Data Steward
    actor Owner as Data Owner
    participant Equipe as Equipe do Projeto

    KPIs-->>Custodian: Alerta de anomalia/inconsistência/violação
    Custodian->>Steward: Notifica incidente
    note over Custodian: Contenção imediata (bloqueio, rollback, revogar acesso)
    Custodian->>Owner: Comunicação executiva (status inicial)
    Steward->>Equipe: Solicita correção/ajustes (ETL/DW/Regra)
    Equipe->>Custodian: Correção aplicada (hotfix/PRs)
    Custodian-->>Steward: Status e evidências (logs, testes)
    Custodian-->>Owner: Atualização de status

    note over Steward,Custodian: Post-mortem: causa raiz, lições, ações preventivas
    Steward->>Custodian: Plano de ação (prevenção/monitoramento)
    Custodian->>KPIs: Ajusta regras de monitoramento/alertas
    Steward->>Owner: Report final e encerramento
```

# 2. Política de Qualidade de Dados

De acordo com a [Data Science Academy](https://blog.dsacademy.com.br/as-6-dimensoes-da-qualidade-de-dados-data-quality/), a qualidade dos dados pode ser definida como uma avaliação de atributos como acurácia, completude, consistência, unicidade e atualidade dos dados. Em outras palavras, trata-se de mensurar o quão adequados e excelentes os dados estão para sustentar os processos de análise e apoiar a tomada de decisão dentro de uma organização.

No contexto deste projeto desenvolvido para o CESB, torna-se fundamental estabelecer políticas claras de qualidade, considerando o vasto conjunto de informações coletadas ao longo das safras de soja entre 2016 e 2024. A adoção dessas políticas permitirá que os dados se consolidem como uma fonte confiável para análises estratégicas, relatórios técnicos e auditorias, além de fortalecer a credibilidade dos resultados divulgados e contribuir para a disseminação de boas práticas agrícolas.

## 2.1. Atributos de Qualidade Monitorados

Conforme apresentado anteriormente, os atributos de qualidade que serão monitorados neste projeto são: acurácia, completude, consistência, unicidade e atualidade. A partir deles, será possível estruturar uma política de qualidade robusta, capaz de garantir que os dados utilizados pelo CESB atendam a padrões mínimos de confiabilidade e relevância.

Nos tópicos a seguir, detalhamos como cada atributo será tratado, desde sua definição até a forma de mensuração e as metas estabelecidas para assegurar a qualidade dos dados.

### 2.1.1. Acurácia

Neste projeto, a acurácia refere-se ao grau em que os dados coletados refletem fielmente a realidade agrícola do produtor. Em termos práticos, significa verificar se valores como a produtividade ou a área cultivada registrada realmente correspondem ao que ocorreu no campo. Atualmente, o CESB não dispõe de um processo sistemático para garantir essa acurácia, o que torna este atributo central na política de qualidade.

**Mensuração:** 

A acurácia será monitorada por meio de três abordagens complementares:
1. **Cruzamento com auditorias:** comparação entre dados declarados nas inscrições e dados verificados em campo (auditorias de colheita). Divergências acima de um limiar pré-definido (ex.: ±10%) serão consideradas indícios de baixa acurácia.

2. **Regras automáticas de validação no ETL:** implementação de limites plausíveis (ex.: produtividade ≤ 150 sc/ha, áreas não superiores ao total da propriedade, doses de insumos não negativas). Registros fora dessas faixas serão sinalizados automaticamente.

3. **Monitoramento estatístico contínuo:** análise de distribuições históricas por região/safra e cálculo da taxa de erro por ciclo, permitindo acompanhar evolução da qualidade.

**Metas:** 

No primeiro ciclo de desenvolvimento, estabelece-se que pelo menos 80% dos registros devem estar dentro das faixas de plausibilidade e sem divergências significativas entre inscrição e auditoria. Essa meta considera a curva de aprendizado natural do sistema e do time técnico. Assim, à medida que os processos se consolidarem e as validações forem refinadas, espera-se evoluir progressivamente até alcançar 95% de acurácia em ciclos futuros.

**Rastreabilidade:** 

A rastreabilidade será garantida principalmente no Data Warehouse (DW), onde cada registro armazenará metadados sobre:
- data e hora de coleta,
- origem do dado (produtor, consultor, safra),
- transformações aplicadas no ETL,
- resultados de validações e auditorias.

Assim, será possível reconstruir o ciclo de vida completo de cada registro, considerando o momento da coleta no campo até sua utilização em relatórios ou dashboards, assegurando integridade e auditabilidade.

**KPI's relacionados:**
* **KPI 1 - Porcentagem (%) de registros válidos após auditoria:** O objetivo deste KPI será indicar o nível de confiabilidade dos dados que serão utilizados pelo CESB. Dessa maneira, o seu indicador medirá a proporção de registros que se mantêm consistentes entre o que foi declarado na inscrição do produtor e o que foi verificado em auditoria de campo. 

* **KPI 2 - Taxa de registros sinalizados como inconsistentes pelo ETL:** O objetivo deste KPI será indicar o nível de risco e esforço corretivo necessário dentro do processo de input dos dados. Dessa maneira, o seu indicador medirá a proporção de registros que foram automaticamente marcados como suspeitos (outliers ou fora de faixas plausíveis, ex.: produtividade acima de 150 sc/ha). 

**Ações Corretivas:**
* **Automatizado (TI terceirizado):** registros suspeitos são automaticamente sinalizados no DW e bloqueados para análises até revisão. A responsabilidade deste item é do time de TI terceirizado, responsável pela manutenção do pipeline de dados.

* **Assistido (time técnico CESB):** dashboards internos indicarão divergências para revisão dos coordenadores técnicos (agronomia). A responsabilidade é do time técnico do CESB (coordenadores agronômicos), que deverá validar e aprovar os registros.

* **Manual (CESB + produtores/consultores):** em casos críticos, o time técnico da CESB deverá entrar em contato com produtores ou consultores para validação e correção. A TI terceirizada dará suporte apenas em situações de falha sistêmica.

**Alinhamento com frameworks:**
* **DAMA-DMBOK:** Este framework define a acurácia como a proximidade dos dados com a realidade, o que está diretamente refletido na comparação entre inscrição e auditoria e no uso de validação de outliers. 

* **DCAM:** Estabelece a necessidade de métricas mensuráveis e thresholds de aceitabilidade; isso é contemplado aqui com a meta progressiva de 80% para 95% e KPIs que diferenciam registros válidos e inconsistentes.  

## 2.2. Completude

Neste projeto, a completude refere-se ao grau em que os registros possuem todos os campos essenciais preenchidos, sem omissões que comprometam a análise ou o uso estratégico dos dados. No caso do CESB, isso significa garantir que as informações críticas, como os dados do produtor, área cultivada, adubação, produtos aplicados e a produtividade estejam devidamente registradas nas inscrições do Desafio de Máxima Produtividade realizado pelo CESB.

**Mensuração:**

A completude será monitorada por meio de duas práticas principais:
1. **Taxa de Preenchimento dos Campos Obrigatórios:** será realizado um cálculo percentual dos campos essenciais (os quais foram definidos previamente em cada módulo, como adubação ou agroquímicos e estão presentes [neste material formulado pelo CESB](https://docs.google.com/spreadsheets/d/13xhbCMSwa3fgtcS7ds5Ks-spYQfoF29K/edit?usp=sharing&ouid=107802419500032465522&rtpof=true&sd=true) que foram preenchidos corretamente por inscrição. 

2. **Cobertura mínima por módulo:** será realizada uma análise da proporção de registros que possuem informações completas em todos os módulos que são considerados estratégicos (ex.: histórico da gleba, tratamento de sementes, colheita)

**Metas:**

No primeiro ciclo de desenvolvimento, estabelece-se que ao menos 90% dos registros deverão possuir todos os campos obrigatórios preenchidos. Essa meta será gradualmente elevada até atingir 97% de completude em ciclos posteriores, acompanhando a maturidade do processo de coleta e validação.

**Rastreabilidade:**

Os indicadores de completude serão registrados no DW como metadados de qualidade. Para cada registro, será armazenado o percentual de campos obrigatórios preenchidos, bem como quais campos foram identificados como ausentes. Dessa forma, será possível identificar:
- em qual safra ocorreu a falha de preenchimento
- qual produtor/consultor deixou de informar algum dado importante
- quais módulos tiveram a maior incidência de incompletude nos dados

**KPI's relacionados:**

* **KPI 1 - Porcentagem (%) de preenchimento de campos obrigatórios:** O objetivo deste KPI será indicar o nível de cobertura mínima garantida para os dados. Dessa maneira, o indicador medirá a proporção de inscrições que possuem todos os campos essenciais preenchidos corretamente, assegurando que as informações críticas (ex.: área cultivada, adubação, produtividade) estejam disponíveis para análises.

* **KPI 2 - Média de Campos Ausentes por Inscrição:** O objetivo deste KPI será indicar a extensão das falhas de preenchimento que ainda impactam a base de dados. Assim, o indicador medirá a quantidade média dos campos obrigatórios que permanecem em branco ou inconsistentes em cada inscrição, permitindo identificar lacunas informacionais e priorizar ações corretivas. 

**Ações Corretivas:**

* **Automatizado (TI Terceirizado):** deverá ser implementada regras no pipeline que bloqueiam o input de registros com ausência de campos críticos. Esses registros serão marcados como “incompletos” no DW.

* **Assistido (time técnico CESB):** os dashboards de qualidade indicarão quais produtores ou módulos apresentam maior índice de incompletude. A responsabilidade do time técnico será de revisar os casos e priorizar as correções. 

* **Manual (CESB + produtores/consultores):** em casos de incompletude de dados persistentes, o time técnico da CESB entrará em contato com os produtos ou consultores responsáveis para solicitar a complementação das informações. 

**Alinhamento com frameworks:**

* **DAMA-DMBOK:** Este framework define a completude como a proporção de dados disponíveis em relação ao total esperado, refletido nas métricas de taxa de preenchimento de campos obrigatórios e cobertura mínima por módulo. 

* **DCAM:** Orienta a adoção de indicadores que evidenciem lacunas informacionais e, para isso, mapeamos o KPI “média de campos ausentes por inscrição”, o qual cumpre exatamente esta função, além de apoiar ações corretivas com foco em priorização. 

## 2.3. Atualidade

Neste projeto, a atualidade refere-se ao grau em que os dados estão disponíveis no tempo adequado para apoiar análises e tomadas de decisão. Em outras palavras, trata-se de avaliar se as informações coletadas pelo CESB, como auditorias de colheita, dados de adubação ou produtividade, são inseridas e disponibilizadas no sistema em um prazo suficientemente curto para garantir que os relatórios e dashboards reflitam a realidade de forma tempestiva.

**Mensuração:**

A atualidade será monitorada por meio de duas abordagens principais:

1. **Tempo médio de ingestão dos dados:** será medido o intervalo médio (em dias) entre a ocorrência do evento em campo (ex.: preenchimento de colheita auditada) e a disponibilização desse dado no DW. Essa métrica mostra a eficiência operacional do pipeline de ingestão.

2. **Proporção de registros atualizados dentro do SLA definido:** mede o percentual de registros que foram refletidos no DW dentro do prazo definido, que é até 3 dias após o evento ocorrido. Diferente da métrica anterior, esta mostra o nível de aderência à regra de governança e permite identificar casos que extrapolam o limite aceitável.

**Metas:**

No primeiro ciclo de desenvolvimento, estabelece-se que 85% dos registros devem ser disponibilizados no sistema em até 3 dias após a coleta do evento. Essa meta poderá ser ajustada progressivamente, conforme melhorias na automação do pipeline de ingestão e no processo de coleta em campo.

**KPI's relacionados:**

* **KPI 1 - Tempo médio (em dias) para atualização de registros:** O objetivo deste KPI será indicar a eficiência do fluxo entre coleta em campo e ingestão no DW. Dessa maneira, o indicador medirá a diferença média entre a data de ocorrência do evento (ex.: colheita) e a data em que esse registro é refletido no DW.

* **KPI 2 - Porcentagem (%) de registros dentro do SLA de 3 dias:** O objetivo deste KPI será indicar o nível de aderência ao prazo definido, apresentando a tempestividade dos dados disponíveis para análise. Dessa maneira, o indicador medirá a proporção de registros que foram atualizados no DW em até 3 dias após a ocorrência do evento.

**Rastreabilidade:**

Os logs de ingestão do pipeline ETL e os metadados armazenados no DW registrarão:
- data e hora da coleta do dado
- data e hora da sua inserção no sistema
- responsável pela inserção 

Com isso, será possível identificar gargalos de tempo no processo (ex.: atrasos recorrentes em determinados módulos ou consultores) e avaliar a confiabilidade temporal dos dados utilizados em relatórios e dashboards.

**Ações Corretivas:**

* **Automatizado (TI Terceirizado):** será realizado o monitoramento em tempo real de atrasos via dashboards operacionais. Registros que excederem o SLA serão automaticamente sinalizados no DW, ficando bloqueados para uso em análises até revisão.

* **Assistido (time técnico CESB):** os coordenadores técnicos deverão revisar os módulos ou consultores que apresentarem maior índice de atraso, priorizando correções e adotando ações de comunicação interna para reforçar o cumprimento dos prazos.

* **Manual (CESB + produtores/consultores):** em casos recorrentes de atraso, o time técnico da CESB entrará em contato diretamente com os produtores ou consultores responsáveis, reforçando a importância da atualização tempestiva. A TI terceirizada dará suporte caso seja identificada falha no pipeline.

**Alinhamento com frameworks:**

* **DAMA-DMBOK:** Este framework reconhece a atualidade (ou tempestividade) como fundamental para que os dados apoiam decisões em tempo adequado, refletido no SLA definido de 3 dias.

* **DCAM:** Orienta a adoção de indicadores que evidenciem a importância de dados atualizados, além de apoiar ações corretivas com foco em priorização.

## 2.4. Consistência

Neste projeto, a consistência refere-se ao grau em que os dados mantêm coerência lógica entre si e respeito às regras de negócio definidas. Assim, a consistência verifica se não existem contradições dentro de um mesmo registro ou entre registros relacionados. No contexto deste projeto para o CESB, a falta de consistência pode ser visualizada no seguinte exemplo: uma área cultivada maior que a área total da fazenda. 

**Mensuração:**

A  consistência será monitorada por meio de duas práticas complementares: 

1. **Validação cruzada de regras de negócio:** será aplicada verificações automáticas que garantem coerência entre as variáveis relacionadas (ex.: área cultivada maior que a área total ou quantidade de adubo coerente com a análise do solo). 

2. **Detecção de conflitos entre os módulos:** análise de divergências entre o módulo do sistema (ex.: módulo de correção do solo informa a ausência de gessagem, mas o módulo de adubação registra a aplicação de gesso). 

**Metas:**

No primeiro ciclo de desenvolvimento, estabelece-se que pelo menos 85% dos registros devem estar livres de inconsistências internas ou entre os módulos. Esse percentual será progressivamente elevado até atingir 95% de consistência, conforme os mecanismos de validação estiverem sendo aprimorados. 

**KPI's relacionados:**

* **KPI 1 - Porcentagem (%) de registros consistentes nas regras de negócio:** O objetivo deste KPI é indicar o nível de aderência dos registros às regras de coerência definidas. Dessa forma, o indicador medirá a proporção de registros que não apresentam conflitos internos (ex.: áreas, doses, cultivares). 

* **KPI 2 - Taxa de registros sinalizados por conflitos entre módulos:** O objetivo deste KPI é indicar o nível de risco causado por divergências entre módulos. Assim, o indicador medirá a proporção de registros que apresentam informações contraditórias em diferentes módulos do sistema (ex.: adubação x análise do solo). 

**Rastreabilidade:**

No DW, cada regra de consistência aplicada gerará logs  de validação, de modo a registrar:
- quais regras foram aplicadas ao dado em questão
- se o registro foi atendeu ou não às regras de consistência
- em qual módulo ocorreu a inconsistência 

Com isso, será possível identificar não apenas se houve inconsistência, mas também em qual ponto do processo ela ocorreu, permitindo a rastreabilidade do problema e maior precisão na correção.

**Ações Corretivas:**

* **Automatizado (TI Terceirizado):** será implementado regras de consistência diretamente no ETL, sinalizando e bloqueando registros que violam restrições lógicas.

* **Assistido (time técnico CESB):** os dashboards internos destacarão as inconsistências mais recorrentes, cabendo ao time técnico revisar e aprovar correções manuais em registros críticos.

* **Manual (CESB + produtores/consultores):** em casos de inconsistências não solucionáveis automaticamente, o time técnico do CESB entrará em contato com produtores ou consultores para validação das informações, garantindo a integridade dos dados. 

**Alinhamento com frameworks:**

* **DAMA-DMBOK:** Define consistências como a coerência lógica entre os dados relacionados e, dentro deste projeto, isso é tratado com validações cruzadas e detecção de conflitos entre os módulos. 

* **DCAM:** Reforça a importância de registrar e rastrear violações de regras e, neste projeto, os logs do DW documentarão se o registro atendeu ou não as regras aplicadas. 

## 2.5. Unicidade

Neste projeto, a unicidade refere-se ao grau em que os registros estão livres de duplicidade dentro do banco de dados, ou seja, cada inscrição, produtor ou área cultivada deve ser representada apenas uma vez, evitando redundâncias que possam distorcer análises ou relatórios. No contexto deste projeto para o CESB, um exemplo de falhas na unicidade pode ser o mesmo produtor inscrito mais de uma vez na mesma safra com dados idênticos. 

**Mensuração:**

A unicidade será monitorada por meio de duas práticas principais: 

1. **Identificação de duplicatas via chaves compostas:** será realizada a combinação de atributos únicos (ex.: CPF do produtor + ID da inscrição) para verificar se há repetição de registros idêntico no sistema.

2. **Verificação de duplicidade lógica:** será realizada análises de registros que não são idênticos em todos os campos, mas representam a mesma entidade (ex: área de cultivo registrada duas vezes com nomes diferentes)

**Metas:**

No primeiro ciclo de desenvolvimento, estabelece-se que 95% dos registros principais (como inscrição, área de cultivo e auditoria da colheita) devem ser únicos no banco de dados. Para entidades secundárias, admite-se até 1% de duplicidade quando estas representarem práticas legítimas de manejo, dado que repetições podem refletir a realidade da cultura.

**KPI's relacionados:**

* **KPI 1 - Taxa de duplicidade em registros principais:** O objetivo deste KPI é indicar a confiabilidade da base no que se refere a entidades únicas (produtores, áreas, auditorias, etc). Assim, este indicador medirá a proporção de registros duplicados identificados em entidades principais, considerando chaves compostas (ex.: CPF produtor + ID da inscrição).

* **KPI 2 - Número médio de duplicatas em entidades secundárias:** O objetivo deste KPI é indicar o impacto de redundâncias em registros não principais, como aplicações de insumos ou informações complementares. Assim, este indicador medirá a quantidade média de registros repetidos por safra ou módulo, permitindo identificar pontos críticos de duplicidade. 

**Rastreabilidade:**

No DW, cada rotina de deduplicação armazenará metadados que registram:
- a chave composta utilizada para detecção do dado duplicado
- o número de duplicatas encontradas
- se o registro foi considerado único ou duplicado

Dessa forma, será possível identificar onde ocorreu a duplicidade para priorizar, de forma mais assertiva, o método e tempo de correção. 

**Ações Corretivas:**

* **Automatizado (TI Terceirizado):** será implementado rotinas de deduplicação no ETL, com bloqueio de registros duplicados em entidades principais e mesclagem automática em casos simples. 

* **Assistido (time técnico CESB):** os dashboards internos apresentarão estatísticas de duplicidade, cabendo ao time técnico validar casos de duplicidade lógica (ex.: dois registros que representam a mesma área com nomes diferentes).

* **Manual (CESB + produtores/consultores):** em situações complexas, como duplicidade recorrente de erro de inscrição, o time técnico do CESB entrará em contato com produtores ou consultores para validar qual registro deve ser mantido. 

**Alinhamento com frameworks:**

* **DAMA-DMBOK:** Estabelece unicidade como a ausência de duplicidade nos registros, refletida no uso de chaves compostas e análises de duplicidade lógica. 

* **DCAM:** Destaca a importância de accountability e mecanismos de deduplicação e, neste projeto, isso será implementado com responsabilidades dividas (TI terceirizado, time técnico CESB e produtores e consultores)


Portanto, por meio dos atributos de qualidade definidos acima — acurácia, completude, atualidade, consistência e unicidade — é possível garantir a confiabilidade dos dados, que não será tratada como atributo isolado, mas sim como resultado integrado do monitoramento e governança aplicados a cada dimensão de qualidade.

# 3. Gestão de Metadados e Catálogo de Dados

A gestão de metadados e a criação de um catálogo de dados estruturados são práticas fundamentais para garantir a reutilização, rastreabilidade e a descoberta no ambiente de dados do CESB. Isso significa não apenas organizar tabelas e colunas, mas também fornecer contexto, como a definição de cada campo, fonte de origem, periodicidade de atualização e sensibilidade da informação.

Vale destacar que, atualmente - conforme descrito no arquivo `docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md` - o CESB não possui um catálogo de dados formalizado nem metadados estruturados, o que dificulta a rastreabilidade, a padronização e a reutilização das informações. Idealmente, todos os dados do DW, dashboards e fontes de origem deveriam ser organizados e documentados seguindo boas práticas de governança, garantindo transparência, consistência e controle sobre o uso das informações. Portanto, abaixo será apresentada uma estratégia de catalogação dos dados e metadados obrigatórios para as tabelas de fato, dimensão e medida.

## 3.1. Estratégia de Catalogação dos Dados

Atualmente, o CESB organiza seus dados de forma descentralizada, utilizando **dumps brutos de banco de dados** e apoio em **planilhas manuais** para consultas e análises mais específicas, as quais são formuladas por uma equipe terceirizada de TI. Dessa maneira, a proposta deste projeto é evoluir para uma abordagem mais estruturada e tecnológica:

* Camada de documentação técnica: toda a modelagem e funcionamento do DW será registrada em um repositório do GitHub, entregue ao CESB ao final do projeto. Esse repositório conterá scripts, dicionário de dados e instruções de versionamento, garantindo rastreabilidade e reuso. 

* Camada de integração e governança (DW): O DW será a camada intermediária entre os dados brutos presentes em planilhas e as visões de negócios do CESB. É nele que ocorre a aplicação do processo de ETL, armazenados os metadados obrigatórios e controladas as versões, de modo a garantir a consistência e a padronização antes da disponibilização em relatórios. 

* Camada de catalogação para negócios: os dados serão disponibilizados em Power BI, o qual funcionará como um catálogo interativo e intuitivo para o time de negócios. É válido destacar que, conforme foi acordado com o parceiro CESB, o foco deste projeto no que tange a Power BI será nas visões dos módulos de tecnologia e de Colheita e Custos, considerados estratégicos para esta fase do projeto. Essa camada permitirá relatórios interativos, descobertas facilitadas dos campos e melhor compreensão geral dos dados.

O objetivo final é migrar do modelo atual, baseado em dumps e planilhas isoladas, para uma arquitetura mais integrada que combine a documentação técnica versionada (GitHub), governança centralizada no DW e catálogo de dados acessível em Power BI. 

## 3.2. Metadados Obrigatórios 

Para promover a reutilização, rastreabilidade e descoberta dos dados, estabelecemos um conjunto de metadados obrigatórios que deverão ser registrados em cada objeto do DW. Esses metadados são as informações sobre os dados (não os dados em si) e garantem que os usuários técnicos e de negócio compreendem corretamente a origem, o significado e o uso de cada tabela, dimensão e medida. 

Além disso, em alinhamento com as práticas reconhecidas nos frameworks DAMA-DMBOK e DCAM, os metadados também atuarão como ponto de integração com Política de Qualidade de Dados definida no tópico 2 deste documento. Isso significa que atributos de qualidade como acurácia, completude, consistência, atualidade e unicidade poderão ser refletidos no catálogo como indicadores associados a cada tabela ou medida, permitindo que os usuários não apenas saibam “o que é o dado”, mas, também, “qual é a sua qualidade” em determinado ciclo. 

Dessa forma, o catálogo deixa de ser apenas um inventário técnico e passa a ser também uma ferramenta estratégica de governança, apoiando o CESB a tratar seus dados como ativos organizacionais de alto valor.

### 3.2.1 Metadados Obrigatórios para Tabelas de Fato

As tabelas de fato reúnem as medições quantitativas relacionadas a eventos (ex.: produtividade, custos de colheita). Para cada tabela de fato, devem conter os seguintes metadados:

* **Nome da tabela:** corresponde ao identificador único no DW (ex.: `fato_produtividade`) 

* **Granularidade:** corresponde ao nível de detalhe da tabela (ex.: safra por área auditada). Esse metadado é crucial para definir a unidade mínima de análise. 

* **Medidas principais:** correspondem às colunas quantitativas que podem ser agregadas (ex.: `produtividade_sc`, `area_ha`, etc).

* **Fonte dos dados:** corresponde à origem primária da informação (ex.: `sistema de inscrição do CESB`, `auditoria da colheita`, `planilhas técnicas`).

* **Periodicidade da carga:** corresponde à frequência com que a tabela é atualizada no DW, no caso do CESB, predominantemente anual por safra. 

* **Classificação:** corresponde à categoria atribuída ao objeto no DW, podendo ser Público, Interno, Confidencial ou Sensível (o plano desse tipo de classificação está presente no tópico 4). 

### 3.2.2 Metadados Obrigatórios para Medidas de Fato

As medidas representam os indicadores numéricos que serão analisados no DW e que estão presentes na tabela de fato. Cada medida deve conter os seguintes metadados:

* **Nome da medida:** corresponde ao identificador da coluna (ex.: `produtividade_sc`);

* **Definição de negócio:** corresponde à explicação sobre como a medida deve ser interpretada (ex.: “Produtividade medida em sacas de 60kg por hectare”).

* **Unidade de medida:** corresponde à unidade associada (ex.: sc por ha).

* **Fonte de origem:** corresponde de onde vem a informação (ex.: auditoria de colheita, inscrição do produtor). 

* **Periodicidade de atualização:** corresponde à quando a medida é recalculada (ex.: safra anual). 

* **Classificação:** corresponde à categoria atribuída ao objeto no DW, podendo ser Público, Interno, Confidencial ou Sensível (o plano desse tipo de classificação está presente no tópico 4). 

### 3.2.3 Metadados Obrigatórios para Tabelas de Dimensão 
As dimensões fornecem contexto descritivo para as tabelas de fato (ex.: produtor, área, insumos, tecnologia utilizada). Para cada dimensão, devem conter os seguintes metadados:
* **Nome da dimensão:** corresponde ao identificados único no DW (ex.: `dim_produtor`).

* **Descrição da dimensão:** corresponde à explicação em linguagem de negócio (ex.: “Contém informações cadastrais dos produtores participantes do Desafio de Máxima Produtividade”). 

* **Chave primária:** corresponde ao campo que garante a unicidade e relaciona a dimensão às tabelas de fato (ex.: `id_produtor`).

* **Chave natural (quando aplicável):** corresponde ao identificador do negócio vindo do sistema fonte (ex.: `CPF` ou `código de inscrição`). 

* **Atributos principais:** corresponde às colunas descritivas relevantes para análise (ex.: `nome do produtor`, `município`, `auditoria técnica`). 

* **Fonte dos dados:** corresponde à origem da informação (ex.: `cadastro no sistema de inscrição CESB`, `auditoria técnica`). 

* **Periodicidade de atualização:** corresponde à frequência esperada de atualização da dimensão (ex.: `estática`, `anual por safra`).

* **Classificação:** corresponde à categoria atribuída ao objeto no DW, podendo ser Público, Interno, Confidencial ou Sensível (o plano desse tipo de classificação está presente no tópico 4). 

### 3.2.4 Preenchimento dos Metadados

No contexto deste projeto, o preenchimento dos metadados será realizado de forma manual, por meio da documentação técnica mantida em repositório GitHub e refletida também nas visões de negócio disponibilizadas em Power BI. Essa abordagem garante que, mesmo em um ambiente acadêmico e com restrições de tempo de desenvolvimento do projeto, os dados sejam acompanhados de suas descrições, origens e classificações de forma organizada e acessível. 

Reconhecemos, entretanto, que este modelo manual exige cuidados e pode tornar-se um gargalo em ambientes de produção mais complexos. Por isso, como recomendação de melhoria futura, além do escopo deste projeto, sugere-se a adoção de ferramentas de catalogação automática de metadados. Essas ferramentas, como DataHub, possibilitam a leitura automática da estrutura do DW e integração com pipelines de dados, reduzindo o esforço manual e aumentando a rastreabilidade em tempo real.  

## 3.3. Procedimentos e Atualização e Versionamento 

Para garantir a governança, rastreabilidade e evolução controlada do ambiente de dados do CESB, foram definidos os procedimentos específicos de atualização e versionamento dos metadados e do catálogo de dados da seguinte maneira:

* **Repositório técnico (GitHub):** Todo o código do DW (scripts de criação de tabelas, processos ETL, dicionário de dados) será versionada por meio de um repositório do GitHub, o qual o time do CESB terá acesso. Ademais, as alterações consideradas relevantes (ex.: inclusão de nova dimensão, mudança em medida, ajustes de periodicidade) deverão ser documentadas em commits claros, vinculados a pull requests. Portanto, esses itens acima permitirá consultar o histórico de mudanças e recupere as versões anteriores quando necessário.

* **Data Warehouse (DW):** No DW, os metadados obrigatórios (como nome, definição, fonte, periodicidade, sensibilidade, etc) serão atualizados sempre que houver inclusão, exclusão ou modificação de tabelas, dimensão ou medidas. Ademais, o DW armazenará logs de carga e versionamento, garantindo que cada atualização de dados esteja associada a uma versão do esquema. 

* **Camada de negócios (Power BI):** O catálogo de dados exposto no Power BI refletirá as definições técnicas e de negócio atualizadas no DW. As alterações em campos, medidas ou visualizações serão implementadas pelo time técnico e o time de negócio será comunicado por meio de registros de versão ou notas de atualização. Dessa forma, garante-se que os usuários tenham clareza sobre mudanças ocorridas nos relatórios. Importante ressaltar que, neste projeto, o foco será nas visões dos módulos de Tecnologia e de Colheita e Custos, considerados estratégicos para esta fase. 


## 3.4. Exemplo de Cátalogo de Dados 

A tabela abaixo exemplifica os metadados documentados para a tabela de `fato_produtividade` do DW do CESB. O preenchimento e a manutenção desses metadados é de responsabilidade do time técnico, enquanto o time de negócios terá acesso às informações já catalogadas por meio de relatórios no Power BI.  Assim, abaixo deixaremos dois exemplos de como será nosso catálogo de dados:=.

### 3.4.1 Exemplo de Catálogo de Dados de uma Tabela Fato: `fato_inscricao`

| Nome da medida | Definição de negócio | Unidade | Fonte de origem | Periodicidade de atualização | Classificação |
|----------------|----------------------|---------|------------------|------------------------------|--------------|
| produtividade_final_sc_por_ha | Produtividade final da inscrição, calculada em sacas de 60 kg por hectare, após consolidação dos dados de colheita. | sc/ha | Auditoria de colheita + inscrição (consolidação DW) | Anual (por safra) | Interno |
| custo_producao_reais_ha | Custo total de produção por hectare associado à inscrição (insumos, mecanização, mão de obra etc.). | R$/ha | Planilhas/módulo de custos + consolidação no DW | Anual (por safra) | Confidencial |
| valor_medio_venda | Preço médio de venda da produção associado à inscrição (padrão CESB: por saca de 60 kg; ajustar se a fonte usar outra un.). | R$/sc | Inscrição/Área Inscrita (formulários CESB) | Anual (por safra) | Interno |
| total_area_cultivada_soja_propriedade | Soma das áreas (em hectares) cultivadas com soja na propriedade vinculada à inscrição, na safra de referência. | ha | Inscrição/Propriedade (formulários CESB) | Anual (por safra) | Interno |
| area_agricultavel_propriedade | Área total agricultável (em hectares) da propriedade vinculada à inscrição, na safra de referência. | ha | Inscrição/Propriedade (formulários CESB) | Anual (por safra) | Interno |
| area_cultivada_soja_propriedade | Área (em hectares) efetivamente cultivada com soja na propriedade vinculada à inscrição, na safra de referência. | ha | Inscrição/Propriedade (formulários CESB) | Anual (por safra) | Interno |

### 3.4.2 Exemplo de Catálogo de Dados de uma Tabela Dimensão: `dim_inscricao`

| Nome da dimensão | Descrição da dimensão | Chave primária | Chave natural (quando aplicável) | Atributos principais | Fonte dos dados | Periodicidade de atualização | Classificação |
|---|---|---|---|---|---|---|---|
| `dim_inscricao` | Cadastro central da **inscrição** no Desafio; conecta produtor, consultor, propriedade, área inscrita e módulos temáticos (gleba, adubação, agroquímicos, auditoria, etc.). | `inscricao` (integer) | `inscricao` (identificador da inscrição no sistema fonte CESB) | **Descritivos:** `bd_origem`, `data_ultima_edicao`, `safra`, `categoria`, `nacional`, `regional`, `estadual`, `titulo`, `patrocinador`, `situacao_inscricao`, `area_media_auditada`. **FKs:** `area_inscrita_id`, `propriedade_id`, `produtor_id`, `consultor_id`, `auditoria_id`, `gleba_id`, `doencas_id`, `correcao_solo_gessagem_id`, `implantacao_agricola_id`, `tratamento_semente_id`, `adubacao_id`, `agroquimicos_id`, `tecnologias_id`, `plantadeira_id`, `pulverizador_id`, `colhedora_id`, `historico_produtividade_id`, `medicao_id`, `sementes_id`, `pesagem_id` | Sistema de inscrição do CESB (negócio) + arquivos/dumps operados pela TI terceirizada (técnico) | **Anual por safra**, com **correções ad hoc** (status/vínculos) | **Sensível** (referencia pessoas físicas via `produtor_id`/`consultor_id`) |

# 4. Classificação de Dados e Proteção

A classificação e a proteção de dados são duas etapas fundamentais para assegurar a conformidade com a LGPD (Lei Geral de Proteção de Dados) e com boas práticas de governança da informação. No contexto do CESB, isso significa definir claramente quais dados podem ser utilizados de forma pública, quais devem ser restritos e quais exigem controles adicionais por envolverem informações pessoais ou estratégicas. 

Vale destacar que, atualmente - conforme descrito no arquivo `docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md` -  o CESB não possui em sua rotina organizacional alguma diretriz clara e definida de classificação dos dados e a proteção deles, fazendo com que a governança de dados seja manual e com pontos críticos de falha de segurança. Nesse sentido, este projeto tem como objetivo criar um plano estruturado para identificar, classificar e tratar informações conforme seu grau de criticidade. Esse plano é fundamental para garantir conformidade com normas como a LGPD, além de assegurar transparência e confiança no uso dos dados. A seguir, apresentamos uma proposta que organiza a classificação das informações, define exemplos de aplicação e descreve os controles técnicos e organizacionais associados.

## 4.1 Categoria dos Dados

Dentro deste projeto será adotado quatro categorias de classificação, conforme a seguir:

* **Dados públicos:** correspondem às informações de livre acesso, cuja divulgação não gera riscos (ex.: relatórios consolidados de produtividade média por região, estatísticas agregadas do desafio). 

* **Dados internos:** correspondem às informações de uso restrito ao CESB e parceiros técnicos, que não expõem dados pessoais (ex.: custos médios de produção por safra, produtividade média por categoria de concurso). 

* **Dados confidenciais:** corresponde às informações cujo uso é restrito a times específicos, pois podem gerar impacto estratégico ao CESB (ex.: metodologias de auditoria). 

* **Dados sensíveis (LGPD):** correspondem aos dados pessoais que identificam ou podem identificar diretamente um indivíduo (ex.: nome do produtor, CPF, data de nascimento). 


Para que essa classificação seja exibida corretamente dentro do DW, este projeto seguirá este planejamento:

* Cada tabela/dimensão do DW terá um metadado de classificação do dado, associado a ela e a seus atributos. Ele funcionará da seguinte forma: campo `classificação` = `Público`/`Interno`/`Confidencial`/`Sensível`. 

* Esse metadado será mantido no dicionário de dados (GitHub) e refletido também nas visões do DW acessíveis no Power BI. 

* Dados classificados como sensíveis ou confidenciais serão armazenados no DW, mas passarão por regras que evitem sua exposição direta no Power BI, como mascaramento de identificadores pessoais (ex.: `CPF`, `nome`) ou agregação de valores estratégicos. Dessa forma, mesmo sem mecanismos avançados de controle de acesso nesta fase, já reduzimos o risco de exposição. Como recomendação de melhoria futura, além do escopo atual, sugere-se a adoção de RBAC (Role-Based Access Control), garantindo que apenas perfis autorizados acessem dados confidenciais em nível de detalhe.

* Dados internos e públicos poderão ser consumidos em relatórios gerais, sendo que os públicos podem inclusive ser exportados e divulgados sem risco.

## 4.2 Critérios de Classificação 
Para garantir consistência na aplicação das categorias definidas anteriormente (Público, Interno, Confidencial e Sensível), este projeto estabeleceu os critérios de classificação que serão apresentados abaixo. Cada critério orienta como os metadados de classificação serão distribuídos no DW, refletindo no catálogo técnico (GitHub) e nas visões de negócio (Power BI):

1. **Natureza do Dado:** Refere-se ao tipo de informação que o dado representa no contexto, por exemplo:
    * Dados pessoais como `nome_produtor` ou `CPF` serão classificados como Sensíveis 
    * Dados estratégicos como de auditoria serão classificados como Confidenciais 
    * Dados operacionais de produção, mas não pessoais, como `area_cultivada_soja_propriedade`, serão classificados como Interno e serão utilizados dentro da gestão técnica do CESB
    * Dados estatísticos agregados como `produtividade_final_sc_por_ha` serão classificados como públicos 

2. **Risco de Exposição:** Avalia o impacto caso o dado seja acessado indevidamente, por exemplo:
    * Se a exposição indevida compromete a privacidade de indivíduos (produtores/consultores), esse dado será considerado como Sensível 
    * Se a exposição indevida compromete a estratégia do CESB (metodologias de auditoria), esse dado será considerado como Confidencial 
    * Se a exposição afeta apenas a operação interna, mas não gera impacto estratégico (como `area_agricultavel_propriedade`), esse dado será considerado como Interno
    * Se a exposição não gera riscos, por já estar em nível agregado, esse dado será classificado como Público 

3. **Finalidade de Uso:** Considera o motivo para que o dado será utilizado dentro do DW e do Power BI, por exemplo: 
    * Dados utilizados em auditorias de campo que precisam estar completos e detalhados, serão classificados como Interno ou Confidencial, dependendo do nível de detalhe
    * Dados que só podem ser utilizados para fins de auditoria e conformidade, nunca para relatórios * públicos, serão classificados como sensíveis
    * Dados usados em relatórios internos de gestão agrícola serão considerados dados Internos
    * Dados que são utilizados em relatórios públicos de boas práticas agrícolas devem ser anonimizados ou agregados serão classificados como Público

4. **Grau de Agregação:** Determina se o dado está em nível individual (micro) ou consolidado (macro), de modo a influenciar diretamente a sua classificação. Uma regra geral que foi utilizada neste projeto é que: quanto mais granular, maior risco, logo a classificação tende a ser sensível, confidencial ou interno. Quanto mais agregado, menor o risco, logo tende a ser público. Exemplos:
        * Nível individual: `area_cultivada_soja_propriedade`, que é um dado Interno, uma vez que detalha a propriedade, mas não é um dado pessoal direto.
        * Nível individual + pessoal: `nome_produtor`, `CPF`, que são dados Sensíveis, uma vez que identificam diretamente o indivíduo.
        * Nível individual + estratégico: `custo_producao_reais_ha` que é um dado considerado confidencial, uma vez que pode expor vantagem competitiva 
        * Nível consolidado: `produtividade média por estado` ou `custo por safra` são dados considerados como público, uma vez que não apresenta riscos significativos nem para o CESB e nem para o produtor. 

## 4.3. Controles Técnicos e Organizacionais

A aplicação das categorias de classificação dos dados exige controles específicos, tanto técnicos (no DW, ETL e Power BI) quanto organizacionais (papéis, processos e responsabilidades). No contexto do CESB, os controles serão aplicados conforme segue:

1. **Dados Públicos:**
    * Controles técnicos: publicados em nível agregado no Power BI, sem inclusão de dados pessoais ou estratégicos. Neste projeto, esse controle será priorizado para relatórios relacionados aos módulos de Tecnologia e Colheita e Custos, com evolução em ciclos futuros.
    * Controles Organizacionais: os dados serão acessíveis a todos os stakeholders do CESB (produtores, patrocinadores, parceiros). 

2. **Dados Internos:**
    * Controles técnicos: os dados serão armazenados no DW com metadado de classificação = Interno. Dessa forma, esses dados serão exibidos no Power BI e deverão ser utilizados apenas internamente. 
    * Controles organizacionais: os dados terão acesso restrito a colaboradores do CESB e, por isso, relatórios internos não são divulgados externamente. 

3. **Dados Confidenciais:**
    * Controles técnicos: os dados sinalizados no DW como confidenciais serão consolidados no ETL com marcação de logs e metadados. Assim, eles serão exibidos no Power BI apenas de forma agregada/anonimizada, sem detalhamento por produtor/propriedade. 
    * Controles organizacionais: os dados terão acesso restrito a coordenadores técnicos do CESB. O uso desses dados está condicionado a necessidades estratégicas, como análise de custo da produção. Dessa forma, recomenda-se o registro de acessos em auditoria interna numa futura implementação dentro deste projeto. 

4. **Dados Sensíveis (LGPD):**
    * Controles técnicos: os dados armazenados no DW serão mascarados no Power BI (podendo mostrar, por exemplo, apenas uma parte do nome e realizar a ocultação do CPF). Quando forem utilizados, devem sempre estar anonimizados ou agregados para relatórios.
    * Controles organizacionais: os dados terão acesso restrito ao time técnico responsável por auditorias e conformidade. Os produtores e consultores têm seus dados utilizados apenas mediante consentimento explícito. 

## 4.4 Registro de Consentimento e Rastreabilidade

O tratamento de dados pessoais e sensíveis no âmbito do CESB deve estar em conformidade com a LGPD. Para isso, o projeto estabelece mecanismos de registro de consentimento e rastreabilidade de acessos e uso de dados:

1. **Registro de Consentimento:**
    * Coleta: O consenstimento dos produtores e consultores será obtido no momento da inscrição do Desafio, por meio de formulários digitais que contenham cláusulas claras sobre o uso dos dados para fins de auditoria, pesquisa e análise. 
    * Armazenamento: nesta fase do projeto, o registro de consentimento não estará no DW. Ele será documentado e mantido em sistemas administrativos ou arquivos do CESB (ex.: formulários de inscrição e contratos).
    * Integração futura: recomenda-se que, em etapas futuras, esse consentimento seja refletido também no DW como metadado associado a `dim_produtor` e `dim_consultor`, permitindo vincular o status de consentimento aos relatórios.

2. **Rastreabilidade:** 
    * Logs no DW e ETL: cada operação de carga ou transformação manterá registros de data/hora, usuário responsável e tabela afetada, permitindo reconstituir o histórico do uso de dados sempre que necessário. 
    * Relatórios no Power BI: os dados sensíveis só serão exibidos quando houver consentimento registrado e em caso de extrema necessidade. Caso contrário, o dado será sempre e automaticamente mascarado ou excluído da visualização.
    * Auditoria de acessos: em ciclos futuros do projeto, recomenda-se que acesso aos dados Confidenciais e Sensíveis sejam registrados em logs de auditoria, vinculando cada consulta a um perfil de usuário. 

3. **Integração com a Governança de Dados:**
    * Os registros de consentimento e rastreabilidade estarão conectados aos metadados definidos no tópico 3. 
    * Essa integração garante que qualquer dado acessado no DW ou Power BI traga, além de sua definição e qualidade (tópico 2), também sua situação legal quanto ao uso e ao consentimento do titular. 

# 5. Segurança de Acesso aos Dados

A segurança e controle de acesso ao ambiente de dados do CESB são elementos essenciais para garantir a confidencialidade, integridade e disponibilidade das informações. Neste projeto, serão adotadas políticas de acesso, autenticação e proteção da informação que conciliam simplicidade de implementação com aderência às boas práticas de governança de dados.

Além disso, todas as políticas aqui descritas se apoiam diretamente nos pilares estabelecidos anteriormente: Qualidade de Dados (tópico 2), Gestão de Metadados (tópico 3) e Classificação e Proteção (tópico 4).

## 5.1. Perfis de Acesso

Os perfis de acesso ao DW e ao Power BI foram definidos de forma simples, mas claras, neste projeto, tomando como base as funções já existentes no CESB. Essa definição busca equilibrar a proteção das informações com a viabilidade técnica do projeto acadêmico.

* **Leitura (Read-Only):**
    * **Responsabilidade:** A principal responsabilidade será a  consulta e geração de relatórios no Power BI, sem possibilidade de alterar ou inserir dados.
    * **Público-alvo:** Este tipo de acesso será aplicado ao time de negócios, patrocinadores e produtores.
    * **Restrições:** Não terão acesso a dados sensíveis em nível detalhado. Informações pessoais e confidenciais serão exibidas apenas de forma mascarada ou agregada (conforme definido no tópico 4 de classificação).
    * **Rastreabilidade:** Cada relatório acessado poderá ser vinculado a um log de auditoria do Power BI (futuro). No escopo atual, a rastreabilidade estará registrada no DW em nível de carga e transformação (logs ETL).

* **Edição/Gravação (Write):**
    * **Responsabilidade:** A principal responsabilidade será a inserção, atualização e validação de dados no DW.
    * **Público-alvo:** Este tipo de acesso será permitido ao time técnico do CESB e à TI terceirizada, com o objetivo de validar cargas, corrigir inconsistências e aplicar regras de qualidade (tópico 2). Esse perfil garante que somente dados revisados avancem da camada Staging para Trusted.
    * **Rastreabilidade:** Todas as cargas e transformações realizadas por este perfil serão documentadas nos logs do ETL e versionadas no GitHub, permitindo reconstruir o histórico de alterações (ver tópico 3.3 e 6.1).

* **Administração:**
    * **Responsabilidade:** A principal responsabilidade será a gestão da infraestrutura do DW, pipelines de ETL, permissões de acesso e configuração de segurança.
    * **Público-alvo:** Este tipo de acesso será permitido apenas à equipe de TI terceirizada, para a riação de novos esquemas, manutenção de rotinas de backup, criptografia e monitoramento de performance.
    * **Rastreabilidade:** Mudanças administrativas relevantes (ex.: inclusão de nova dimensão ou ajuste em políticas de segurança) devem ser registradas no repositório GitHub como parte do versionamento técnico. 

Importante ressaltar que, apesar da gestão técnica da plataforma estar sob responsabilidade da TI terceirizada atualmente, a CESB deve manter acompanhamento ativo das operações, garantindo que decisões estratégicas e monitoramento de acessos não fiquem exclusivamente nas mãos do fornecedor. Essa segregação de papéis assegura que o controle de governança permaneça sob responsabilidade direta da CESB.

> Importante ressaltar que neste projeto, a diferenciação de perfis será tratada conceitualmente, como parte da governança planejada. Os cuidados com a proteção e segregação lógica dos dados serão devidamente considerados (ex.: dados sensíveis mascarados, confidenciais agregados), mas a implementação de autenticação diferenciada por login e permissões detalhadas não está no escopo técnico desta fase acadêmica.

## 5.2 Segregação por Camadas

Para simplificar a arquitetura e manter alinhamento às práticas de governança, o DW será organizado em três camadas:

1. **Staging (Bruta):** área temporária onde dados são carregados diretamente dos dumps e planilhas originais, sem transformação. Apenas a TI terceirizada terá acesso. Em relação à rastreabilidade, todos os carregamentos terão registros de data/hora e origem do arquivo, permitindo identificar de onde veio cada conjunto de dados.

2. **Trusted (Confiável):** camada resultante após o ETL, já com validações de qualidade aplicadas (ex.: checagem de acurácia, completude e consistência – ver tópico 2). Nessa etapa, os metadados definidos no tópico 3 são atribuídos aos dados. Em relação à rastreabilidade, os logs do ETL irão registrar as transformações aplicadas e o versionamento no GitHub garante histórico das mudanças estruturais. Isso permite reconstruir todo o caminho percorrido pelos dados até se tornarem “confiáveis”.

3. **Analytics (Análises):** camada consumida pelo Power BI, onde os dados são organizados em fatos e dimensões. Dados classificados como sensíveis ou confidenciais (tópico 4) são apresentados apenas de forma mascarada ou agregada. Em relação à rastreabilidade, os dashboards do Power BI exibem apenas dados já classificados e versionados, garantindo que qualquer métrica apresentada possa ser rastreada até sua tabela de origem no DW (via fato/dimensão vinculada).

Essa segregação garante que apenas dados de qualidade e devidamente classificados avancem para análises, reduzindo riscos e assegurando rastreabilidade.

## 5.3. Práticas de Segurança Aplicadas
As práticas de segurança observadas neste projeto buscam equilibrar simplicidade de implementação com alinhamento às boas práticas de governança de dados, considerando o contexto do CESB e as restrições de escopo acadêmico. Cada medida foi pensada para proteger não apenas os dados brutos, mas também os dados tratados e disponibilizados no DW e no Power BI.

**Criptografia em repouso (at rest):**

Todos os dados armazenados no DW — desde os dumps recebidos até as tabelas validadas em `Trusted` e `Analytics` — podem ser protegidos por mecanismos de criptografia nativa do banco de dados. Essa abordagem garante que, mesmo em caso de acesso indevido ao armazenamento físico, os dados não possam ser lidos diretamente. Nesta fase, não haverá gerenciamento manual de chaves de criptografia; recomenda-se, em ciclos futuros, a adoção de gestão centralizada de chaves para fortalecer ainda mais a segurança.

**Criptografia em trânsito (in transit):**

As conexões entre ETL > DW > Power BI poderão utilizar protocolos seguros (`SSL/TLS 1.2` ou superior), assegurando que dados em movimento não possam ser interceptados. Isso cobre tanto o carregamento inicial feito pela TI terceirizada quanto a consulta dos relatórios analíticos no Power BI.

**Backups periódicos:**

O DW poderá ter cópias de segurança geradas em cada ciclo de safra, armazenadas e geridas pela TI terceirizada. Esses backups terão prazo de retenção de 5 anos, em alinhamento ao ciclo de vida dos dados (tópico 6.1). Apenas administradores autorizados terão acesso a essas cópias, e, para reduzir riscos operacionais, será mantida pelo menos uma versão anterior ao último ciclo. Recomenda-se ainda que, em ciclos futuros, sejam realizados testes de restauração periódicos, assegurando que os backups não sejam apenas armazenados, mas também utilizáveis.

**Logs de auditoria:**

Todas as operações de carga e transformação (ETL) registrarão data, hora, tabela afetada e responsável, permitindo rastrear o ciclo de vida de cada dado. Além disso, os logs também contemplarão falhas de autenticação ou tentativas de acesso indevido, funcionando como evidência em auditorias internas e suporte à conformidade com a LGPD (tópico 4). Essa rastreabilidade conecta-se diretamente ao versionamento descrito no tópico 3.3, reforçando a integridade do ambiente.

Essas práticas complementam a Política de Qualidade (tópico 2) e a Gestão de Metadados (tópico 3), pois asseguram que qualquer dado no DW pode ser rastreado até sua origem e auditado em caso de falhas.

> Importante ressaltar que nem todos os itens acima serão implementados no projeto neste primeiro ciclo, devido ao escopo e tempo limitado de desenvolvimento. Porém, apesar de não serem implementados neste ciclo, esses mecanismos foram descritos para evidenciar alinhamento às boas práticas de segurança da informação e poderão ser incorporados pelo CESB em fases posteriores.

## 5.4 Mecanismos de Autenticação e Controle de Sessões 

A autenticação e o controle de sessões são mecanismos centrais de segurança, pois definem como os usuários acessam os dados e como suas atividades são registradas. Embora não estejam no escopo de implementação deste projeto acadêmico, sua definição aqui serve como guia para futuras fases de evolução do ambiente de dados do CESB.

1. **Autenticação Centralizada (contas institucionais CESB):**
    * Funcionamento: Todos os usuários acessariam DW e Power BI utilizando credenciais únicas vinculadas ao domínio institucional do CESB (ex.: usuario@cesb.org.br).
    * Benefício: Esta autenticação centralizada simplifica a gestão de acessos, reduz a chance de credenciais paralelas e garante rastreabilidade — toda ação realizada pode ser atribuída a uma conta oficial.
    * Rastreabilidade: Cada login será registrado com data, hora, IP e sistema acessado, permitindo auditoria completa em caso de incidente.

2. **Controle de Sessões (logout automático):**
    * Funcionamento: As sessões expiram automaticamente após um período de inatividade (ex.: 30 minutos). Caso o usuário precise continuar, deve autenticar-se novamente.
    * Benefício: Esta prática reduz o risco de uso indevido de sessões abertas em computadores compartilhados ou acessos esquecidos.
    * Rastreabilidade: Os logs serão registrados desde o início, encerramento e motivo do logout (expiração ou encerramento manual), criando histórico de sessões ativas.

3. **Políticas de Senhas Fortes:**
    * Funcionamento: As senhas devem ter no mínimo 8 caracteres, contendo letras maiúsculas, minúsculas, números e caractere especial. Recomenda-se também a troca periódica (a cada 90 dias).
    * Benefício: Esta política de senha fortifica a segurança, dificultando ataques de força bruta ou exploração de senhas simples.
    * Rastreabilidade: As falhas de login (ex.: 3 tentativas incorretas) serão registradas em log, permitindo detectar tentativas de invasão.

4. **Autenticação Multifator (MFA):** 
    * Funcionamento: Os usuários com perfil de administração ou gravação acessariam o sistema apenas após dupla validação (senha + código enviado por app autenticador ou SMS).
    * Benefício: Esta medida reduz drasticamente o risco de acesso não autorizado, mesmo em caso de vazamento de senha.
    * Rastreabilidade: Cada evento de autenticação MFA (sucesso ou falha) seria registrado, facilitando auditorias.

Um ponto a se considerar é sobre **como mitigar os riscos de engenharia social**, haja vista que o CESB, por lidar com dados de produtores e parceiros, é especialmente vulnerável a ataques de engenharia social (ex.: alguém tentando se passar por um produtor ou consultor para obter acesso a dados). Para mitigar esse risco, é possível considerar as seguintes medidas:
* **Treinamento contínuo:** usuários internos devem ser capacitados para identificar tentativas de phishing ou contatos suspeitos.
* **Política de confirmação dupla:** qualquer solicitação de alteração de credenciais ou permissões deve ser validada por mais de um responsável (ex.: TI terceirizada + coordenador técnico).
* **Rastreabilidade obrigatória:** todas as sessões de uso de dados sensíveis ou confidenciais devem ser registradas com logs detalhados (usuário, data/hora, tabela acessada, operação realizada). Esses registros devem ser auditados periodicamente.
* **Exemplo prático:** se um usuário acessa relatórios de produtividade vinculados a produtores específicos (dados sensíveis), o log deve registrar a consulta e o usuário responsável, permitindo identificar se houve acesso indevido.

É importante ressaltar que a terceirização atual de TI aumenta o risco de engenharia social, já que terceiros podem ser alvos para obtenção de acessos indevidos. Por isso, recomenda-se fortemente a segregação dos papéis técnicos e estratégicos: a TI terceirizada pode executar tarefas operacionais, mas o CESB deve sempre acompanhar, validar e ser o responsável final por acessos e operações em ambiente de produção.

> Importante ressaltar que os itens acima não necessariamente serão implementados no projeto neste primeiro ciclo, devido ao escopo e tempo limitado de desenvolvimento. Porém, apesar de não serem implementados neste ciclo, esses mecanismos foram descritos para evidenciar alinhamento às boas práticas de segurança da informação e poderão ser incorporados pelo CESB em fases posteriores.

# 6. Ciclo de Vida dos Dados
O ciclo de vida dos dados do CESB neste projeto cobre todas as etapas, desde a ingestão inicial até o descarte. Dessa forma, o objetivo é garantir que os dados sejam capturados, tratados, armazenados, usados, auditados, versionados e descartados de forma coerente com as políticas de qualidade (tópico 2), catalogação (tópico 3), classificação e proteção (tópico 4) e segurança (tópico 5).

## 6.1. Etapas do Ciclo de Vida
O ciclo de vida dos dados deste projeto é dividido em seis fases principais, cada uma com prazos definidos e mecanismos de controle que asseguram qualidade, rastreabilidade e proteção:

1. **Ingestão:** Momento em que os dados são capturados a partir dos sistemas de inscrição do Desafio, planilhas e dumps enviados pela TI terceirizada. Inicialmente, esses dados serão armazenados na camada Staging (bruta) do DW, sem nenhum tipo de transformação.
    * Prazo de retenção: até 30 dias nessa camada, apenas para conferência inicial. Após a validação, os dados são movidos para a próxima etapa ou descartados caso não sejam aproveitáveis.
2. **Validação e Transformação (ETL):** Nesta fase ocorre a aplicação das regras dos atributos de qualidade (acurácia, completude, consistência, atualidade e unicidade) definidos no tópico 2. Em seguida, os metadados obrigatórios destacados no tópico 3 são adicionados aos dados, garantindo rastreabilidade e padronização. Também ocorre a classificação automática dos dados nas categorias público, interno, confidencial ou sensível, conforme o modelo estabelecido no tópico 4. O resultado dessa etapa é o armazenamento na camada Trusted (confiável) do DW.
    * Prazo de retenção: registros de logs do ETL (data, hora, usuário, transformações aplicadas) são mantidos por 5 anos, acompanhando o ciclo de retenção do DW.
3. **Armazenamento e Uso:** Com os dados já tratados, classificados e confiáveis, eles passam a ficar disponíveis na camada Analytics, de onde são consumidos pelo Power BI. Nesta fase:
    * Dados sensíveis e confidenciais passam por mascaramento ou agregação antes da exibição.
    * As regras de acesso definidas no tópico 5 entram em vigor para restringir o consumo de acordo com o perfil de cada usuário.
        * Prazo de retenção: os dados permanecem na camada Analytics por 5 anos, garantindo que relatórios e análises possam ser acessados por períodos prolongados.

4. **Reuso e Compartilhamento:** Dados classificados como públicos podem ser reutilizados livremente em relatórios consolidados. Dados internos são utilizados apenas para relatórios internos de gestão técnica do CESB. Já os dados confidenciais e sensíveis só podem ser reaproveitados em análises específicas e restritas, com justificativa e seguindo as regras de governança estabelecidas. Em qualquer cenário, os metadados associados permanecem vinculados, garantindo que a origem, definição e classificação estejam sempre claras.
    * Prazo de retenção: o reuso respeita o ciclo de 5 anos, após o qual os dados são descartados ou anonimizados.

5. **Versionamento, Auditoria e Arquivamento:** 
    * Auditoria: cada carga de dados no DW gera registros com data, hora, tabela afetada e usuário responsável. Esses logs são mantidos por 5 anos e permitem reconstruir qualquer operação.
    * Versionamento: mudanças estruturais (inclusão de colunas, novas medidas, alteração de periodicidade) são controladas no GitHub, conforme os procedimentos descritos no tópico 3.3, garantindo histórico completo das versões do DW.
    * Arquivamento: dados consolidados e relatórios históricos permanecem no DW Analytics até 5 anos. Após esse prazo, são descartados logicamente, podendo ser anonimizados quando necessário para preservar séries históricas sem comprometer a privacidade.

6. **Retenção e Descarte:** Os dados brutos na camada Staging são descartados em até 30 dias. Já os dados validados (Trusted) e analíticos (Analytics) terão prazo de retenção de 5 anos, cobrindo o período histórico relevante do Desafio. Dados pessoais sensíveis, como nome e CPF, também seguem esse prazo, mas estão sujeitos a descarte imediato caso o titular revogue o consentimento, conforme previsto na LGPD (tópico 4.4). O descarte será feito de forma lógica, retirando o dado do DW ativo, mas preservando informações anonimizadas quando necessário para manter séries históricas.

Abaixo há um diagrama que exemplifica melhor esse ciclo de vida dos dados:

![Diagrama de Ciclo de Vida dos Dados](./images/ciclo-de-vida.png)

### 6.2.1 Fundamentação Legal dos Prazos de Retenção

Os prazos estabelecidos fundamentam-se nas seguintes bases legais:

- **Prazo de 5 anos para dados validados:** A LGPD (Artigo 16, incisos I e IV) permite a conservação de dados pessoais para cumprimento de obrigação legal/regulatória e para uso exclusivo do controlador, desde que anonimizados quando possível. Embora a lei não defina prazos específicos, o período de 5 anos está alinhado com práticas do setor financeiro (ex.: Resolução BCB nº 150/2021, que trata da guarda de informações por instituições reguladas) e também encontra respaldo em normas fiscais e tributárias (ex.: Código Tributário Nacional, art. 173 e 174, que estabelecem prazos prescricionais de 5 anos para constituição e cobrança de créditos tributários). Dessa forma, adota-se o prazo de 5 anos como período adequado para análises históricas e conformidade regulatória.
- **Dados de pesquisa:** O Artigo 16, inciso II da LGPD permite a conservação de dados para estudos por órgão de pesquisa, com a exigência de anonimização sempre que possível. Tal previsão assegura a legitimidade do uso de dados em projetos de caráter científico, estatístico e acadêmico.
- **Descarte em caso de revogação de consentimento:** O Artigo 15, inciso III da LGPD garante ao titular o direito de solicitar a eliminação de dados pessoais tratados com base no consentimento. Contudo, a exclusão não é absoluta: caso haja outra base legal que justifique a retenção (ex.: obrigação legal ou defesa em processos judiciais), o controlador poderá manter os dados pelo tempo necessário ao cumprimento dessas finalidades.


## 6.2 Regras de Reuso e Rastreabilidade
O reuso e a rastreabilidade dos dados são fundamentais para que o DW do CESB seja uma fonte confiável e auditável de informações. Essas regras garantem que qualquer dado consultado, seja em análises técnicas internas ou relatórios estratégicos, mantenha sempre seu contexto original, preservando a qualidade (tópico 2), os metadados associados (tópico 3) e a classificação de proteção (tópico 4). Abaixo terá um detalhamento de como o Reuso e a Rastreabilidade serão aplicadas neste projeto:

**Reuso:**
* Qualquer dado só poderá ser reutilizado em novos relatórios ou análises se mantiver os metadados originais que o qualificam — definição de negócio, fonte de origem, periodicidade de atualização e classificação (público, interno, confidencial ou sensível).
* O reuso também implica respeitar as camadas de acesso (tópico 5): dados brutos em Staging não podem ser usados diretamente em análises; apenas dados em Trusted ou Analytics, que já passaram por validações de qualidade, podem ser consumidos.
* Quando um campo for reutilizado em diferentes relatórios no Power BI, o mesmo conceito e definição de negócio deve ser aplicado, evitando interpretações divergentes (ex.: produtividade final sempre medida em sc/ha, e não em outro padrão).

**Rastreabilidade:**
* O pipeline de ETL manterá logs de data, hora, transformações aplicadas e responsáveis, de forma a reconstituir o ciclo de vida do dado.
* O versionamento do DW e dicionário no GitHub permitirá rastrear alterações estruturais (ex.: mudança em uma medida ou inclusão de uma dimensão).
* Os metadados obrigatórios registrados em cada tabela (fato ou dimensão) servirão como “ponto de controle”, permitindo entender não apenas de onde o dado veio, mas também como ele foi transformado ao longo do processo.

Um exemplo prático de rastreabilidade:
* Um campo de produtividade final (sc/ha) exibido em um dashboard do Power BI pode ser rastreado da seguinte forma: 
    * ```Formulário de inscrição do produtor → Auditoria da colheita (dados de campo) → ETL (regras de acurácia e consistência aplicadas) → dim_inscricao (vínculo ao produtor, área e safra) → fato_inscricao.produtividade_final_sc_por_ha → Camada Analytics (Power BI) → Dashboard consolidado```

Nesse fluxo, nota-se que a dimensão (`dim_inscricao`) atua como elo de contexto, conectando a produtividade do produtor à safra e demais entidades (propriedade, área, consultor). Assim, o usuário final tem a garantia de que o valor visualizado corresponde fielmente ao que foi declarado, auditado, transformado e armazenado.

# 7. Avaliação de Maturidade em Governança de Dados

A avaliação da maturidade em governança de dados realizada no contexto deste projeto permitiu identificar de forma clara o estágio atual do CESB e os avanços proporcionados pela solução desenvolvida. Considerando o [Modelo de Maturidade de Dados (MMD) da Administração Pública Federal](https://www.gov.br/governodigital/pt-br/infraestrutura-nacional-de-dados/maturidade-de-dados#:~:text=O%20que%20é%20o%20Modelo,ações%20para%20evolução%20da%20maturidade.), o CESB se encontra em um nível intermediário, entre 2 e 3, caracterizado por práticas fragmentadas de gestão de dados, ausência de um sistema centralizado e forte dependência de planilhas e dumps operados pela TI terceirizada. Essa situação evidencia limitações na padronização, falta de indicadores de qualidade, ausência de metadados formais e lacunas na proteção de dados pessoais, que ainda não atendem plenamente às exigências da LGPD. Em termos de resiliência, o CESB apresenta baixa capacidade de resistir a incidentes, detectar inconsistências em tempo hábil ou recuperar-se rapidamente de falhas.

O projeto, em contrapartida, eleva o nível de maturidade para o patamar 5, ao estruturar políticas formais de qualidade, implementar metadados obrigatórios e catálogo de dados versionado, classificar informações de acordo com critérios técnicos e legais, adotar mecanismos de segurança e segregação por camadas, além de formalizar todo o ciclo de vida dos dados, desde a ingestão até o descarte. Essa abordagem garante governança plena e mensurável, em conformidade com frameworks de mercado e com a LGPD, consolidando práticas de resiliência baseadas em três eixos: Resistir (prevenção de falhas e incidentes), Detectar (monitoramento contínuo e identificação precoce de anomalias) e Recuperar (planos de contingência, backup, versionamento e fluxos corretivos).

A tabela a seguir sintetiza a comparação entre a situação atual do CESB e a proposta do projeto:

| Dimensão                                            | CESB (Nível 2–3)                                                                                    | Projeto (Nível 5)                                                                                                                                                      |
| --------------------------------------------------- | --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Estrutura Organizacional da Governança de Dados** | Fragmentada, sem definição clara de papéis; dependência de TI terceirizada.                         | Estrutura definida com responsabilidades técnicas, versionamento em GitHub e integração entre negócio e TI.                                                            |
| **Atributos de Qualidade dos Dados**                | Sem indicadores formais; validações manuais e reativas.                                             | Políticas estruturadas com atributos (acurácia, completude, consistência, atualidade e unicidade), KPIs e metas progressivas.                                          |
| **Gestão de Metadados e Catálogo de Dados**         | Inexistência de metadados formais ou dicionário de dados estruturado.                               | Conjunto de metadados obrigatórios versionados, catálogo integrado (DW + GitHub + Power BI) e rastreabilidade ponta a ponta.                                           |
| **Classificação de Dados e Proteção**               | Dados pessoais coletados sem controles de mascaramento ou anonimização; LGPD aplicada parcialmente. | Classificação em quatro categorias (público, interno, confidencial, sensível), mascaramento de dados sensíveis, consentimento registrado e rastreabilidade de acessos. |
| **Segurança e Acesso aos Dados**                    | Backups simples, sem política de acesso estruturada; ausência de segregação por camadas.            | Criptografia em repouso e em trânsito, segregação por camadas (Staging, Trusted, Analytics), perfis de acesso diferenciados, logs de auditoria e MFA recomendado.      |
| **Ciclo de Vida dos Dados**                         | Não formalizado; retenção e descarte sem diretrizes claras.                                         | Ciclo completo (ingestão, validação, transformação, armazenamento, reuso, retenção e descarte) com prazos definidos, versionamento e auditoria contínua.               |
| **Avaliação de Maturidade em Governança**           | Nível intermediário (2–3), com práticas mínimas e ausência de padronização.                         | Nível 5, caracterizado por governança plena, métricas consolidadas, conformidade legal e impactos organizacionais claros.                                              |
| **Resistir**                                        | Poucos controles preventivos; vulnerabilidade a incidentes.                                         | Criptografia, segregação de camadas, políticas de qualidade, controles de acesso e classificação estruturada.                                                          |
| **Detectar**                                        | Anomalias e inconsistências detectadas apenas por verificações manuais.                             | Monitoramento contínuo via ETL, KPIs em tempo real, dashboards de auditoria e alertas de inconsistência.                                                               |
| **Recuperar**                                       | Backups básicos, sem plano de recuperação estruturado.                                              | Backups periódicos, versionamento em GitHub, fluxos corretivos automatizados/assistidos/manuais e descarte seguro com anonimização.                                    |

Assim, ao articular de forma explícita as táticas de **Resistir, Detectar e Recuperar**, o projeto reforça não apenas seu caráter técnico, mas também sua aderência a uma visão de governança resiliente e sustentável, transformando os dados do CESB em um ativo estratégico de alta confiabilidade.

## 7.1 Roadmap de Evolução da Maturidade (0-24 meses)

A partir deste projeto, os próximos passos para evoluir a maturidade do CESB são estruturados em fases, sempre considerando a limitação de equipe e recursos do CESB.

**Fase 0 — *Projeto Inteli (0-2 meses)***

* **Entregáveis:** DW operacional, ETL automatizado, dashboards Power BI, documentação GitHub.
* **Impacto:** demonstração de valor; identificação de principais falhas de qualidade; validação do modelo de camadas (Staging/Trusted/Analytics).

**Fase 1 — *3-6 meses (Rumo ao Nível 3)***

* **Governança:** formalizar papéis mínimos (Data Owner: Luiz Antonio, Data Steward: Lorena/João, Data Custodian: Ivã + TI terceirizada); criar comitê de dados mensal.
* **Metadados:** catálogo básico no GitHub (nome, definição, dono, periodicidade, classificação) para todas as tabelas do DW.
* **Qualidade:** medir 5 KPIs (acurácia ≥80%, completude ≥90%, consistência ≥85%, atualidade ≥85%, unicidade ≥95%).
* **Segurança:** criptografia em repouso; política de retenção (5 anos para dados validados, 30 dias para staging).
* **Cultura:** treinamento de 4h sobre DW e dashboards para equipe técnica.

**Fase 2 — *6-12 meses (Consolidação – Nível 4)***

* **Ciclo de vida:** automatizar fluxos de retenção/descarte; anonimização de dados pessoais conforme LGPD.
* **Qualidade:** validações automáticas no ETL; dashboard de qualidade em tempo real.
* **Interoperabilidade:** padronizar domínios (UF, município, glebas); API básica para consulta de dados agregados.
* **Ética:** revisar termos de consentimento; política de uso aceitável de dados.

**Fase 3 — *12-18 meses (Expansão – Nível 4-5)***

* **Dados Abertos:** publicar datasets agregados/anonimizados no site do CESB com glossário.
* **Decisão:** rituais trimestrais de revisão de dados com diretoria e patrocinadores.
* **Análises avançadas:** detecção automática de outliers; correlações com revisão ética.

**Fase 4 — *18-24 meses (Excelência – Nível 5)***

* **Inovação:** implementar alertas preditivos de qualidade; machine learning para detecção de anomalias.
* **Sustentabilidade:** arquitetura em nuvem; modelo de governança como serviço.
* **Liderança:** centro de excelência em dados; reconhecimento externo em governança.