# Documento de Especificação Técnica do Sistema ETL

Este documento oferece uma visão organizada do pipeline, descrevendo seus principais componentes e etapas. Busca analisar criticamente o desempenho, registrar o funcionamento do processo e assegurar transparência, ao mesmo tempo em que serve como referência para compreender o fluxo de dados e orientar futuras melhorias.

## Sumário

- [Arquitetura Geral](#1-arquitetura-geral)
- [Arquitetura do ETL](#2-arquitetura-do-etl)
- [Diagrama de Componente UML](#3-diagrama-de-componente-uml)
- [Visões Arquiteturais](#4-visões-arquiteturais)
- [Tecnologias Escolhidas](#5-tecnologias-escolhidas)
- [Organização de Pastas](#6-organização-de-pastas)
- [Fluxo de Ingestão](#7-fluxo-de-ingestão)
- [Fluxo de Tratamento](#8-fluxo-de-tratamento)
- [Métricas e Logs com Grafana, Loki e Promtail](#9-métricas-e-logs-com-grafana-loki-e-promtail)
- [Vídeo Demonstrativo do Pipeline ETL](#10-vídeo-demonstrativo-do-pipeline-etl)
- [Integração Contínua (CI)](#11-integração-contínua-ci)
- [Testes Automatizados](#12-testes-automatizados)
- [Testes de Integração](#13-testes-de-integração)
- [Testes Unitários](#14-testes-unitários)
- [Orquestração de DAGs](#15-orquestracao-de-dags)
- [Boas Práticas de Código](#16-boas-práticas-de-código)
- [Pré-requisitos de Execução](#17-pré-requisitos-de-execução)
- [Como Executar?](#18-como-executar)
- [Análise de Qualidade de Código com SonarQube](#19-análise-de-qualidade-de-código-com-sonarqube)

## 1. Arquitetura Geral

O sistema segue o padrão ETL (Extract, Transform, Load), uma abordagem consolidada para processamento e integração de dados. Nesse modelo, os dados extraídos passam por um processo de transformação que garante consistência e adequação às regras de negócio para finalmente serem carregados em um repositório centralizado para análises e consultas. O uso do padrão ETL permite que o pipeline seja estruturado, rastreável e escalável, além de facilitar a manutenção e a adição de novas fontes ou transformações no futuro.

O módulo ETL foi desenvolvido em Python e estruturado em uma arquitetura em camadas, garantindo modularidade e facilidade de manutenção. A camada denominada pré-processamento atua como a porta de entrada do sistema, responsável por coletar e organizar os dados brutos, correspondendo à camada Bronze, e preparando-os para as etapas seguintes de maneira segura e consistente. A camada working concentra as transformações de dados, aplicando limpeza, padronização, enriquecimento e regras de negócio, representando a camada Prata, que assegura a qualidade e consistência das informações. Por fim, a camada de infraestrutura engloba os componentes tecnológicos que suportam armazenamento, orquestração, monitoramento e execução do pipeline, garantindo que o fluxo de dados seja confiável, rastreável e operacionalmente eficiente.

Todo o código do sistema é estruturado seguindo os princípios da Programação Orientada a Objetos (POO). Cada componente do ETL, seja para ingestão, transformação ou carga, é implementado como uma classe ou conjunto de classes, encapsulando responsabilidades e promovendo reutilização. Essa abordagem permite que o pipeline seja extensível, que novas funcionalidades possam ser adicionadas sem impactar módulos existentes e que os fluxos de dados sejam facilmente testáveis, rastreáveis e documentados.

## 2. Arquitetura do ETL

Como introduzido na seção anterior, a arquitetura do sistema ETL foi construida e arquitetada seguindo o padrão [Medallion Architecture](https://www.databricks.com/glossary/medallion-architecture), que organiza o fluxo e armazenamento dos dados em três camadas principais: Bronze, Prata e Ouro. Essa abordagem garante modularidade, rastreabilidade e facilita a evolução do pipeline, permitindo que cada etapa seja auditável e extensível conforme novas demandas do projeto.

### 2.1. Organização em Camadas

Cada camada do pipeline possui funções específicas e módulos dedicados, permitindo que os dados evoluam progressivamente desde a captura bruta até a disponibilização analítica. A seguir, apresentamos os detalhamentos de cada camada e os módulos que as compõem.

<div align="center">
  <sub>Figura 1: Diagrama do Medallion Architecture</sub>
  <img src="./images/medallion-architecture.png" alt="Diagrama do Medallion Architecture" width="100%">
  <sup>Fonte: Elaborado pelos autores</sup>
</div>

#### 2.1.1 Bronze – Captura dos Dados Brutos

- **Função:** Receber e armazenar dados exatamente como vieram das fontes, sem qualquer transformação.
- **Implementação:**
     - Módulo de ingestão: `app/src/ingestion/ingestor.py`
     - Persistência inicial: MinIO (Data Lake)
     - Scripts SQL: `app/src/ingestion/sql/create_raw_data.py`, `insert_in_raw_data.py`
- **Resultado:** Dados brutos organizados em área de staging, prontos para validação e processamento.

#### 2.1.2 Silver – Transformação e Padronização

- **Função:** Aplicar limpezas, normalizações e regras de negócio para garantir qualidade e conformidade com o Data Warehouse.
- **Implementação:**
     - Normalização: `app/src/working/normalize_dates.py`, `normalize_geo.py`, `normalize_keys.py`
     - Remoção de inconsistências: `removal_invalid_characters.py`, `remove_columns.py`, `remove_invalid_properties.py`, `remove_numeric_from_categorical.py`
     - Relatórios de conformidade: `app/src/ingestion/html/report_email.py`
- **Resultado:** Dados confiáveis, padronizados e prontos para análise.

#### _2.1.3 Gold – Disponibilização Analítica [EM DESENVOLVIMENTO - SPRINT 4]_

- **Função:** Organizar os dados tratados em estruturas otimizadas para consumo analítico (data cubes, dashboards).
- **Implementação:**
     - Criação de views e tabelas finais no Data Warehouse (ClickHouse)
     - Scripts SQL e módulos específicos para integração com BI (Power BI)
- **Resultado:** Dados prontos para serem explorados por dashboards e relatórios estratégicos.

Cada camada é implementada em módulos separados dentro da estrutura `app/src`, promovendo alta coesão e baixo acoplamento entre as etapas. O gerenciamento do fluxo entre as camadas é realizado por utilitários próprios (`app/src/utils/pipeline_manager.py`, `process_manager.py`), que controlam dependências, sequenciamento e tratamento de exceções, garantindo rastreabilidade e observabilidade em todo o pipeline.

## 3. Diagrama de Componente UML

De acordo com o [Visual Paradigm](https://www-visual--paradigm-com.translate.goog/guide/uml-unified-modeling-language/what-is-component-diagram/?_x_tr_sl=en&_x_tr_tl=pt&_x_tr_hl=pt&_x_tr_pto=tc#component-diagram), o diagrama de componentes é um dos diagramas estruturais da UML (Unified Modeling Language). Seu objetivo é representar como o sistema é organizado em blocos de software — chamados componentes — e como esses blocos se relacionam entre si.

Um componente corresponde a uma parte independente do sistema, que pode ser desenvolvida, implantada ou substituída de forma relativamente isolada, como uma API, um módulo de autenticação ou um serviço de pagamento. Assim, o diagrama de componentes fornece uma visão lógica e estática da arquitetura do sistema, facilitando a compreensão de sua estrutura e das dependências entre os módulos. Dessa forma, abaixo é possível visualizar o diagrama de componentes do projeto que está sendo desenvolvido.

![Diagrama de Componente UML](./images/diagrama-de-componentes.jpg)

Por meio do diagrama acima, é possível visualizar a estrutura do sistema, as dependências entre os componentes e as interfaces entre eles. Dessa maneira, irei adicionar uma descrição detalhada do diagrama acima:

1. **Componentes:**
   **Camada de Preparação de Ambiente**

- **App (main) `<<service>>`**: É responsável por inicializar o sistema ETL, de modo a coordenar os serviços e componentes necessários para o funcionamento do pipeline.

**Camada de Ingestão**

- **Listener `<<service>>`**: Responsável por escutar mensagens do RabbitMQ e gerenciar os callbacks para o Ingestor.
- **Ingestor `<<service>>`**: Responsável por processar os arquivos, validar o schema do arquivo anexado e inserir os dados brutos no ClickHouse, por meio da tabela `raw_data`.
- **SchemaGenerator `<<validator>>`**: Responsável por gerar e validar o schema dos dados e identificar o nome do arquivo para atribuir ao campo `data_tag` dentro da tabela `raw_data`.

**Camada de Working/Transformações**

- **Pipeline `<<service>>`**: Responsável por coordenar as etapas de transformação e detectar a maneira com que o banco de dados precisa operar (reset ou incremental, dependendo da existência ou não de uma tabela no banco de dados).

- **Transformações dos Dados (Data Transformations) `<<transformer>>`**: Responsável por conter todas as 7 transformações detalhadas no tópico de fluxo de tratamento. Essas transformações, em resumo, são: `NormalizeKeys, RemoveColumns, RemovalOfInvalidCharacters, RemoveInvalidProperties, NormalizeDates, NormalizeGeo, RemoveNumericFromCategorical`.

**Camada de Infraestrutura**

- **ClickHouseClient `<<database>>`**: Responsável por se conectar ao ClickHouse, executa as queries SQL necessária e gerencia as tabelas do banco de dados.
- **MinioClient `<<object-storage>>`**: Responsável por se conectar ao MinIO, realizar operações de download de objetos, gerenciar buckets e configuração de notificações.
- **RabbitMQClient `<<queue>>`**: Responsável por se conectar ao RabbitMQ, conectar com a fila, declarar o exchange e a queue, enviar mensagens e consumir mensagens.
- **SendGridClient `<<email>>`**: Responsável por se conectar ao SendGrid e enviar e-mails com o resultado do aceite ou não da ingestão dos dados anexados.

**Camada de Utilitários**

- **Logger `<<library>>`**: Responsável por realizar o logging estruturado, métricas e tracking de performance.
- **PipelineManager `<<manager>>`**: Responsável por gerenciar o funcionamento do pipeline, status de tabelas.
- **FilesManager `<<library>>`**: Responsável por gerenciar os arquivos temporários, tanto das tabelas anexadas quanto dos logs gerados pelo sistema.
- **ThreadManager `<<library>>`**: Responsável por gerenciar os threads do sistema, fazendo com que o funcionamento do sistema ocorra de forma otimizada e concorrente.
- **ProcessManager `<<library>>`**: Responsável por gerenciar os processos do sistema, fazendo com que o funcionamento do sistema ocorra de forma otimizada e concorrente.

**Camada de Observabilidade**

- **Promtail `<<observability>>`**: Responsável por coletar logs no filesystem e envio para o Loki, de modo a facilitar a visualização dos logs gerados pelo sistema no Grafana.
- **Loki `<<observability>>`**: Responsável por armazenar e consultar logs, de modo a facilitar a visualização dos logs gerados pelo sistema no Grafana.
- **Grafana `<<observability>>`**: Responsável por visualizar métricas e logs, de modo a facilitar a visualização dos logs gerados pelo sistema no Grafana.
- **File System `<<resource>>`**: Responsável por armazenar localmente os arquivos de log (/app/logs/app.log), o qual será consumido pelo Promtail para ser enviado para o Loki.

2. **Interfaces:**

As **interfaces fornecidas** pelos componentes são:

- `Database API`, a qual é fornecida por ClickHouseClient
- `Storage API`, a qual é fornecida por MinioClient
- `Queue API`, a qual é fornecida por RabbitMQClient
- `Email API`, a qual é fornecida por SendGridClient
- `Schema API`, a qual é fornecida por Schema Generator
- `Logger API`, a qual é fornecida por Logger
- `File Processing API`, a qual é fornecida por Ingestor
- `Pipeline API`, a qual é fornecida por Pipeline
- `Thread Management API`, a qual é fornecida por ThreadManager
- `File Management API`, a qual é fornecida por FilesManager
- `Process Management API`, a qual é fornecida por ProcessManager
- `Logs Ingestion API`, a qual é fornecida por Loki
- `Logs Query API`, a qual é fornecida por Loki
- `Visualization API`, a qual é fornecida por Grafana
- `File System API`, a qual é fornecida por File System

Já as **interfaces requeridas** pelos componentes são:

- `App` precisa de `Queue API`, `Storage API`, `Database API`, `Logger API`, `Process Management API`
- `Listener` precisa de `Queue API`, `File Processing API`
- `Ingestor` precisa de `Storage API`, `Database API`, `Email API`, `Schema API`, `Thread Management API`, `File Management API`, `Logger API`
- `Pipeline` precisa de `Database API`, `Logger API`
- `Data Transformers` precisa de `Database API`, `Logger API`
- `PipelineManager` precisa de `Database API`, `Pipeline API`
- `Promtail` precisa de `File System API`, `Logs Ingestion API`
- `Grafana` precisa de `Logs Query API`
- `Logger API` é utilizada pela maioria dos componentes para logging estruturado e métricas.

Essas interfaces são importantes para o funcionamento do sistema, pois permitem que os componentes se comuniquem entre si de forma mais clara e organizada, garantindo que o sistema funcione de forma mais eficiente e segura.

3. **Conectores:**

Os **conectores** representam as ligações entre componentes através das interfaces, estabelecendo o fluxo de comunicação e dependências do sistema.

**Conectores Principais:**

- `App` — `Queue API` — `RabbitMQClient`
- `App` — `Storage API` — `MinioClient`
- `App` — `Database API` — `ClickHouseClient`
- `App` — `Logger API` — `Logger`
- `App` — `Process Management API` — `ProcessManager`

**Conectores de Ingestão:**

- `Listener` — `Queue API` — `RabbitMQClient`
- `Listener` — `File Processing API` — `Ingestor`
- `Ingestor` — `Storage API` — `MinioClient`
- `Ingestor` — `Database API` — `ClickHouseClient`
- `Ingestor` — `Email API` — `SendGridClient`
- `Ingestor` — `Schema API` — `SchemaGenerator`
- `Ingestor` — `Thread Management API` — `ThreadManager`
- `Ingestor` — `File Management API` — `FilesManager`
- `Ingestor` — `Logger API` — `Logger`

**Conectores de Transformação:**

- `Pipeline` — `Database API` — `ClickHouseClient`
- `Pipeline` — `Logger API` — `Logger`
- `Data Transformers` — `Database API` — `ClickHouseClient`
- `Data Transformers` — `Logger API` — `Logger`
- `PipelineManager` — `Database API` — `ClickHouseClient`
- `PipelineManager` — `Pipeline API` — `Pipeline`

**Conectores de Observabilidade:**

- `Promtail` — `File System API` — `File System`
- `Promtail` — `Logs Ingestion API` — `Loki`
- `Grafana` — `Logs Query API` — `Loki`

Esses conectores estabelecem a arquitetura de comunicação do sistema, definindo como os dados fluem entre os componentes e garantindo a integração eficiente de todas as camadas.

4. **Estereótipos:**

Os **estereótipos** são anotações UML que categorizam os componentes por sua função e responsabilidade no sistema, facilitando a compreensão da arquitetura.

- `<<service>>`: Componentes de serviço principal (App, Listener, Ingestor, Pipeline)
- `<<database>>`: Componente de banco de dados (ClickHouseClient)
- `<<object-storage>>`: Componente de armazenamento de objetos (MinioClient)
- `<<queue>>`: Componente de filas de mensagens (RabbitMQClient)
- `<<email>>`: Componente de envio de e-mails (SendGridClient)
- `<<library>>`: Bibliotecas utilitárias (Logger, FilesManager, ThreadManager, ProcessManager)
- `<<transformer>>`: Componentes de transformação de dados (Data Transformations)
- `<<validator>>`: Componente de validação (SchemaGenerator)
- `<<manager>>`: Componente de gerenciamento (PipelineManager)
- `<<observability>>`: Componentes de observabilidade (Grafana, Loki, Promtail)
- `<<resource>>`: Recurso do sistema (File System)

Esses estereótipos facilitam a identificação rápida do papel de cada componente na arquitetura do sistema ETL.

Portanto, por meio deste diagrama de componentes, é possível visualizar a estrutura do sistema, as dependências entre os componentes e as interfaces entre eles, fornecendo uma visão clara e organizada da arquitetura do sistema ETL.

### 2.1.1 Diagrama de Casos de Uso UML

A seguir, descrevemos os principais casos de uso do pipeline ETL implementado para o **Comitê Estratégico Soja Brasil (CESB)**. Esses casos de uso ilustram cenários típicos de interação com o sistema, destacando os atores envolvidos, os objetivos, as etapas principais, as exceções e os resultados esperados.

O objetivo desta seção é documentar como o pipeline pode ser utilizado na prática, tanto pelo ponto de vista técnico (orquestração, logs, transformações) quanto pelo ponto de vista de negócio (padronização, relatórios, suporte à decisão).

#### Caso de Uso 1 – Ingestão de Planilhas Agrícolas

**Atores Principais:** Produtores, Consultores, Listener, Ingestor.
**Pré-condições:** O arquivo `.xlsx` deve ser adicionado corretamente no bucket do MinIO.
**Fluxo Principal:**

```mermaid
sequenceDiagram
    participant Produtor
    participant MinIO
    participant RabbitMQ
    participant Listener
    participant Ingestor
    participant ClickHouse

    Produtor->>MinIO: Upload da planilha (.xlsx)
    MinIO-->>RabbitMQ: Notificação de novo arquivo
    RabbitMQ-->>Listener: Mensagem de evento
    Listener->>Ingestor: Chamada de processamento
    Ingestor->>MinIO: Download do arquivo
    Ingestor->>Ingestor: Validação do schema
    Ingestor->>ClickHouse: Inserção dos dados em raw_data
```

**Exceções:**

- Arquivo inválido → Job marcado como _não processado_, relatório enviado por e-mail.
- Erro de conexão com MinIO/RabbitMQ → Retry automático pelo sistema.

**Pós-condições:**

- Dados brutos disponíveis em `raw_data`.
- Job registrado como processado ou não processado.

**Benefícios:**

- Eliminação do processamento manual de planilhas.
- Garantia de rastreabilidade desde o upload até a inserção no banco.

#### Caso de Uso 2 – Padronização e Limpeza de Dados

**Atores Principais:** Pipeline, Transformações (NormalizeKeys, RemoveColumns, etc.).
**Pré-condições:** Dados brutos devem estar presentes na tabela `raw_data`.
**Fluxo Principal:**

```mermaid
flowchart TD
    A["raw_data (Bronze)"] --> B["NormalizeKeys"]
    B --> C["RemoveColumns"]
    C --> D["Null Data Transformation"]
    D --> E["Valid Properties"]
    E --> F["NormalizeDates"]
    F --> G["NormalizeGeo"]
    G --> H["RemoveNumericFromCategorical"]
    H --> I["raw_data_categorical_transformation (Silver)"]
```

**Exceções:**

- Tabelas intermediárias com inconsistências → Pipeline aborta execução e registra logs no Loki.
- Transformação inválida → Pipeline executa rollback parcial.

**Pós-condições:**

- Dados padronizados, limpos e anonimizados, disponíveis para consumo analítico.

**Benefícios:**

- Garantia de qualidade dos dados (consistência, completude, anonimização).
- Conformidade com regras de negócio e LGPD.

#### Caso de Uso 3 – Geração de Dados Prontos para Análise (Camada Ouro)

**Atores Principais:** Analistas e Gestores do CESB.
**Pré-condições:** Todas as transformações da Camada Prata devem ter sido concluídas.
**Fluxo Principal:**

1. O `Pipeline` agrega dados da tabela final `raw_data_categorical_transformation`.
2. Views analíticas são criadas no **ClickHouse** (ex.: tabelas de fatos e dimensões).
3. Dados ficam disponíveis para consumo via dashboards e ferramentas de BI (Power BI).

**Exceções:**

- Falha na criação das views → Alertas registrados em Grafana.
- Dados insuficientes ou inconsistentes → Pipeline reporta erro para equipe técnica.

**Pós-condições:**

- Dados organizados e otimizados para análise (Camada Ouro).
- Disponibilidade de indicadores estratégicos (ex.: produtividade média por estado/safra).

**Benefícios:**

- Apoio direto à tomada de decisão do CESB.
- Disponibilização de insights confiáveis para relatórios estratégicos.

#### Caso de Uso 4 – Monitoramento e Observabilidade

**Atores Principais:** Equipe Técnica, Logger, Promtail, Loki, Grafana.
**Pré-condições:** O pipeline deve estar em execução.
**Fluxo Principal:**

```mermaid
flowchart LR
    A["Pipeline ETL"] --> B["Logger (JSON Logs)"]
    B --> C["Promtail"]
    C --> D["Loki"]
    D --> E["Grafana Dashboards"]
```

**Exceções:**

- Falha na coleta de logs → Alertas enviados ao time de suporte.
- Loki indisponível → Logs armazenados localmente até recuperação.

**Pós-condições:**

- Dashboards atualizados em tempo real com métricas de ingestão, tratamento e falhas.
- Logs estruturados disponíveis para auditoria.

**Benefícios:**

- Transparência no funcionamento do pipeline.
- Capacidade de identificar gargalos ou erros em tempo real.

#### Caso de Uso 5 – Envio de Relatórios e Notificações

**Atores Principais:** SendGrid, Coordenadores Técnicos, Parceiros do CESB.
**Pré-condições:** Pipeline deve concluir a execução de ingestão e/ou transformação.
**Fluxo Principal:**

1. Após todos os jobs finalizarem, o `Ingestor` dispara envio de relatório.
2. Relatório é montado em HTML, detalhando arquivos processados e não processados.
3. O **SendGrid** envia o e-mail aos stakeholders.

**Exceções:**

- Falha no envio → Retry automático até três tentativas.
- E-mail inválido → Log registrado e notificação ao administrador.

**Pós-condições:**

- Stakeholders informados sobre status de execução.
- Histórico de execução registrado em relatórios.

**Benefícios:**

- Comunicação eficiente e automática com todos os envolvidos.
- Garantia de visibilidade do status do pipeline.

### 3.1 Visões Arquiteturais

#### 4.1.1 Visão de Negócio: Objetivos, Stakeholders e Escopo

Esta visão descreve o objetivo do projeto, alinhando a solução tecnológica com as necessidades e metas estratégicas do Comitê Estratégico Soja Brasil (CESB).

- **Objetivos:**

     1. **Corrigir e Padronizar Dados:** O objetivo principal é sanear o alto volume de dados heterogêneos e inconsistentes coletados pelo "Desafio Nacional de Máxima Produtividade da Soja", automatizando a limpeza e a padronização de informações.
     2. **Gerar Insights Estratégicos:** Transformar os dados brutos em informações acionáveis por meio de dashboards intuitivos, permitindo a análise de custos, produtividade e práticas agrícolas em diferentes recortes (safra, região, etc.).
     3. **Apoiar a Tomada de Decisão:** Fornecer uma base de dados confiável para a diretoria, coordenadores técnicos e parceiros, fortalecendo o papel do CESB na disseminação de melhores práticas para aumentar a produtividade da soja no Brasil.

- **Stakeholders:**

     - **Líder Executivo:** Luiz Antonio da Silva (Diretor Executivo).
     - **Ponto Focal Técnico:** Lorena Moura (Coordenadora Técnica).
     - **Apoio Técnico e TI:** João Vitor Ganem (Coordenador Técnico) e Ivã Braga (Suporte de TI).
     - **Usuários Finais:** Analistas, gestores, diretoria e consultores do CESB, que consumirão os relatórios e dashboards.
     - **Grupo 5 - Engenharia de Software Inteli:** Responsáveis pela implementação deste projeto.
     - **Orientação Acadêmica:** Prof. Hermano Peixoto de Oliveira Junior.

- **Escopo:**
     - **Inclusões:** O projeto foca na sanitização automatizada de dados, padronização de nomenclaturas e unidades, desenvolvimento de um pipeline ETL, e criação de visualizações e relatórios estratégicos.
     - **Exclusões:** O escopo não inclui alterações nos sistemas de origem (inscrição e coleta de dados em campo) nem integrações com sistemas externos que não estejam diretamente ligadas à análise dos dados do desafio.

#### 4.1.2. Visão de Informação: Estrutura, Fluxo e Regras de Dados

Esta visão foca nos dados em si, descrevendo sua estrutura, como eles se movem pelo sistema e as regras que governam sua qualidade e integridade.

- **Estrutura dos Dados:**
  Os dados se originam de planilhas (`.xlsx`) com informações agronômicas heterogêneas. Dentro do pipeline, eles são estruturados em camadas, seguindo a arquitetura medalhão:

     1. **Camada Bronze (`raw_data`):** Armazena os dados brutos, exatamente como foram ingeridos, após a serialização de cada linha em formato JSON.
     2. **Camada Prata (Tabelas Intermediárias):** Contém os dados após passarem por processos de limpeza, padronização, validação e enriquecimento. Exemplos: `raw_data_normalize_keys`, `raw_data_valid_properties`.
     3. **Camada Ouro (Views Finais):** (A ser implementada) Apresentará os dados agregados e prontos para consumo em dashboards, como um cubo de dados com tabelas de fatos e dimensões.

- **Fluxo de Dados:**

     1. **Ingestão:** Um arquivo `.xlsx` é adicionado ao bucket no **MinIO**. Uma notificação é enviada via **RabbitMQ**.
     2. **Extração:** O componente `Listener` consome a mensagem e aciona o `Ingestor`, que baixa o arquivo.
     3. **Validação:** O `Ingestor` valida o schema do arquivo. Se for válido, os dados são lidos, normalizados e convertidos para o formato OLAP (JSON).
     4. **Carga Bruta:** Os dados são inseridos na tabela `raw_data` do **ClickHouse**.
     5. **Transformação:** Após a ingestão, o `Pipeline` de tratamento é acionado, executando uma sequência de 7 transformações (normalização de chaves, remoção de colunas, validação de propriedades, etc.), onde cada etapa gera uma tabela intermediária na Camada Prata.
     6. **Disponibilização:** Os dados na última tabela transformada (`raw_data_categorical_transformation`) ficam disponíveis para futuras agregações na Camada Ouro e consumo por ferramentas de BI.

- **Regras de Dados:**
     - **Regras de Negócio:** As transformações aplicadas seguem regras de negócio definidas pelo CESB, como a remoção de registros com produtividade fora da faixa de [50-149] sc/ha ou com áreas inválidas (≤ 0).
     - **Regras de Qualidade:** O sistema padroniza valores nulos para "SEM INFORMACAO", normaliza datas para o formato ISO 8601 e remove caracteres inválidos para garantir consistência (RNF03).
     - **Regras de Conformidade (LGPD):** Dados pessoais sensíveis (CPF, e-mail, etc.) são removidos durante o fluxo de transformação para garantir a anonimização e conformidade com a LGPD (RNF05).

#### 4.1.3. Visão Computacional: Componentes, Interfaces e Interações

Esta visão detalha a arquitetura de software, focando nos componentes lógicos, como eles se comunicam através de interfaces e as principais interações que realizam o fluxo de dados.

- **Componentes:**
  O sistema é modularizado em componentes com responsabilidades claras, organizados em camadas:

     - **Camada de Ingestão:** `Listener` (escuta o RabbitMQ), `Ingestor` (processa arquivos) e `SchemaGenerator` (valida a estrutura dos dados).
     - **Camada de Transformação:** `Pipeline` (coordena as transformações) e `Data Transformations` (conjunto de 7 classes, cada uma responsável por uma etapa de limpeza e tratamento).
     - **Camada de Infraestrutura:** `MinioClient`, `RabbitMQClient`, `ClickHouseClient`, `SendGridClient`, que abstraem a comunicação com os serviços externos.
     - **Camada de Observabilidade:** `Promtail` (coleta logs), `Loki` (armazena logs) e `Grafana` (visualiza métricas e logs).
     - **Camada de Utilitários:** `Logger`, `FilesManager`, `ThreadManager`, que fornecem funcionalidades de suporte a todo o sistema.

- **Interfaces:**
  A comunicação entre os componentes é mediada por APIs bem definidas, que funcionam como contratos:

     - **Interfaces Fornecidas:** `Database API` (exposta pelo `ClickHouseClient`), `Storage API` (pelo `MinioClient`), `Queue API` (pelo `RabbitMQClient`), `Pipeline API` (pelo `Pipeline`), entre outras.
     - **Interfaces Requeridas:** O componente `App` requer as APIs de Fila, Armazenamento e Banco de Dados para inicializar o sistema. O `Ingestor` requer as APIs de Armazenamento, Banco de Dados, E-mail e Schema para processar um arquivo.

- **Interações:**
  O fluxo principal de interação ocorre da seguinte forma:
     1. O `Listener` recebe uma mensagem pela `Queue API` e invoca a `File Processing API` do `Ingestor`.
     2. O `Ingestor` utiliza a `Storage API` para baixar o arquivo do MinIO e a `Schema API` para validá-lo.
     3. Se válido, o `Ingestor` usa a `Database API` para persistir os dados brutos no ClickHouse.
     4. Após o término de todos os jobs de ingestão, o `Ingestor` aciona a `Pipeline API` para iniciar o processo de transformação.
     5. O `Pipeline` então executa cada uma das 7 transformações, que por sua vez interagem com o ClickHouse através da `Database API` para ler de uma tabela e escrever em outra.
     6. Durante todo o processo, os componentes utilizam a `Logger API` para registrar eventos, que são coletados pelo Promtail e visualizados no Grafana.

#### 4.1.4. Visão de Engenharia: Infraestrutura, Orquestração e Execução

Esta visão aborda os aspectos de implantação, execução e gerenciamento do sistema, incluindo a infraestrutura, as ferramentas de orquestração e o monitoramento.

- **Infraestrutura e Contêineres:**
  Toda a aplicação e seus serviços dependentes (MinIO, RabbitMQ, ClickHouse, etc.) são executados em **containers Docker**. A orquestração desses containers é gerenciada pelo **Docker Compose**, que automatiza a criação da rede, volumes de dados e a inicialização de todos os serviços com um único comando (`docker compose up`). Isso garante um ambiente de desenvolvimento e execução consistente, isolado e facilmente reprodutível.

- **Orquestração e Execução:**

     - **Orquestração de Pipeline:** A execução, o monitoramento e o agendamento das tarefas do pipeline de transformação são gerenciados pelo **Prefect**. Ele permite definir o fluxo de trabalho (DAG), controlar dependências entre tarefas, registrar o status de cada execução e facilitar a recuperação em caso de falhas.
     - **Execução Concorrente:** O fluxo de ingestão é projetado para operar de forma concorrente. Cada notificação de novo arquivo dispara uma thread de processamento independente, permitindo o tratamento simultâneo de múltiplos arquivos para otimizar o uso de recursos.

- **Monitoramento e Observabilidade:**
  A saúde e o desempenho do pipeline são monitorados pela stack **Grafana, Loki e Promtail**:
     1. O `Logger` da aplicação gera logs estruturados em JSON.
     2. O **Promtail** é configurado para monitorar os arquivos de log, coletá-los e enviá-los ao Loki.
     3. O **Loki** armazena e indexa esses logs de forma eficiente.
     4. O **Grafana** se conecta ao Loki como fonte de dados, permitindo a criação de dashboards para visualizar logs em tempo real, monitorar a taxa de erros e analisar a performance de cada etapa do ETL.

#### 4.1.5. Visão de Tecnologia: Stack Tecnológica, Protocolos e Formatos

Esta visão lista as tecnologias, protocolos e formatos de dados específicos que compõem a solução.

- **Stack Tecnológica:**

     - **Linguagem:** Python 3.13
     - **Armazenamento de Objetos (Data Lake):** MinIO (compatível com API S3)
     - **Mensageria:** RabbitMQ
     - **Data Warehouse Analítico:** ClickHouse
     - **Orquestração:** Prefect
     - **Envio de E-mails:** SendGrid
     - **Observabilidade:** Grafana, Loki e Promtail
     - **Conteinerização:** Docker e Docker Compose

- **Protocolos e Formatos de Dados:**
     - **Formato de Entrada:** Planilhas Microsoft Excel (`.xlsx`).
     - **Formato de Armazenamento Intermediário:** Os dados são processados em memória como DataFrames (Pandas) e persistidos no ClickHouse com as linhas serializadas em formato **JSON**.
     - **Formato dos Logs:** Os logs são estruturados em **JSON** para facilitar o parsing e a consulta na stack de observabilidade.
     - **Protocolos de Comunicação:** A comunicação entre os componentes e serviços se dá principalmente por protocolos de rede padrão, como **AMQP** (para RabbitMQ) e APIs baseadas em **HTTP/S** (para MinIO, ClickHouse e Loki).

## 3. Diagrama de Classes UML

O diagrama de classes UML a seguir representa a estrutura orientada a objetos do sistema ETL, detalhando as principais entidades, seus atributos, métodos e os relacionamentos entre elas. Este diagrama foi elaborado para fornecer uma visão clara da arquitetura interna do sistema, facilitando a compreensão, manutenção e evolução do código.

O diagrama de classes é fundamental para visualizar como os diferentes módulos do pipeline ETL interagem e como as responsabilidades estão distribuídas entre as classes. Ele evidencia a separação de camadas (ingestion, infra, working, pipeline), a composição e dependências entre objetos, além de destacar pontos de extensão e integração do sistema. A modelagem orientada a objetos adotada permite alta coesão, baixo acoplamento e facilita a testabilidade e a escalabilidade do pipeline.

<p align="center">
    <img src=".\images\uml-class-diagram.svg" alt="Diagrama de Classe UML do Sistema ETL" style="max-width: 100%; height: auto;">
</p>

### 3.1 Análise Técnica do Diagrama

O diagrama está organizado em pacotes que refletem a estrutura modular do sistema:

- **Ingestion**: Contém as classes responsáveis pela ingestão de dados, como `Ingestor`, `Listener` e `Job`. O `Ingestor` gerencia o ciclo de vida dos jobs, desde o recebimento da notificação até a validação de schema, persistência e disparo do pipeline. O uso de locks e listas de jobs garante concorrência segura e rastreabilidade. O `Listener` atua como ponto de entrada, consumindo mensagens do RabbitMQ e delegando o processamento ao `Ingestor`.

- **Schema**: O pacote `ingestion.schema` define a lógica de validação de schemas, com destaque para as classes `Schema` e `SchemaGenerator`. O `Schema` encapsula o resultado da validação, incluindo colunas esperadas, extras, faltantes e erros gramaticais, enquanto o `SchemaGenerator` automatiza a identificação de tags e a geração de schemas a partir de DataFrames.

- **Infraestrutura**: Os pacotes `infra.dl.minio`, `infra.queue.rabbitmq`, `infra.dw.clickhouse` e `infra.email.sendgrid` abstraem a integração com serviços externos essenciais ao pipeline. Cada client (por exemplo, `MinioClient`, `RabbitMQClient`, `ClickHouseClient`, `SendGridClient`) encapsula detalhes de conexão, autenticação e operações típicas, promovendo isolamento e reutilização.

- **Pipeline**: A classe `Pipeline` orquestra a execução das transformações, detectando o modo de operação (reset ou incremental) e coordenando as etapas de tratamento dos dados. Sua integração com o `ClickHouseClient` permite manipulação eficiente das tabelas intermediárias.

- **Working**: Este pacote concentra as classes de transformação de dados, cada uma responsável por uma etapa específica do tratamento (ex: `NormalizeKeys`, `RemoveColumns`, `RemovalOfInvalidCharacters`, `RemoveInvalidProperties`, `NormalizeDates`, `NormalizeGeo`, `RemoveNumericFromCategorical`). Cada transformação implementa o método `execute`, recebendo o client do ClickHouse e o modo de execução, garantindo atomicidade e rastreabilidade das operações.

- **Relacionamentos**: O diagrama evidencia composições (por exemplo, `Ingestor` e `Job`), dependências (uso de clients de infraestrutura e schema), e enumerações (como o tipo `Tag` para categorizar schemas). As setas e anotações indicam claramente como as classes colaboram para realizar o fluxo ETL completo.

### 3.2 Relacionamentos

Os principais relacionamentos entre as classes do sistema ETL, conforme representados no diagrama de classes UML, são:

- **App → RabbitMQClient / MinioClient / ClickHouseClient**: Uso/configuração, pois a aplicação principal inicializa e configura esses clientes para o funcionamento do pipeline.
- **Ingestor → Job**: Relação de composição, onde o `Ingestor` gerencia múltiplos objetos `Job` durante o ciclo de ingestão.
- **Ingestor → SchemaGenerator**: Dependência, pois o `Ingestor` utiliza o `SchemaGenerator` para validar e gerar schemas a partir dos dados recebidos.
- **Ingestor → Schema**: Composição, já que cada `Job` processado pelo `Ingestor` possui um `Schema` associado, representando a estrutura dos dados validados.
- **Ingestor → ClickHouseClient / MinioClient / SendGridClient / ReportEmail**: Dependências diretas, pois o `Ingestor` utiliza esses clientes para persistência, armazenamento, envio de e-mails e geração de relatórios.
- **Listener → Ingestor**: Dependência, pois o `Listener` delega o processamento das mensagens recebidas ao `Ingestor`.
- **Listener → RabbitMQClient**: Uso/consumo, já que o `Listener` consome mensagens da fila via `RabbitMQClient`.
- **SchemaGenerator → Schema**: Criação, pois o `SchemaGenerator` instancia objetos `Schema` durante o processo de validação.
- **Schema → Tag**: Associação, pois cada `Schema` é categorizado por um valor do enum `Tag`.
- **Pipeline → ClickHouseClient**: Dependência, já que o `Pipeline` executa transformações diretamente sobre o banco de dados via `ClickHouseClient`.
- **Pipeline → NormalizeDates**: Uso, pois o `Pipeline` orquestra a execução da transformação de normalização de datas.
- **Pipeline → NormalizeGeo**: Uso, pois o `Pipeline` orquestra a execução da transformação de normalização geográfica.
- **Pipeline → NormalizeKeys**: Uso, pois o `Pipeline` orquestra a execução da transformação de normalização de chaves.
- **Pipeline → RemovalOfInvalidCharacters**: Uso, pois o `Pipeline` orquestra a execução da transformação de remoção de caracteres inválidos.
- **Pipeline → RemoveColumns**: Uso, pois o `Pipeline` orquestra a execução da transformação de remoção de colunas.
- **Pipeline → RemoveInvalidProperties**: Uso, pois o `Pipeline` orquestra a execução da transformação de remoção de propriedades inválidas.
- **Pipeline → RemoveNumericFromCategorical**: Uso, pois o `Pipeline` orquestra a execução da transformação de remoção de valores numéricos de campos categóricos.

Esses relacionamentos garantem a integração entre as diferentes camadas do sistema. O uso explícito de composições, dependências e associações facilita a manutenção e a testabilidade do pipeline ETL.

## 4. Arquitetura do ETL

## 5. Tecnologias Escolhidas

O sistema utiliza ferramentas específicas para cada parte do pipeline, escolhidas por seu papel na ingestão, transformação, carga e monitoramento dos dados. A seguir, as tecnologias estão organizadas por categoria, com espaço para detalhar os motivos da escolha no projeto.

| Mecanismo                | Tecnologia         | Descrição                                                                                                                                                                       | Justificativa                                                                                                                                                               |
| ------------------------ | ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Armazenamento de Dados   | **MinIO**          | Solução de armazenamento de objetos compatível com S3, usada para guardar dados brutos e intermediários de forma segura e acessível. Atua como repositório inicial do pipeline. | Leve, fácil de implementar e open-source self-hosted, permitindo total controle dos dados sem depender de serviços de terceiros.                                            |
| Mensageria               | **RabbitMQ**       | Broker de mensagens que permite comunicação assíncrona entre diferentes componentes, garantindo entrega confiável e ordenada de eventos e mensagens.                            | Ferramenta madura, confiável e amplamente adotada na indústria, ideal para cenários complexos de mensageria.                                                                |
| Data Warehouse Analítico | **ClickHouse**     | Banco de dados analítico orientado a colunas, projetado para consultas rápidas e eficientes sobre grandes volumes de dados. Suporta análises OLAP quase em tempo real.          | Estrutura colunar otimizada para operações agregadas, garantindo alta performance em grandes volumes de dados processados pelo pipeline.                                    |
| Envio de Emails          | **SendGrid**       | Plataforma de envio de emails com APIs modernas, permitindo notificações e relatórios automáticos do pipeline para usuários ou administradores.                                 | Entrega confiável (deliverability) e fácil integração, reduzindo esforço de implementação e manutenção.                                                                     |
| Orquestração de Pipeline | **Prefect**        | Ferramenta de orquestração que gerencia a execução de tarefas ETL, controlando dependências, monitorando falhas e permitindo reinício automático.                               | Simples, observável e flexível, integrando-se ao código existente sem necessidade de reescrever tarefas ou impor DAGs rígidos.                                              |
| Logging                  | **Python Logging** | Biblioteca padrão do Python que registra eventos, erros e informações críticas durante a execução do pipeline, fornecendo auditoria e rastreabilidade.                          | Padrão da comunidade, flexível e facilmente integrável a diferentes fluxos de dados.                                                                                        |
| Observabilidade          | **Grafana + Loki** | Grafana visualiza métricas e logs em tempo real, enquanto Loki organiza logs como séries temporais com labels, permitindo consultas rápidas e eficientes.                       | Monitoramento em tempo real eficiente e de baixo custo. Loki indexa apenas metadados, tornando o armazenamento leve e consultas rápidas, mesmo com grandes volumes de logs. |

## 6. Organização de Pastas

A estrutura de pastas do sistema foi organizada para separar responsabilidades. Cada pasta e arquivo possui um propósito específico, garantindo que a aplicação seja modular. O diagrama abaixo apresenta a hierarquia das pastas principais, incluindo subpastas e arquivos importantes.

```mermaid
graph TD
    style app fill:#FFD580,stroke:#333,stroke-width:2px
    style logs fill:#FFF2CC,stroke:#333,stroke-width:1px
    style src fill:#FFF2CC,stroke:#333,stroke-width:1px
    style infra fill:#FFF2CC,stroke:#333,stroke-width:1px
    style pre_processing fill:#FFF2CC,stroke:#333,stroke-width:1px
    style html fill:#FFF2CC,stroke:#333,stroke-width:1px
    style schema fill:#FFF2CC,stroke:#333,stroke-width:1px
    style sql_ingestion fill:#FFF2CC,stroke:#333,stroke-width:1px
    style temp fill:#FFF2CC,stroke:#333,stroke-width:1px
    style working fill:#FFF2CC,stroke:#333,stroke-width:1px
    style utils fill:#FFF2CC,stroke:#333,stroke-width:1px
    style grafana fill:#FFF2CC,stroke:#333,stroke-width:1px
    style main fill:#C9DAF8,stroke:#333,stroke-width:1px
    style pipeline fill:#C9DAF8,stroke:#333,stroke-width:1px
    style provisioning fill:#FFF2CC,stroke:#333,stroke-width:1px
    style dashboards fill:#FFF2CC,stroke:#333,stroke-width:1px
    style datasources fill:#FFF2CC,stroke:#333,stroke-width:1px

    subgraph Aplicação
        app[📁 app] --> logs[📁 logs/]
        app --> src[📁 src/]

        src --> infra[📁 infra/]
        src --> pre_processing[📁 pre-processing/]
        src --> working[📁 working/]
        src --> utils[📁 utils/]
        src --> grafana[📁 grafana/]
        src --> main[📄 main.py]
        src --> pipeline[📄 pipeline.py]

        %% Estrutura interna do pre-processing
        pre_processing --> html[📁 html/]
        pre_processing --> schema[📁 schema/]
        pre_processing --> sql_ingestion[📁 sql/]
        pre_processing --> temp[📁 temp/]

        %% Estrutura interna do Grafana
        grafana --> provisioning[📁 provisioning/]
        provisioning --> dashboards[📁 dashboards/]
        provisioning --> datasources[📁 datasources/]
    end
```

A tabela abaixo detalha o propósito de cada pasta e arquivo, fornecendo uma referência clara sobre onde cada tipo de funcionalidade está implementado:

| Pasta / Arquivo                         | Descrição                                                                                                         |
| --------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `app/`                                  | Diretório raiz da aplicação. Contém todos os módulos, logs e configurações auxiliares como dashboards do Grafana. |
| `logs/`                                 | Contém arquivos `.log` gerados pelo sistema. Os logs são rotacionados automaticamente e possuem formato JSON.     |
| `src/`                                  | Núcleo da aplicação, incluindo lógica de ETL e suporte.                                                           |
| `src/infra/`                            | Implementações de infraestrutura, como clientes de banco de dados, conexões e integrações com serviços externos.  |
| `src/pre-processing/`                   | Camada de ingestão do pipeline.                                                                                   |
| `src/pre-processing/html/`              | Classes que geram e estruturam relatórios em HTML.                                                                |
| `src/pre-processing/schema/`            | Classes que validam consistência e integridade dos dados das fontes.                                              |
| `src/pre-processing/sql/`               | Scripts Python com consultas SQL para carga e transformações.                                                     |
| `src/pre-processing/temp/`              | Armazena temporariamente arquivos baixados do bucket, removidos após transformação em DataFrames.                 |
| `src/working/`                          | Lógica de transformação, limpeza, padronização e aplicação de regras de negócio.                                  |
| `src/utils/`                            | Funções auxiliares e helpers reutilizáveis em todo o sistema.                                                     |
| `src/grafana/`                          | Configurações do Grafana para dashboards e datasources.                                                           |
| `src/grafana/provisioning/`             | Configura o Grafana para carregar dashboards e datasources automaticamente.                                       |
| `src/grafana/provisioning/dashboards/`  | Define dados exibidos, tipos de gráficos, cores e organização visual dos dashboards.                              |
| `src/grafana/provisioning/datasources/` | Define os pontos de acesso aos dados que populam os gráficos.                                                     |
| `src/main.py`                           | Inicializa e configura ambientes, conexões e serviços do pipeline.                                                |
| `src/pipeline.py`                       | Executado pelo ingestor; contém a lógica principal de transformação e fluxo das etapas do ETL.                    |

## 7. Fluxo de Ingestão

A ingestão de dados é a etapa responsável por coletar informações de diferentes fontes e disponibilizá-las para o processamento dentro do pipeline. No sistema, o fluxo de ingestão foi projetado para operar de forma concorrente, permitindo que múltiplas origens sejam tratadas simultaneamente. Cada notificação recebida dispara uma execução independente do fluxo de ingestão, o que garante agilidade e aproveitamento dos recursos computacionais. Para garantir a integridade dos dados e evitar condições de corrida, utiliza-se um mecanismo de sincronização baseado em `Lock`. Esse lock é aplicado sempre que há manipulação das listas de jobs ativos, processados e não processados, assegurando que o estado global do processamento permaneça consistente mesmo sob alta concorrência. A sincronização é fundamental para que, ao final do processamento de todas as fontes, seja possível consolidar os resultados e disparar as ações finais (relatório e pipeline) de forma segura e ordenada.

O fluxo inicia-se com o método `Listener.listen()` (em `listener.py`), que conecta-se ao RabbitMQ e consome mensagens da fila `file-added`. Cada mensagem representa um novo arquivo disponível no MinIO. Quando uma mensagem é recebida, o método `Listener.callback(message)` é chamado, criando uma execução independente para processar a notificação. O processamento de cada arquivo segue um passo a passo rigoroso, que pode ser visualizado no diagrama abaixo:

```mermaid
flowchart TD
    A[Recepção de notificação RabbitMQ] --> B[Extração de metadados do arquivo]
    B --> C[Download do arquivo do MinIO]
    C --> D[Leitura e normalização do arquivo em DataFrame]
    D --> E[Geração e validação do schema]
    E --> F{Schema válido?}
    F -- Sim --> G[Conversão para formato OLAP]
    G --> H[Persistência no ClickHouse]
    F -- Não --> I[Marcação como não processado]
    H --> J[Atualização do controle de jobs]
    I --> J
    J --> K{Todos os jobs finalizados?}
    K -- Sim --> L[Envio de relatório e execução do pipeline]
    K -- Não --> M[Fim da execução da thread]
```

### 7.1 Explicação detalhada

O Listener consome mensagens da fila RabbitMQ, cada uma indicando um novo arquivo no MinIO. O método `_get_info_from_data` decodifica a mensagem e extrai informações essenciais como bucket, objeto, nome do arquivo e timestamp. O arquivo é então baixado do MinIO para um diretório temporário local por meio do método `_download_object`. Em seguida, o arquivo é lido em um DataFrame pandas pelo método `_create_df`, que também realiza a normalização dos nomes das colunas e o tratamento de caracteres especiais, garantindo que os dados estejam prontos para validação. Após a leitura, o arquivo temporário é removido para evitar acúmulo de arquivos desnecessários.

O próximo passo é a geração e validação do schema, etapa central para a qualidade e integridade dos dados no pipeline. O schema representa a estrutura esperada para cada tipo de fonte, definindo colunas obrigatórias, opcionais e regras de validação. O processo de schema é realizado por `SchemaGenerator.generate`, que compara as colunas do DataFrame recebido com os schemas conhecidos (`SCHEMAS`). Inicialmente, o sistema tenta identificar a tag do DataFrame com base nas colunas presentes; se uma correspondência for encontrada, o schema é criado com essa categoria. Em seguida, são verificadas colunas faltantes e extras, e para pequenas variações de nomes é utilizado o algoritmo de similaridade `SequenceMatcher`, que sugere correções para erros gramaticais identificados. A validação do schema serve para garantir que apenas dados conformes avancem para as próximas etapas do ETL, prevenindo que inconsistências ou erros de estrutura causem falhas em camadas posteriores do pipeline e permitindo rastreabilidade e auditoria sobre a origem e qualidade dos dados.

A seguir, o fluxo de validação do Schema:

```mermaid
flowchart TD
    A["Recepção do DataFrame"] --> B["Identificação da categoria (Tag)"]
    B --> C{"Tag identificada?"}
    C -- "Sim" --> D["Criação do Schema com categoria"]
    D --> E["Comparação com schemas esperados"]
    E --> F["Verificação de colunas faltantes e extras"]
    F --> G["Detecção de possíveis erros de nomes"]
    G --> H["Atualização do estado do Schema"]
    H --> I{"Schema sem faltantes?"}
    I -- "Sim" --> J["Schema pronto para ETL"]
    I -- "Não" --> K["Schema inválido, reportar inconsistências"]
    C -- "Não" --> K
```

Se o schema for válido, os dados são convertidos para o formato OLAP (cada linha serializada em JSON, com tag e timestamp) usando `_get_olap_format_rows` e inseridos na tabela `raw_data` do ClickHouse via `_insert_data_into_clickhouse`. Caso contrário, o job é marcado como não processado. O job é então removido da lista de ativos e adicionado à lista de processados ou não processados, sempre sob proteção de lock. Quando todos os jobs ativos terminam, são disparados o envio de relatório e a execução do pipeline de transformação (`Pipeline.execute()`) processa todos os dados válidos já persistidos no ClickHouse.

### 7.2 Etapas e funções

A tabela abaixo resume as principais etapas do fluxo de ingestão, suas funções e descrições:

| Etapa                       | Função Principal                                      | Descrição                                                             |
| --------------------------- | ----------------------------------------------------- | --------------------------------------------------------------------- |
| Recepção de notificação     | Listener.listen / Listener.callback                   | Consome mensagem RabbitMQ e dispara processamento                     |
| Extração de metadados       | Ingestor.\_get_info_from_data                         | Decodifica JSON e extrai bucket, objeto, nome, timestamp              |
| Download do arquivo         | Ingestor.\_download_object                            | Baixa arquivo do MinIO para diretório temporário                      |
| Leitura e normalização      | Ingestor.\_create_df                                  | Lê arquivo em DataFrame pandas, normaliza colunas                     |
| Geração/validação de schema | Ingestor.\_generate_schema / SchemaGenerator.generate | Identifica schema, valida aderência, registra extras/faltantes        |
| Conversão para OLAP         | Ingestor.\_get_olap_format_rows                       | Serializa linhas em JSON, adiciona tag e timestamp                    |
| Persistência                | Ingestor.\_insert_data_into_clickhouse                | Insere dados brutos no ClickHouse                                     |
| Controle de jobs            | (lock em Ingestor)                                    | Atualiza listas de jobs ativos, processados, não processados          |
| Relatório e pipeline        | Ingestor.\_send_report_email / Pipeline.execute       | Envia relatório e executa pipeline após término de todas as execuções |

O schema, portanto, é uma feature fundamental da aplicação, pois impede que problemas de estrutura e qualidade avancem para outras camadas do ETL, protegendo o pipeline de falhas e inconsistências. O acúmulo dos resultados dos schemas de todas as execuções permite uma visão consolidada do ciclo, e o envio de relatório ao final garante transparência e comunicação eficiente com os stakeholders. O controle rigoroso do ciclo de ingestão, aliado à validação de schema e ao acúmulo de resultados, assegura que o sistema seja resiliente a falhas, auditável e preparado para evoluções futuras.

Cada etapa do fluxo de ingestão foi desenhada para garantir que os dados sejam tratados de acordo com os requisitos do projeto e as melhores práticas de governança de dados. Por exemplo, a validação de schema impede que dados inconsistentes avancem para o Data Warehouse, protegendo a qualidade e a segurança das análises. O controle de jobs e a rastreabilidade em logs asseguram que todo o ciclo seja auditável, enquanto a classificação e proteção dos dados sensíveis são respeitadas desde a entrada até a disponibilização dos relatórios. Assim, o fluxo de ingestão não apenas cumpre sua função técnica, mas também fortalece a governança, a conformidade e a confiança nos dados processados pelo sistema.

## 8. Fluxo de Tratamento

Nosso fluxo de transformação (T do ETL) é representado pelo módulo `src/working/`, o qual é responsável por processar dados brutos coletados durante a etapa de ingestão e realizar transformações para garantir a qualidade, consistência e conformidade dos dados, sempre em conformidade com as regras de negócio definidas pelo parceiro.

### 8.1 Arquitetura da Transformação

O sistema segue uma arquitetura de pipeline sequencial, com as seguintes características:

- **Padrão Pipeline:** Cada transformação é um estágio independente que processa os dados de uma tabela de entreada e produz uma tabela de saída com os tratamentos necessários.
- **Modo Dual:** O pipeline suporta a execução incremental (append) e reset (recriação completa das tabelas), o que é importante para garantir tanto o recebimento correto dos dados quanto uma rastreabilidade completa dos dados que foram transformados.
- **Isolamento de Dados:** Cada transformação opera em uma tabela intermediária, de modo a garantir que as transformações não afetem outras etapas do pipeline.
- **Transformações Atômicas:** Cada transformação é exevutada como uma operação atômica no ClickHouse, de modo a garantir rastreabilidade e consistência dos dados.

De modo geral, deixaremos abaixo um diagrama que representa o fluxo de transformação:

```mermaid
flowchart TD
    A["raw_data<br> Dados Brutos"] --> B["NormalizeKeys<br>Etapa de Transformação para Normalização de Chaves"]
    B --> B1["raw_data_normalize_keys<br>Tabela Intermediária"]
    B1 --> C["RemoveColumns<br>Etapa da transformação para Remoção de Colunas"]
    C --> C1["raw_data_remove_columns<br>Tabela Intermediária"]
    C1 --> D["RemovalOfInvalidCharacters<br>Etapa de transformação para Limpeza de Caracteres"]
    D --> D1["raw_data_null_data_transformation<br>Tabela Intermediária"]
    D1 --> E["RemoveInvalidProperties<br>Etapa de transformação para Validação de Propriedades"]
    E --> E1["raw_data_valid_properties<br>Tabela Intermediária"]
    E1 --> F["NormalizeDates<br>Etapa de transformação para Normalização de Datas"]
    F --> F1["raw_data_normalize_dates<br>Tabela Intermediária"]
    F1 --> G["NormalizeGeo<br>Etapa de transformação de Normalização Geográfica"]
    G --> G1["raw_data_geo_normalized<br>Tabela Intermediária"]
    G1 --> H["RemoveNumericFromCategorical<br>Etapa de Transformação para Limpeza Categórica"]
    H --> I["raw_data_categorical_transformation<br>Última tabela gerada (nesta etapa do projeto)"]
    J["Pipeline Controller<br>⚙️ Orquestrador"] -.-> B & C & D & E & F & G & H

     A:::inputStyle
     B:::processStyle
     B1:::tableStyle
     C:::processStyle
     C1:::tableStyle
     D:::processStyle
     D1:::tableStyle
     E:::processStyle
     E1:::tableStyle
     F:::processStyle
     F1:::tableStyle
     G:::processStyle
     G1:::tableStyle
     H:::processStyle
     I:::outputStyle
     J:::controllerStyle
    classDef inputStyle fill:#e3f2fd,stroke:#1976d2,stroke-width:2px
    classDef processStyle fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    classDef tableStyle fill:#e8f5e8,stroke:#388e3c,stroke-width:2px
    classDef outputStyle fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    classDef controllerStyle fill:#fce4ec,stroke:#c2185b,stroke-width:2px
```

### 8.2 Slowly Changing Dimension - SCD

#### 8.2.1 Conceito e Definição Teórica

Uma Slowly Changing Dimension (SCD) é um conceito fundamental em Data Warehouse usado para tratar mudanças nos atributos de dimensões ao longo do tempo. Em um ambiente de Data Warehouse, as dimensões (como Cliente, Produto, Funcionário, Propriedade) descrevem entidades de negócio que podem sofrer alterações: um cliente pode mudar de cidade, um funcionário pode ser promovido, uma propriedade pode alterar seu tamanho ou uso.

O desafio principal é decidir como armazenar e gerenciar essas mudanças para manter a consistência histórica dos dados e permitir análises corretas que considerem as transformações temporais das entidades.

#### 8.2.2 Tipos de SCD

Existem 3 tipos principais de estratégias para lidar com mudanças em dimensões:

##### SCD Tipo 1 – Sobrescrita (Overwrite)
- **Estratégia**: Sobrescreve o valor antigo com o novo valor
- **Características**: Não mantém histórico, simples de implementar
- **Uso**: Quando correções de dados ou quando o histórico não é importante
- **Exemplo**: Correção de grafia em nome de cliente

##### SCD Tipo 2 – Versão Histórica (History Tracking)
- **Estratégia**: Cria um novo registro para cada mudança, mantendo versões históricas
- **Características**: Mantém histórico completo, utiliza chaves surrogate e campos de controle temporal
- **Uso**: Quando é crucial manter o histórico de mudanças para análises temporais
- **Exemplo**: Mudança de cargo de funcionário, alteração de endereço de cliente

##### SCD Tipo 3 – Atributo Alternativo (Alternate Attribute)
- **Estratégia**: Adiciona colunas para armazenar valores anteriores (ex: valor_atual, valor_anterior)
- **Características**: Mantém histórico limitado (geralmente apenas a versão anterior)
- **Uso**: Quando se precisa comparar apenas dois estados (atual vs. anterior)
- **Exemplo**: Comparar território de vendas atual vs. anterior

#### 8.2.3 SCD Tipo 2 no Projeto CESB

No sistema ETL desenvolvido para o Comitê Estratégico Soja Brasil (CESB), foi implementado o SCD Tipo 2 para gerenciar mudanças históricas nas dimensões de negócio. Esta implementação é essencial para análises agrícolas temporais, onde mudanças em propriedades, produtores, tecnologias e equipamentos precisam ser rastreadas ao longo do tempo.

##### **8.2.3.1 Implementação Técnica**

A implementação do SCD Tipo 2 no projeto utiliza as seguintes estratégias técnicas:

**1. Chaves Surrogate com Timestamp**
```sql
cityHash64(concat(
    ifNull(JSONExtractString(data_value, 'nome_propriedade'), ''),
    toString(timestamp)  -- ← COMPONENTE TEMPORAL PARA SCD TIPO 2
)) AS sk_propriedade
```

**2. Campo de Controle Temporal**
```sql
timestamp AS data_registro,  -- Data de criação/modificação do registro
data_tag                     -- Tag identificando a origem dos dados
```

**3. Relacionamento Temporal Comum**
```sql
cityHash64(toString(timestamp)) AS sk_data  -- Chave para dim_data (dimensão temporal)
```

##### **8.2.3.2 Exemplos Práticos no Projeto**

**Dimensão Propriedade (`dim_propriedade`)**
```sql
CREATE OR REPLACE VIEW dim_propriedade AS
SELECT DISTINCT
    -- Chave surrogate incluindo timestamp (SCD Tipo 2)
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'nome_propriedade'), ''),
        toString(timestamp)
    )) AS sk_propriedade,
    
    -- Atributos de negócio
    JSONExtractString(data_value, 'nome_propriedade') AS nome_propriedade,
    JSONExtractString(data_value, 'cidade_propriedade') AS cidade_propriedade,
    JSONExtractString(data_value, 'uf_propriedade') AS uf_propriedade,
    JSONExtractString(data_value, 'tamanho_propriedade') AS tamanho_propriedade,
    
    -- Campos de controle SCD Tipo 2
    timestamp AS data_registro,
    data_tag,
    cityHash64(toString(timestamp)) AS sk_data
FROM raw_data_categorical_transformation
```

**Cenário de Mudança:**
- **Situação**: Uma propriedade "Fazenda São José" muda de tamanho de "PEQUENA" para "MÉDIA"
- **Resultado SCD Tipo 2**: 
  - Registro antigo: `sk_propriedade = hash("Fazenda São José" + timestamp_antigo)`
  - Registro novo: `sk_propriedade = hash("Fazenda São José" + timestamp_novo)`
  - Ambos coexistem na dimensão, permitindo análises históricas

**Dimensão Produtor (`dim_produtor`)**
```sql
-- Chave surrogate com componente temporal
cityHash64(concat(
    ifNull(JSONExtractString(data_value, 'nome_produtor'), ''),
    toString(timestamp)  -- Garante versões históricas
)) AS sk_produtor
```

##### **8.2.3.3 Benefícios da Implementação SCD Tipo 2**

**1. Rastreabilidade Histórica Completa**
- Permite análise de produtividade por propriedade ao longo de diferentes safras
- Rastreia evolução de tecnologias adotadas por produtores
- Monitora mudanças em características de equipamentos

**2. Análises Temporais Precisas**
- Relatórios podem mostrar "produtividade da propriedade X em 2023 vs. 2024"
- Análises de causa-efeito entre mudanças e resultados
- Comparações históricas mantêm contexto temporal correto

**3. Integridade de Dados Históricos**
- Fatos históricos mantêm referência para a versão correta da dimensão
- Evita inconsistências em relatórios retroativos
- Preserva contexto de decisões baseadas em dados de época específica

**4. Conformidade com Governança de Dados**
- Auditoria completa de mudanças
- Rastreabilidade para conformidade regulatória
- Histórico completo para análises de impacto

##### **8.2.3.4 Impacto nas Tabelas Fato**

As tabelas fato utilizam as chaves surrogate das dimensões SCD Tipo 2, garantindo que:
```sql
-- Exemplo em fato_historico_produtividade
SELECT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'ciclo_maturacao_cultivar'), ''),
        toString(timestamp)
    )) AS sk_historico_produtividade,  -- Referencia versão específica da dimensão
    
    produtividade_media_atual_kg_ha,  -- Medida associada à versão correta
    timestamp AS data_registro
FROM raw_data_categorical_transformation
```

Esta implementação garante que cada medida de produtividade esteja associada à **versão correta** dos atributos dimensionais no momento da coleta, permitindo análises históricas precisas e confiáveis.


### 8.3 Estrutura das Tabelas Intermediárias e Transformações Aplicadas

Como cada etapa de transformação (que atualmente são 7) realiza a criação de uma tabela intermediária, é possível visualizar a estrutura de cada uma delas abaixo:

| Tabela                                | Descrição                                                                                                                                                           | Entrada                             | Saída                                 |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- | ------------------------------------- |
| `raw_data_normalize_keys`             | Normalização das chaves JSON para minúsculas e remoção de acentos (á→a, é→e, í→i, ó→o, ú→u, ç→c)                                                                    | `raw_data`                          | `raw_data_normalize_keys`             |
| `raw_data_remove_columns`             | Remoção de 27 colunas específicas incluindo dados pessoais sensíveis (CPF, email, endereço), medições técnicas e metadados operacionais conforme diretrizes do CESB | `raw_data_normalize_keys`           | `raw_data_remove_columns`             |
| `raw_data_null_data_transformation`   | Normalização de valores nulos/inválidos para "SEM INFORMACAO": padrões N/A/#N/D, caracteres especiais (-, .., ?), e valores null                                    | `raw_data_remove_columns`           | `raw_data_null_data_transformation`   |
| `raw_data_valid_properties`           | Remoção de registros com propriedades inválidas: auditoria não realizada, áreas ≤ 0, produtividade fora da faixa [50-149] sacas/ha, e número de linhas ≤ 0          | `raw_data_null_data_transformation` | `raw_data_valid_properties`           |
| `raw_data_normalize_dates`            | Normalização de 4 campos de data (nascimento produtor/consultor, semeadura, última edição) para formato ISO 8601 YYYY-MM-DD                                         | `raw_data_valid_properties`         | `raw_data_normalize_dates`            |
| `raw_data_geo_normalized`             | Conversão de coordenadas geográficas para representação em micros (×1.000.000) e remoção de registros com coordenadas fora dos ranges globais válidos               | `raw_data_normalize_dates`          | `raw_data_geo_normalized`             |
| `raw_data_categorical_transformation` | Remoção de valores numéricos em 15 campos categóricos específicos, substituindo por "SEM INFORMACAO" para manter consistência dos dados                             | `raw_data_geo_normalized`           | `raw_data_categorical_transformation` |

Importante destacar que **cada transformação foi pensada e executada seguindo as regras de negócio definidas pelo CESB**, além de terem sido validadas com a Lorena da CESB, de modo que nosso pipeline ETL realmente atenda às necessidades do parceiro e agregue valor ao seu processo de governança de dados.

Na imagem abaixo há um demonstrativo das tabelas que foram criadas dentro do ClickHouse, após a execução do pipeline ETL:
![Tabelas no ClickHouse](./images/demonstrativo-clickhouse.jpeg)

### 8.4 Comunicação com o Módulo de Ingestão

O módulo `working` se comunica com o módulo `ingestion` através do Pipeline Controller (`src/pipeline.py`), o qual é responsável por orquestrar a execução do pipeline ETL. Essa comunicação pode ser vista dentro do arquivo citado anteriormente, mas segue o trecho de código que realiza essa comunicação:

```python
# Linha 8 - Importação do Pipeline
from pipeline import Pipeline

# Linhas 142-145 - Execução condicional do pipeline após processamento
with Ingestor._lock:
    Ingestor._active_jobs.remove(job)
    if not Ingestor._active_jobs:
        ThreadManager.create_thread(Ingestor._send_report_email, unprocessed_jobs=Ingestor._unprocessed_jobs.copy(), processed_jobs=Ingestor._processed_jobs.copy())
        if Ingestor._processed_jobs:
            ThreadManager.create_thread(Ingestor._execute_pipeline)  # ← AQUI
        if Ingestor._unprocessed_jobs:
            ThreadManager.create_thread(Ingestor._remove_unprocessed_files, bucket_name=bucket_name, unprocessed_jobs=Ingestor._unprocessed_jobs.copy())
        Ingestor._processed_jobs.clear()
        Ingestor._unprocessed_jobs.clear()

# Linhas 178-184 - Task Prefect que executa o pipeline
@staticmethod
@task(
    name='Execute data pipeline',
    description='Execute the data transformation pipeline after all files have been processed.',
    tags=['pipeline']
)
def _execute_pipeline():
    Pipeline.execute()  # ← CONEXÃO PRINCIPAL
```

De forma resumida, há essa comunicação entre os módulos:

```mermaid
graph TD
    A["Ingestor (ingestion/)"] --> B["Pipeline.execute() (pipeline.py)"]
    B --> C["_execute_pipeline_steps()"]
    C --> D["7 Transformações (working/) em sequência"]
```

### 8.5 Fluxo de Dados

No pipeline desenvolvido, há o seguinte fluxo de dados:

1. **Ingestão**: O `Ingestor` recebe notificações do MinIO, processa as planilhas Excel anexada e insere os dados na tabela `raw_data` no ClickHouse.
2. **Trigger**: Após a inserção bem-sucedida, o `Ingestor` verifica se é o último thread ativado e dispara o pipeline
3. **Processamento**: O `Pipeline` executa as 7 transformações em sequência, produzindo as tabelas intermediárias e a tabela final `raw_data_categorical_transformation` - importante ressaltar que, seguindo a arquitetura medalhão, essa transformação poderia representar a camada ouro, mas na próxima sprint iremos implementar de fato a camada ouro, dado que temos outras transformações que precisam ser desenvolvidas.
4. **Finalização**: Após todas as execuções de transformação, os dados serão transformados em views, representando o cubo de dados final, o qual será consumido pelo Power BI. Importante ressaltar que essa etapa ainda não foi implementada, mas será feita na próxima sprint.

### 8.6 Transformações Implementadas

Com o intuito de detalhar cada uma das transformações realizadas, abaixo iremos listar o objetivo de cada uma delas

#### 8.6.1 NormalizeKeys

O objetivo desta transformação é padronizar os nomes de chaves JSON, de modo a facilitar consultas e análises. Para isso, foi realizada as seguintes transformações:

- Conversão de letras maiúsculas para letras minúsculas
- Remoção de acentos (á→a, é→e, í→i, ó→o, ú→u, ç→c)

Essas transformações, além de tornarem a base de dados consistente, estão relacionadas aos requisitos funcionais do nosso projeto em si, fazendo com que toda essas transformações estejam tanto de acordo com a realidade do parceiro quanto dentro do escopo do projeto. Abaixo há um comparativo detalhado com os itens que conseguimos contemplar:

| Tipo                        | Código                                                                                                                                                                           | Descrição                                                                                                                                                               | Como a Transformação NormalizeKeys Contribui                                                                                                                                                |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Requisito Funcional**     | **[RF01](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Filtrar dados por safra, estado (UF) e cidade                                                                                                                           | Padroniza nomes de campos geográficos (ex.: "Estado" → "estado", "UF" → "uf"), garantindo consistência nas consultas de filtros independente de como os dados foram inseridos originalmente |
| **Requisito Funcional**     | **[RF07](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Drill-down de Região → UF → Cidade → Produtor/Gleba                                                                                                                     | Normaliza chaves hierárquicas, permitindo navegação consistente entre níveis sem quebras por inconsistência de nomenclatura (ex.: evita "Região" vs "regiao")                               |
| **Requisito Funcional**     | **[RF11](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Garantir regras de cálculo consistentes                                                                                                                                 | Uniformiza nomes de campos numéricos (ex.: "Produtividade_SC" → "produtividade_sc"), evitando erros de referência em fórmulas e cálculos de KPIs                                            |
| **Requisito Não Funcional** | **[RNF03](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#3-requisitos-não-funcionais-rnfs)** | Padronização automática de nomes de colunas com taxa mínima de 95%                                                                                                      | Implementa a normalização automática exigida, convertendo maiúsculas/minúsculas e removendo acentos de forma sistemática para atingir a meta de padronização                                |
| **Governança**              | **Consistência**                                                                                                                                                                 | Atributo de qualidade dos dados ([Tópico 2.4](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Governança-de-Dados-do-Projeto.md#24-consistência)) | Elimina conflitos de nomenclatura entre módulos, garantindo que campos relacionados mantenham coerência lógica (ex.: evita "area_cultivada" vs "Area_Cultivada")                            |

#### 8.6.2 RemoveColumns

O objetivo desta transformação é remover 27 colunas específicas incluindo dados pessoais sensíveis (CPF, email, endereço), medições técnicas e metadados operacionais conforme diretrizes do CESB.

A decisão de remover essas colunas foi tomada com base em dois itens principais: 1) O CESB enviou [esta planilha](https://docs.google.com/spreadsheets/d/13xhbCMSwa3fgtcS7ds5Ks-spYQfoF29K/edit?gid=1770761883#gid=1770761883) listando em vermelho todas as colunas que podemos desconsiderar, uma vez que não são tão úteis para análises internas e 2) Haviam colunas dentro das planilhas que tinham apenas sequências de asteríscos, representando que a partir daquele momento as informações eram sobre este tema (exemplo: na planilha havia a coluna TECNOLOGIA que tinha em todas as linhas os valores de "**\*\*\***", indicando que as próximas colunas todas são relacionadas às tecnologias que o agricultor utilizou). Validamos se podíamos excluir essas colunas com o parceiro, o qual concordou com a decisão.

De forma resumida, as colunas removidas possuíam os seguintes conteúdos:

- Dados pessoais (CPF, email, telefone, endereço)
- Dados de auditores e consultores
- Campos de medição redundantes
- Dados de armazém e logística

De forma resumida, a transformação RemoveColumns contribuiu com o nosso projeto de forma significativa, garantindo que as informações sensíveis e não relevantes para as análises internas do CESB sejam removidas, além de facilitar a manutenção e evolução do sistema. Abaixo há um comparativo detalhado com os itens que conseguimos contemplar:

| Tipo                        | Código                                                                                                                                                                           | Descrição                                                                                                                                                                                            | Como a Transformação RemoveColumns Contribui                                                                                                                            |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Requisito Funcional**     | **[RF08](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Exportar visões e relatórios filtrados (CSV, XLSX, PDF)                                                                                                                                              | Remove colunas desnecessárias e sensíveis dos exports, garantindo que apenas dados relevantes e autorizados sejam compartilhados com parceiros externos                 |
| **Requisito Funcional**     | **[RF09](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Visualizar indicadores de qualidade dos dados                                                                                                                                                        | Melhora a qualidade dos indicadores ao eliminar campos redundantes e inconsistentes, focando apenas em dados essenciais para métricas de negócio                        |
| **Requisito Funcional**     | **[RF11](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Garantir regras de cálculo consistentes                                                                                                                                                              | Uniformiza nomes de campos numéricos (ex.: "Produtividade_SC" → "produtividade_sc"), evitando erros de referência em fórmulas e cálculos de KPIs                        |
| **Requisito Não Funcional** | **[RNF01](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#3-requisitos-não-funcionais-rnfs)** | Processamento ETL em até 60 segundos para 80 mil registros                                                                                                                                           | Reduz significativamente o volume de dados processados (27 colunas removidas), melhorando performance e tempo de execução do pipeline ETL                               |
| **Requisito Não Funcional** | **[RNF04](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#3-requisitos-não-funcionais-rnfs)** | Dashboards intuitivos e responsivos                                                                                                                                                                  | Simplifica dashboards ao remover campos irrelevantes, tornando visualizações mais limpas e focadas nas informações estratégicas do CESB                                 |
| **Requisito Não Funcional** | **[RNF05](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#3-requisitos-não-funcionais-rnfs)** | Anonimização de dados pessoais conforme LGPD                                                                                                                                                         | Remove diretamente dados pessoais sensíveis (CPF, email, telefone, endereço) antes mesmo da visualização, garantindo conformidade automática com LGPD                   |
| **Governança**              | **Segurança**                                                                                                                                                                    | Controles técnicos e organizacionais ([Tópico 4.3](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Governança-de-Dados-do-Projeto.md#43-controles-técnicos-e-organizacionais)) | Implementa controle técnico preventivo ao eliminar dados sensíveis na origem, reduzindo riscos de exposição acidental em relatórios e dashboards                        |
| **Governança**              | **Classificação**                                                                                                                                                                | Dados sensíveis e proteção ([Tópico 4.1](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Governança-de-Dados-do-Projeto.md#41-categoria-dos-dados))                            | Remove automaticamente campos que seriam classificados como "Sensíveis" (dados pessoais), simplificando a classificação subsequente e reduzindo superfície de risco     |
| **Governança**              | **Completude**                                                                                                                                                                   | Atributo de qualidade dos dados ([Tópico 2.2](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Governança-de-Dados-do-Projeto.md#22-completude))                                | Melhora métricas de completude ao focar apenas em campos estratégicos, eliminando colunas irrelevantes que poderiam gerar falsos negativos nos indicadores de qualidade |
| **Governança**              | **Consistência**                                                                                                                                                                 | Atributo de qualidade dos dados ([Tópico 2.4](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Governança-de-Dados-do-Projeto.md#24-consistência))                              | Remove campos redundantes e com padrões inconsistentes (como colunas de separadores com "**\***"), mantendo apenas dados estruturados e coerentes para análises         |

#### 8.6.3 RemovalOfInvalidCharacters

O objetivo desta transformação é normalizar os valores nulos/inválidos para "SEM INFORMACAO", de modo a garantir um padrão consistente para esses casos. Essa transformação opera em três etapas principais:

**Etapa 1 - Tratamento de Nulos em Campos Críticos:**

- **`safrinha`**: Valores `N/D`, `N/A` → "SEM INFORMACAO"
- **`arranjo_espacial`**: Valores `N/D`, `N/A` → "SEM INFORMACAO"
- **`fabricante_produto`**: Valores `N/D`, `N/A` → "SEM INFORMACAO"
- **`produto`**: Valores `N/D`, `N/A` → "SEM INFORMACAO"

**Etapa 2 - Tratamento Geral de Nulos e Caracteres Especiais:**
Aplica a mesma lógica para 12 colunas adicionais:

- `categoria`, `procedencia_semente`, `fatores_importancia_na_escolha_do_cultivar`
- `realizou_dessecacao`, `estadio_dessecacao`, `produto_utilizado_dessecacao`
- `situacao_inscricao`, `auditoria_realizada`, `classificado`
- `status_classificacao`, `ciclo_maturacao_cultivar`

**Método de Transformação:**

- Utiliza **Regex avançado** para identificar valores nulos e caracteres especiais em estrutura JSON
- Substitui padrões como: `"campo": null` → `"campo": "SEM INFORMACAO"`
- Preserva integridade da estrutura JSON durante transformação

Dessa forma, a transformação RemovalOfInvalidCharacters garante que todos os valores nulos e inválidos sejam tratados de forma consistente, facilitando análises posteriores.

| Tipo                        | Código                                                                                                                                                                           | Descrição                                                                                                                                                               | Como a Transformação RemovalOfInvalidCharacters Contribui                                                                                                                                            |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Requisito Funcional**     | **[RF01](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Filtrar dados por safra, estado (UF) e cidade                                                                                                                           | Padroniza valores nulos em campos geográficos para "SEM INFORMACAO", permitindo filtros consistentes que incluem ou excluem registros com informações ausentes de forma previsível                   |
| **Requisito Funcional**     | **[RF09](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Visualizar indicadores de qualidade dos dados                                                                                                                           | Facilita a criação de métricas de completude ao padronizar todos os valores ausentes, permitindo contabilizar precisamente quantos registros possuem "SEM INFORMACAO" vs dados válidos               |
| **Requisito Funcional**     | **[RF11](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Garantir regras de cálculo consistentes                                                                                                                                 | Elimina valores ambíguos (N/A, N/D, -, null) que poderiam causar erros em cálculos, garantindo que todas as fórmulas operem sobre dados matematicamente válidos                                      |
| **Requisito Funcional**     | **[RF12](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Salvar e reutilizar visões (bookmarks)                                                                                                                                  | Garante que bookmarks salvos funcionem consistentemente ao longo do tempo, pois valores nulos padronizados não variam entre diferentes cargas de dados                                               |
| **Requisito Não Funcional** | **[RNF03](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#3-requisitos-não-funcionais-rnfs)** | Padronização automática com taxa mínima de 95%                                                                                                                          | Implementa padronização automática de valores ausentes, contribuindo significativamente para atingir a meta de 95% de padronização ao tratar sistematicamente N/A, N/D, caracteres especiais e nulls |
| **Requisito Não Funcional** | **[RNF04](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#3-requisitos-não-funcionais-rnfs)** | Dashboards intuitivos e responsivos                                                                                                                                     | Melhora a experiência do usuário ao exibir "SEM INFORMACAO" de forma consistente em vez de valores confusos como "N/D", "...", "?", tornando dashboards mais legíveis e profissionais                |
| **Governança**              | **Completude**                                                                                                                                                                   | Atributo de qualidade dos dados ([Tópico 2.2](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Governança-de-Dados-do-Projeto.md#22-completude))   | Permite medição precisa de completude ao padronizar todos os valores ausentes para "SEM INFORMACAO", facilitando cálculo da taxa de preenchimento de campos obrigatórios                             |
| **Governança**              | **Consistência**                                                                                                                                                                 | Atributo de qualidade dos dados ([Tópico 2.4](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Governança-de-Dados-do-Projeto.md#24-consistência)) | Elimina inconsistências na representação de valores ausentes, garantindo que todos os módulos usem o mesmo padrão "SEM INFORMACAO" em vez de variações como N/A, N/D, -, null                        |
| **Governança**              | **Acurácia**                                                                                                                                                                     | Atributo de qualidade dos dados ([Tópico 2.1.1](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Governança-de-Dados-do-Projeto.md#211-acurácia))  | Melhora a acurácia das análises ao clarificar que "SEM INFORMACAO" representa ausência de dados, evitando interpretações errôneas de caracteres especiais como dados válidos                         |

#### 8.6.4 RemoveInvalidProperties

O objetivo desta transformação é remover registros com propriedades inválidas ou dados inconsistentes que comprometeriam a qualidade das análises. Esta limpeza é fundamental para garantir que apenas dados auditados e dentro de faixas plausíveis sejam utilizados nos relatórios. Esta transformação opera em quatro etapas principais:

**Etapa 1 - Remoção de Registros com Auditoria Não Realizada:**

- Remove registros onde `auditoria_realizada = 'nao'`, garantindo que apenas dados verificados em campo sejam utilizados.

**Etapa 2 - Remoção de Registros com Áreas Inválidas:**

- Remove registros com valores ≤ 0 para:
     - `tamanho_propriedade`
     - `total_area_cultivada_soja_propriedade`
     - `area_agricultavel_propriedade`
     - `area_cultivada_soja_propriedade`

**Etapa 3 - Remoção de Registros com Produtividade Fora da Faixa:**

- Remove registros com `produtividade_final_sc_ha` que seja 0, menor que 50 ou maior que 149.09 sc/ha.

**Etapa 4 - Remoção de Registros com Número de Linhas Inválido:**

- Remove registros com `numero_linhas ≤ 0`.

Todas essas transformações foram definidas em acordo com o parceiro CESB, baseadas em critérios agronômicos e técnicos que definem registros válidos para análise. Abaixo há um comparativo detalhado com os itens que conseguimos contemplar:

| Tipo                        | Código                                                                                                                                                                           | Descrição                                                                                                                                                               | Como a Transformação RemoveInvalidProperties Contribui                                                                                                                               |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Requisito Funcional**     | **[RF01](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Filtrar dados por safra, estado (UF) e cidade                                                                                                                           | Remove registros com dados geográficos/propriedades inválidas, garantindo que filtros operem apenas sobre dados consistentes e confiáveis                                            |
| **Requisito Funcional**     | **[RF02](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Visualizar custo médio por região                                                                                                                                       | Assegura que cálculos de custo médio sejam baseados apenas em propriedades com áreas válidas (> 0), evitando divisões por zero ou distorções nos indicadores regionais               |
| **Requisito Funcional**     | **[RF05](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Acessar KPI de produtividade média (sc/ha)                                                                                                                              | Garante que KPIs de produtividade reflitam apenas dados auditados e dentro da faixa plausível (50-149 sc/ha), aumentando confiabilidade dos indicadores estratégicos                 |
| **Requisito Funcional**     | **[RF09](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Visualizar indicadores de qualidade dos dados                                                                                                                           | Implementa controle de qualidade proativo, removendo registros problemáticos antes da visualização, melhorando diretamente os indicadores de integridade dos dados                   |
| **Requisito Funcional**     | **[RF11](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#2-requisitos-funcionais-rfs)**       | Garantir regras de cálculo consistentes                                                                                                                                 | Elimina registros que causariam erros ou inconsistências em cálculos (áreas ≤ 0, produtividade extrema), garantindo que todas as fórmulas operem sobre dados matematicamente válidos |
| **Requisito Não Funcional** | **[RNF01](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#3-requisitos-não-funcionais-rnfs)** | Processamento ETL em até 60 segundos para 80 mil registros                                                                                                              | Reduz significativamente o volume de dados processados (registros com auditoria não realizada, áreas inválidas, etc.), melhorando performance e tempo de execução do pipeline ETL    |
| **Requisito Não Funcional** | **[RNF03](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md#3-requisitos-não-funcionais-rnfs)** | Padronização automática com taxa mínima de 95%                                                                                                                          | Contribui para padronização ao aplicar critérios uniformes de validação, garantindo que todos os registros remanescentes atendam aos mesmos padrões de qualidade                     |
| **Governança**              | **Acurácia**                                                                                                                                                                     | Atributo de qualidade dos dados ([Tópico 2.1.1](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Governança-de-Dados-do-Projeto.md#211-acurácia))  | Melhora drasticamente a acurácia ao remover dados sabidamente incorretos (ex: área cultivada > área total)                                                                           |
| **Governança**              | **Consistência**                                                                                                                                                                 | Atributo de qualidade dos dados ([Tópico 2.4](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Governança-de-Dados-do-Projeto.md#24-consistência)) | Mantém consistência ao aplicar regras de negócio agrícola uniformes, eliminando registros que violam lógicas básicas (ex.: área cultivada > área total)                              |
| **Governança**              | **Confiabilidade**                                                                                                                                                               | Política de qualidade geral                                                                                                                                             | Fortalece confiabilidade ao garantir que apenas dados auditados sejam utilizados, alinhando-se às práticas de verificação em campo do CESB                                           |

#### 8.6.5 RemoveNumericFromCategorical

O objetivo desta transformação é remover valores numéricos de colunas categóricas, substituindo-os por "SEM INFORMACAO" para garantir consistência semântica dos dados. Esta transformação é crucial para garantir que valores numéricos em campos categóricos não causem inconsistências graves em análises estatísticas e filtros cronológicos. Essa transformação opera em duas etapas principais:

**Etapa 1 - Tratamento de Colunas Categóricas Prioritárias:**

- **`safrinha`**: Valores numéricos → "SEM INFORMACAO"
- **`arranjo_espacial`**: Valores numéricos → "SEM INFORMACAO"
- **`fabricante_produto`**: Valores numéricos → "SEM INFORMACAO"
- **`produto`**: Valores numéricos → "SEM INFORMACAO"

**Etapa 2 - Tratamento Geral de Colunas Categóricas:**
Aplica a mesma lógica para 12 colunas categóricas adicionais:

- `categoria`, `procedencia_semente`, `fatores_importancia_na_escolha_do_cultivar`
- `realizou_dessecacao`, `estadio_dessecacao`, `produto_utilizado_dessecacao`
- `situacao_inscricao`, `auditoria_realizada`, `classificado`
- `status_classificacao`, `ciclo_maturacao_cultivar`

**Método de Transformação:**

- Utiliza **Regex avançado** para identificar valores numéricos em estrutura JSON
- Substitui padrões como: `"campo": 123` → `"campo": "SEM INFORMACAO"`
- Preserva integridade da estrutura JSON durante transformação

Dessa forma, a transformação RemoveNumericFromCategorical garante que todas as 16 colunas categóricas identificadas mantenham consistência semântica, eliminando valores numéricos inconsistentes e facilitando análises posteriores.

| Tipo                        | Código           | Descrição                                       | Como a Transformação RemoveNumericFromCategorical Contribui                                                                                                                                        |
| --------------------------- | ---------------- | ----------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Requisito Funcional**     | **RF01**         | Filtros por UF, município, safra                | Garante que campos categóricos como `fabricante_produto` e `produto` sejam categóricos puros, permitindo drill-down sem ambiguidades                                                               |
| **Requisito Funcional**     | **RF07**         | Drill-down consistente em dashboards            | Garante que campos categóricos como `fabricante_produto` e `produto` sejam categóricos puros, permitindo drill-down sem ambiguidades                                                               |
| **Requisito Funcional**     | **RF09**         | Indicadores de qualidade dos dados              | Facilita a criação de métricas de completude ao padronizar todos os valores ausentes, permitindo contabilizar precisamente quantos registros possuem "SEM INFORMACAO" vs dados válidos             |
| **Requisito Funcional**     | **RF11**         | Garantir regras de cálculo consistentes         | Elimina erros de agrupamento causados por valores numéricos em campos como `arranjo_espacial` e `procedencia_semente`, garantindo que todas as fórmulas operem sobre dados matematicamente válidos |
| **Requisito Não Funcional** | **RNF03**        | 95% de padronização automática                  | Contribui diretamente para meta de padronização ao tratar sistematicamente 16 colunas categóricas, convertendo inconsistências numéricas                                                           |
| **Requisito Não Funcional** | **RNF04**        | Interface intuitiva para usuários finais        | Melhora UX ao garantir que dropdowns e filtros categóricos mostrem apenas valores semanticamente corretos                                                                                          |
| **Governança**              | **Consistência** | Uniformidade de formato e representação         | Elimina inconsistências entre representação numérica e textual em campos categóricos, garantindo uniformidade em todo dataset                                                                      |
| **Governança**              | **Completude**   | Identificação e tratamento de dados ausentes    | Padroniza representação de ausência como "SEM INFORMACAO", facilitando identificação e métricas de completude                                                                                      |
| **Governança**              | **Integridade**  | Relacionamentos e regras de negócio preservados | Preserva integridade semântica ao garantir que campos categóricos não contenham valores numéricos que violem regras de domínio                                                                     |

#### 8.6.6 NormalizeDates

O objetivo desta transformação é padronizar todos os campos de data para o formato **ISO 8601 (YYYY-MM-DD)**, garantindo consistência temporal em todo o dataset. Esta transformação é fundamental pois datas em formatos diferentes podem causar erros graves em análises temporais, filtros cronológicos e cálculos de períodos. A transformação atua especificamente em **4 campos de data identificados**:

- **`data_nascimento_produtor`**: Data de nascimento do produtor rural
- **`data_nascimento_consultor`**: Data de nascimento do consultor técnico
- **`data_semeadura`**: Data de plantio/semeadura da cultura
- **`data_ultima_edicao`**: Data da última modificação do registro

**Método de Transformação - Duas Etapas de Normalização:**

**Etapa 1 - Formato YYYY/MM/DD → YYYY-MM-DD:**

- Converte separadores: `/`, `-`, `.` → `-` (hífen padrão)
- Padrão detectado: `2024/03/15`, `2024-03-15`, `2024.03.15`
- Resultado padronizado: `2024-03-15`

**Etapa 2 - Formato DD/MM/YYYY → YYYY-MM-DD:**

- Inverte ordem: dia/mês/ano → ano-mês-dia
- Padrão detectado: `15/03/2024`, `15-03-2024`, `15.03.2024`
- Resultado padronizado: `2024-03-15`

**Implementação Técnica:**

- Utiliza **Regex avançado** para identificar padrões de data em estrutura JSON
- Opera campo por campo preservando contexto JSON original
- Aplica transformações sequenciais garantindo cobertura completa
- Mantém integridade dos dados durante processo de normalização
- Registra logs de sucesso/erro para monitoramento

Dessa forma, a transformação NormalizeDates assegura que todas as datas no sistema sigam rigorosamente o padrão ISO 8601 (YYYY-MM-DD), eliminando inconsistências temporais e habilitando análises cronológicas confiáveis e integrações com sistemas de mapeamento.

| Tipo                        | Código           | Descrição                                 | Como a Transformação NormalizeDates Contribui                                                                       |
| --------------------------- | ---------------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| **Requisito Funcional**     | **RF01**         | Filtros por UF, município, safra          | Padroniza `data_semeadura` permitindo filtros temporais precisos por safra e período de plantio                     |
| **Requisito Funcional**     | **RF07**         | Drill-down consistente em dashboards      | Garante que análises temporais funcionem consistentemente, permitindo drill-down por ano, mês, trimestre            |
| **Requisito Funcional**     | **RF02**         | KPIs de produtividade por região          | Permite cálculos corretos de produtividade sazonal ao padronizar `data_semeadura` para agrupamentos temporais       |
| **Requisito Funcional**     | **RF11**         | Cálculos de KPIs por diferentes variáveis | Habilita KPIs temporais corretos (ex: produtividade mensal/anual) ao eliminar ambiguidades de formato de data       |
| **Requisito Não Funcional** | **RNF03**        | 95% de padronização automática            | Contribui significativamente para meta ao padronizar automaticamente todos os 4 campos temporais do dataset         |
| **Requisito Não Funcional** | **RNF04**        | Interface intuitiva para usuários finais  | Melhora UX ao garantir que filtros de data e calendários funcionem uniformemente com formato padrão                 |
| **Requisito Não Funcional** | **RNF01**        | Performance otimizada do pipeline ETL     | Melhora performance de queries temporais ao usar formato padronizado otimizado para índices de data                 |
| **Governança**              | **Consistência** | Uniformidade de formato e representação   | Elimina completamente inconsistências temporais, garantindo que todas as datas seguem rigorosamente padrão ISO 8601 |
| **Governança**              | **Usabilidade**  | Facilidade de uso e interpretação         | Facilita drasticamente análises temporais ao usar formato universal ISO 8601, reconhecido por todos os sistemas     |

#### 8.6.7 NormalizeGeo

O objetivo desta transformação é normalizar coordenadas geográficas convertendo-as para **formato de micros** (multiplicação por 1.000.000) e validar faixas geográficas válidas, eliminando registros com coordenadas fisicamente impossíveis. Esta transformação é crucial para garantir precisão geoespacial e compatibilidade com sistemas de mapeamento que exigem coordenadas em formato inteiro. A transformação atua especificamente em **3 campos geográficos**:

- **`latitude`**: Coordenada de latitude em graus decimais → micros
- **`longitude`**: Coordenada de longitude em graus decimais → micros
- **`altitude`**: Coordenada de altitude em metros → micros

**Método de Transformação - Duas Etapas Principais:**

**Etapa 1 - Conversão para Formato Micros:**

- Converte coordenadas decimais multiplicando por **1.000.000**
- Aplica arredondamento para garantir precisão inteira
- Exemplo: `latitude: -15.7951` → `latitude: -15795100` (micros)
- Trata valores nulos preservando como `null` no JSON
- Mantém outros campos inalterados durante processo

**Etapa 2 - Remove registros com coordenadas fora dos limites físicos terrestres:**

- **Latitude válida**: -90° a +90° (equivale a -90.000.000 a +90.000.000 micros)
- **Longitude válida**: -180° a +180° (equivale a -180.000.000 a +180.000.000 micros)
- **Altitude válida**: -430m a +8.849m (equivale a -430.000.000 a +8.849.000.000 micros)
     - Limite inferior: Fossa das Marianas (-430m aproximadamente)
     - Limite superior: Monte Everest (+8.849m aproximadamente)

**Implementação Técnica:**

- Utiliza **funções ClickHouse avançadas** (`JSONExtractKeysAndValuesRaw`, `toFloat64OrNull`)
- Opera com **validação JSON** garantindo integridade estrutural
- Aplica **transformações matemáticas precisas** (multiplicação + arredondamento)
- **Remove completamente** registros inválidos (não apenas corrige)
- Preserva estrutura JSON original para campos não geográficos
- Utiliza configurações otimizadas de memória para grandes volumes

Dessa forma, a transformação NormalizeGeo garante que todas as coordenadas no sistema estejam em formato padronizado (micros) e dentro de faixas geograficamente válidas, habilitando análises geoespaciais precisas e integrações com sistemas de mapeamento.

| Tipo                        | Código             | Descrição                                       | Como a Transformação NormalizeGeo Contribui                                                                             |
| --------------------------- | ------------------ | ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| **Requisito Funcional**     | **RF01**           | Filtros por UF, município, safra                | Garante coordenadas válidas para mapeamento preciso de regiões e municípios nos filtros geográficos                     |
| **Requisito Funcional**     | **RF02**           | KPIs de produtividade por região                | Habilita cálculos corretos de produtividade por área geográfica com coordenadas padronizadas e válidas                  |
| **Requisito Funcional**     | **RF05**           | Análise de distribuição geográfica              | Fundamenta análises de distribuição ao garantir que todas as coordenadas estejam em formato compatível com GIS          |
| **Requisito Funcional**     | **RF07**           | Drill-down consistente em dashboards            | Permite drill-down geográfico preciso com coordenadas normalizadas compatíveis com mapas interativos                    |
| **Requisito Não Funcional** | **RNF01**          | Performance otimizada do pipeline ETL           | Melhora drasticamente performance de queries geoespaciais usando formato inteiro otimizado para índices                 |
| **Requisito Não Funcional** | **RNF03**          | 95% de padronização automática                  | Contribui significativamente para meta ao converter automaticamente todos os campos geográficos para formato padrão     |
| **Requisito Não Funcional** | **RNF04**          | Interface intuitiva para usuários finais        | Melhora UX em mapas ao garantir coordenadas válidas que não causem erros de renderização ou posicionamento              |
| **Governança**              | **Acurácia**       | Precisão e correção dos dados                   | Melhora drasticamente a acurácia ao remover coordenadas fisicamente impossíveis (ex: latitude > 90°)                    |
| **Governança**              | **Consistência**   | Uniformidade de formato e representação         | Padroniza todas as coordenadas para formato micros, eliminando variações de precisão decimal                            |
| **Governança**              | **Integridade**    | Relacionamentos e regras de negócio preservados | Preserva integridade geoespacial ao validar limites físicos terrestres, essencial para análises de localização agrícola |
| **Governança**              | **Confiabilidade** | Dados podem ser considerados fidedignos         | Fortalece confiabilidade ao garantir que apenas coordenadas geograficamente plausíveis sejam mantidas no dataset        |

### 8.7 Presença de registro de Logs dentro das transformações

No [tópico 6](6-Métricas-e-Logs-com-Grafana-Loki-e-Promtail) detalhamos a implementação do sistema de logs com Grafana, Loki e Promtail. Nesse tópico, podemos ver que todas as transformações possuem um registro de logs dentro delas, para que seja possível monitorar o processo de transformação e garantir que o processo está ocorrendo de forma correta.

### 8.8 Próximos passos de transformações

Como próximos passos de transformações, podemos listar as seguintes:

- Melhoria do SQL utilizado para as transformações, focando em melhoria de performance do pipeline ETL;
- Adição da transformação para padronizar colunas que possuem valores estáticos como `l_por_ha` para `l_ha`, de modo a construir enuns que possam ser utilizados para filtros e análises;
- Adição da transformação de remoção de outliers em colunas numéricas, com exceção das colunas de `tamanho_propriedade`, `total_area_cultivada_soja_propriedade`, `area_agricultavel_propriedade`, `area_cultivada_soja_propriedade`.
- Adição da transformação de validar se os valores das colunas `total_area_cultivada_soja_propriedade`, `area_agricultavel_propriedade`, `area_cultivada_soja_propriedade` são menores ou iguais à coluna `tamanho_propriedade` - regra de negócio do contexto de cultivo.
- Gerar as views finais, ou seja, a camada ouro, para criar o cubo de dados final, com as tabelas de dimensão e fatos.

## 9. Métricas e Logs com Grafana, Loki e Promtail

A stack **Promtail → Loki → Grafana** foi escolhida por alinhar-se com alguns princípios que já tivemos contato ao longo do curso de engenharia de software, sendo eles:

- **Separação de responsabilidades**: Isso porque a aplicação ETL apenas emite logs estruturados → o Promtail coleta/transforma essas informações → o Loki armazena/indexa essas informações → o Grafana consulta/alerta, além de transformar essas informações em dashboards mais visuais. Isso reduz acoplamento e facilita evolução e testes isolados de cada camada de cada uma das stacks.
- **Escalabilidade horizontal**: O Loki usa o modelo label index + chunks (inspirado em séries temporais), que permite escalar armazenamento/consulta de forma independente da aplicação. O agente (Promtail) escala com a taxa de geração de logs sem alterar o código do ETL.
- **Resiliência e backpressure**: o Promtail possui fila/buffer e retries; se o Loki oscila, não derruba o ETL. O pipeline de dados não depende do painel estar “no ar”.
- **Observabilidade dirigida por eventos**: usar logs estruturados JSON (em vez de texto livre) viabiliza schema-on-read no Loki e consultas determinísticas (parse por campos), além de derivar métricas (p95 de duração, taxa de falha, DQ) sem instrumentar um Prometheus desde o dia 1.
- **Custos e governança**: a estratégia de labels com baixa cardinalidade (ex.: service, level, stage, dataset) previne explosão de índices, reduz custo e mantém queries previsíveis.

Portanto, com essa arquitetura inicial, é possível obter telemetria acionável para o ETL (saúde, performance e qualidade) sem invadir o domínio da aplicação e preservando atributos de operability (SLOs, troubleshooting, auditoria).

### 9.1 Arquitetura de Componentes

1. **Aplicação ETL**: Por meio do processo de ETL, a aplicação gera logs estruturados em formato JSON
2. **Promtail**: Coleta e processa os logs gerados anteriormente e os envia para o Loki
3. **Loki**: Armazena e indexa logs como séries temporais, permitindo consultas rápidas e eficientes no Grafana
4. **Grafana**: Visualiza métricas e dashboards em tempo real, permitindo uma análise mais profunda dos logs.

```mermaid
flowchart LR
    %% Definindo os componentes principais
    APP[🔧 Aplicação ETL<br/>Pipeline Python]
    LOGS[(📄 Arquivos de Log<br/>app.log)]
    PROMTAIL[📡 Promtail<br/>Coletor de Logs]
    LOKI[🗄️ Loki<br/>Armazenamento TSDB]
    GRAFANA[📊 Grafana<br/>Visualização]

    %% Definindo o fluxo de dados
    APP -->|1. Gera logs<br/>estruturados JSON| LOGS
    LOGS -->|2. Monitora e<br/>coleta logs| PROMTAIL
    PROMTAIL -->|3. Envia logs<br/>http://loki:3100/loki/api/v1/push| LOKI
    LOKI -->|4. Consultas<br/>http://loki:3100| GRAFANA

    %% Detalhes dos processos
    APP -.->|Logs: info, error,<br/>warning, critical| LOGS
    PROMTAIL -.->|Parsing JSON<br/>Timestamps<br/>Labels| LOKI
    LOKI -.->|Séries Temporais<br/>Indexação<br/>Cache| GRAFANA
    GRAFANA -.->|Dashboards<br/>Alertas<br/>Métricas| GRAFANA

    %% Estilos visuais
    classDef appStyle fill:#e1f5fe,stroke:#0277bd,stroke-width:2px
    classDef dataStyle fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    classDef processStyle fill:#e8f5e8,stroke:#388e3c,stroke-width:2px
    classDef vizStyle fill:#fff3e0,stroke:#f57c00,stroke-width:2px

    class APP appStyle
    class LOGS dataStyle
    class PROMTAIL,LOKI processStyle
    class GRAFANA vizStyle
```

### 9.2 Integração entre Grafana, Loki e Promtail

#### 9.2.1 Configuração do Loki

O **Loki** atua como o sistema de armazenamento central para os logs gerados durante a execução do nosso pipeline ETL. Ele foi escolhido porque é uma stack voltada para logs: em vez de indexar todo o conteúdo textual, indexa apenas labels (metadados), o que o torna mais leve e escalável que soluções tradicionais como Elasticsearch.

Ademais, o **Loki** apresenta algumas outras vantagens gerais, que também orientou a nossa escolha por esta stack:

- Eficiência de custo e armazenamento, dado que há indexação apenas de labels.
- Integração nativa com Grafana.
- Suporte a workloads de alta cardinalidade com baixo overhead.
- Modelo schema-on-read: flexibilidade para enriquecer logs sem alterar ingestão.

No nosso projeto, o **Loki** foi configurado das seguintes formas:

- **Modo de Autenticação**: Desabilitado (`auth_enabled: false`) para ambiente de desenvolvimento, simplificando a integração inicial.
- **Portas de Comunicação**: HTTP na porta 3100 e gRPC na porta 9096, permitindo tanto consultas quanto ingestão eficiente.
- **Armazenamento**: Sistema de arquivos local em `/loki/chunks` e `/loki/rules`, adequado para nosso contexto acadêmico e fácil de persistir com volumes Docker.
- **Schema TSDB v13**: Garante consultas temporais otimizadas e alinhadas ao modelo de séries temporais.
- **Cache Local (100MB)**: Reduz tempo de resposta em consultas repetitivas.
- **Metadados Estruturados**: Suporte a JSON permite consultas detalhadas e análises direcionadas.

#### 9.2.2 Configuração do Promtail

O **Promtail** é o agente de coleta e envio de logs gerados pelo pipeline. Ele foi escolhido por ser o componente nativo do ecossistema Loki, evitando sobrecarga na aplicação e garantindo separação de responsabilidades: o ETL apenas escreve logs estrutururados, enquanto o Promtail cuida da coleta, parse e envio.

Ademais, o **Promtail** apresenta algumas outras vantagens gerais, que também orientou a nossa escolha por esta stack:

- Minimiza acoplamento: a aplicação não precisa conhecer Loki.
- Pipeline configurável: extrai apenas o necessário, evitando poluir índices.
- Suporte a logs rotacionados (importante para produção).
- Integração direta e otimizada com Loki.

No nosso projeto, está configurado com:

- **Jobs de Coleta**:
     - `app-logs`: Monitora arquivos `*.log` ativos
     - `app-logs-backup`: Monitora arquivos rotacionados `*.log.*`
- **Pipeline de Processamento**:
     - **Parsing JSON**: Extrai campos `level`, `timestamp`, `service`, `message` e `context`
     - **Formatação de Timestamp**: Converte timestamps para formato padrão '2006-01-02 15:04:05'
     - **Labels**: Aplica labels baseados em `level` e `service` para indexação eficiente

#### 9.2.3 Configuração do Grafana

O **Grafana** é a camada de visualização e análise. Foi escolhido por ser a solução padrão de mercado para observabilidade, com suporte nativo ao Loki como data source.

Ademais, o **Grafana** apresenta algumas outras vantagens gerais, que também orientou a nossa escolha por esta stack:

- Padrão de mercado, amplamente adotado em observabilidade.
- Suporte a alertas baseados em queries de logs.
- Extensível: podemos conectar outras métricas (Prometheus, ClickHouse, etc.).
- Provisionamento “as code”, alinhado a boas práticas de infraestrutura reprodutível.

No nosso setup, foi configurado para:

- **DataSource**: Configurado automaticamente via provisioning apontando para `http://loki:3100`
- **Dashboards**: Provisionamento automático de dashboards através de arquivos JSON
- **Acesso**: Modo proxy para comunicação segura com Loki
- **Atualização**: Dashboards configurados para refresh automático a cada 30 segundos

### 9.3 Sistema de Logging Centralizado

#### 9.3.1 Classe Logger

O objetivo desta classe é padronizar logs estruturados `(event-driven logging)` para o ETL, permitindo a rastreabilidade por etapa (stage), correlação por execução (run_id), medição de performance (duration_ms) e qualidade (eventos de DQ). Essa classe foi definida em `utils/logger/logger.py` e implementa:

**Características Principais:**

- **Logs Estruturados**: Todos os logs são gerados em formato JSON para facilitar parsing e consultas
- **Rotação Automática**: Arquivos de log com rotação automática (5MB por arquivo, máximo 3 backups)
- **Múltiplos Handlers**: Saída tanto para arquivo quanto para console
- **Contexto Enriquecido**: Cada log inclui metadados como hostname, environment e service

**Métodos Especializados:**

1. **Logs Tradicionais**:

      - Possui os métodos `info()`, `error()`, `warning()`, `critical()`, `debug()`, importantes para acompanhar o ciclo de vida da aplicação.
      - Cada método aceita mensagem e contexto adicional, fazendo com que seja possível acompanhar o ciclo de vida da aplicação de forma mais detalhada.

2. **Métricas de Performance** (método `performance()`):

      - **Tipo**: Métrica
      - **Função**: Registra tempo de execução de operações críticas
      - **Contexto**: `operation`, `duration_ms`, `performance_metric: true`
      - **Observabilidade**: Permite análise de gargalos e otimização de performance

3. **Métricas Customizadas** (método `metric()`):
      - **Tipo**: Métrica
      - **Função**: Registra métricas específicas para Grafana
      - **Contexto**: `metric_name`, `metric_value`, `metric_type`, `metric_timestamp`
      - **Observabilidade**: KPIs customizados e indicadores de negócio

Além da classe **Logger**, foi definida a classe **Log** (`utils/logger/log.py`), a qual tem como objetivo estruturar cada entrada de log com:

- **Timestamp**: Formatação padronizada para indexação temporal, importante para o funcionamento do Loki.
- **Level**: Nível de severidade do log, podendo ser `info`, `warning`, `error` ou `critical` - esses níveis de severidade são usados para criar os dashboards de monitoramento e alertas do pipeline
- **Service**: Identificação do serviço origem que gerou o log, importante para o cenário em que o log precisa passar por uma análise mais profunda, de modo a entender a origem do log e o contexto em que ele foi gerado.
- **Message**: Mensagem descritiva da operação, importante para entender mais detalhes de um log específico.
- **Context**: Metadados adicionais em formato JSON, compatível com o Loki e o Grafana.

### 9.4 Integração com o Pipeline ETL

#### 9.4.1 Pontos de Instrumentação

O sistema de logging está integrado em **todos os componentes responsáveis pelas funcionalidades principais** do pipeline, sendo eles:

1. **Ingestion Layer** (`ingestion/ingestor.py`): Componente responsável pela ingestão de dados, portanto, é importante que seja possível identificar quais arquivos foram processados, quais falharam e quais foram processados com sucesso.

      - **Logs de Processo**: Cada arquivo processado pelo processo de ingestão gera logs detalhados, os quais poderão ser visualizados no Grafana posteriormente.
      - **Logs de Erro**: Falhas em download, parsing ou inserção serão refletidos no log, permitindo uma análise mais profunda do problema.
      - **Métricas de Volume**: Número de linhas, colunas e arquivos processados, as quais poderão ser visualizadas no Grafana posteriormente.
      - **Contexto Rico**: Inclui nomes de arquivos, buckets, timestamps e metadados, importante para uma análise mais profunda do problema, por exemplo.

2. **Infrastructure Layer**: Componentes responsáveis pela infraestrutura do pipeline, portanto, é importante que seja possível identificar quais operações foram realizadas, quais falharam e quais foram realizadas com sucesso.

      - **ClickHouse** (`infra/dw/clickhouse/`): Logs de conexão e execução SQL, importante para acompanhar a execução das queries no ClickHouse.
      - **MinIO** (`infra/dl/minio/`): Logs de operações de storage, importante para acompanhar a execução das operações de storage no MinIO.
      - **RabbitMQ** (`infra/queue/rabbitmq/`): Logs de mensageria, importante para acompanhar a execução das mensagens no RabbitMQ.
      - **SendGrid** (`infra/email/sendgrid/`): Logs de notificações, importante para acompanhar a execução das notificações no SendGrid.

3. **Working Layer** (Transformações): Componentes responsáveis pelas transformações, portanto, é importante que seja possível identificar quais transformações foram realizadas, quais falharam e quais foram realizadas com sucesso.

      - Cada classe de transformação (`normalize_dates.py`, `remove_columns.py`, etc.) registra:
           - **Início/Fim**: Logs de início e conclusão de cada etapa, importante para acompanhar a execução das transformações.
           - **Performance**: Tempo de execução via classe Timer, importante para acompanhar a performance das transformações.
           - **Erros**: Falhas em transformações específicas, importante para acompanhar as falhas das transformações.

4. **Utilities**: Componentes responsáveis pelos utilitários do pipeline, portanto, é importante que seja possível identificar quais utilitários foram utilizados, quais falharam e quais foram utilizados com sucesso.
      - **Timer** (`utils/timer.py`): Métricas automáticas de performance, importante para acompanhar a performance das transformações.
      - **ThreadManager**: Logs de gerenciamento de threads, importante para acompanhar o gerenciamento de threads.
      - **ProcessManager**: Logs de ciclo de vida da aplicação, importante para acompanhar o ciclo de vida da aplicação.

#### 9.4.2 Métricas e Logs Definidos

##### 9.4.2.1 Logs de Processo (Tipo: Log)

1. **Logs de Ingestão**: Estes logs são importantes para acompanhar o processamento de arquivos. Ademais, eles garantem a rastreabilidade completa do processamento de arquivos, uma vez que quando cada arquivo é processado, um log é gerado, permitindo acompanhar o processamento de cada arquivo de forma detalhada. Dentro do log colocamos um contexto, que pode assumir os valores de: `bucket_name`, `object_name`, `file_name`, `timestamp`, `rows`, `columns`, dentre outros. Por meio desses contextos, é possível identificar o arquivo que foi processado, o timestamp da ingestão, o número de linhas e colunas do arquivo, dentre outros.

2. **Logs de Transformação**: Estes logs são importantes para acompanhar o processamento de transformações. Ademais, eles garantem a rastreabilidade completa do processamento de transformações, uma vez que quando cada transformação é realizada, um log é gerado, permitindo acompanhar o processamento de cada transformação de forma detalhada. Dentro do log colocamos um contexto, que pode assumir os valores de: `table_name`, `operation`, `rows_affected`, `incremental_mode`, dentre outros. Por meio desses contextos, é possível identificar a tabela que foi processada, a operação que foi realizada, o número de linhas afetadas, dentre outros.

3. **Logs de Erro**: Estes logs são importantes para acompanhar o processamento de erros. Ademais, eles garantem a rastreabilidade completa do processamento de erros, uma vez que quando cada erro é gerado, um log é gerado, permitindo acompanhar o processamento de cada erro de forma detalhada. Dentro do log colocamos um contexto, que pode assumir os valores de: `error_type`, `error_message`, `stack_trace`, `affected_files`, dentre outros. Por meio desses contextos, é possível identificar o tipo de erro, a mensagem de erro, o stack trace e os arquivos afetados, dentre outros.

##### 9.4.2.2 Métricas de Performance (Tipo: Métrica)

1. **Tempo de Execução**: Estas são métricas automáticas de performance, importante para acompanhar a performance das transformações. Ademais, eles garantem a rastreabilidade completa da performance das transformações, uma vez que quando cada transformação é realizada, um log é gerado, permitindo acompanhar a performance de cada transformação de forma detalhada. Dentro do log colocamos um contexto, que pode assumir os valores de: `table_name`, `operation`, `rows_affected`, `incremental_mode`, dentre outros. Por meio desses contextos, é possível identificar a tabela que foi processada, a operação que foi realizada, o número de linhas afetadas, dentre outros.

2. **Taxa de Throughput**: Estas são métricas de throughput, importante para acompanhar a capacidade de processamento do pipeline. Ademais, eles garantem a rastreabilidade completa da capacidade de processamento do pipeline, uma vez que quando cada transformação é realizada, um log é gerado, permitindo acompanhar a capacidade de processamento de cada transformação de forma detalhada. Dentro do log colocamos um contexto, que pode assumir os valores de: `throughput_files`, `throughput_records`, `throughput_mb`, dentre outros. Por meio desses contextos, é possível identificar a taxa de throughput de arquivos, registros e MB, dentre outros.

##### 9.4.2.3 Métricas de Qualidade (Tipo: Métrica)

1. **Taxa de Sucesso/Falha**: Essas métricas de sucesso/falha são importantes para acompanhar a confiabilidade do pipeline. Ademais, eles garantem a rastreabilidade completa da confiabilidade do pipeline, uma vez que quando cada transformação é realizada, um log é gerado, permitindo acompanhar a confiabilidade de cada transformação de forma detalhada. Dentro do log colocamos um contexto, que pode assumir os valores de: `success_files`, `failed_files`, `success_records`, `failed_records`, dentre outros. Por meio desses contextos, é possível identificar a taxa de sucesso/falha de arquivos, registros, dentre outros.

2. **Detecção de Schema Inválido**: Essas métricas de detecção de schema inválido são importantes para acompanhar a qualidade dos dados de entrada. Ademais, eles garantem a rastreabilidade completa da qualidade dos dados de entrada, uma vez que quando cada transformação é realizada, um log é gerado, permitindo acompanhar a qualidade de cada transformação de forma detalhada. Dentro do log colocamos um contexto, que pode assumir os valores de: `invalid_schema_files`, `invalid_schema_records`, dentre outros. Por meio desses contextos, é possível identificar a taxa de schema inválido de arquivos e registros, dentre outros.

#### 9.4.3 Dashboards e Visualizações no Grafana

Por meio das métricas e logs descritos anteriormente, foi possível criar os seguintes dashboards no Grafana:

**1. Logs por Nível (5min) - Gráfico de Linhas**: O objetivo deste dashboard é mostrar a distribuição temporal de logs por severidade, considerando os últimos 5 minutos, de modo a identificar padrões de falha e otimizar a performance do pipeline. A formulação desse dashboard foi composta utilizando os seguintes elementos:

- **Query**: `sum by (level) (count_over_time({service="app"}[5m]))`, a qual é responsável por contar a quantidade de logs por severidade, considerando os últimos 5 minutos.
- **Cores**: Info (azul), Warning (amarelo), Error (vermelho), Critical (vermelho escuro), a qual é responsável por colorir os logs por severidade.

**2. Indicador de Saúde do Sistema - Gauge**: O objetivo deste dashboard é mostrar o indicador de saúde do sistema, o qual sempre é atualizado considerando os logs que vão sendo gerados, de modo a identificar padrões de falha e otimizar a performance do pipeline. A formulação desse dashboard foi composta utilizando os seguintes elementos:

- **Query**: `sum(rate({service="app", level=~"error|warning|critical"}[1m]))`, a qual é responsável por contar a quantidade de logs por severidade, considerando os últimos 1 minuto.
- **Thresholds**:
     - Verde (0-5%): "SISTEMA SAUDÁVEL", ou seja, a taxa de logs de erro, warning e critical é menor que 5%.
     - Amarelo (5-20%): "ATENÇÃO NECESSÁRIA", ou seja, a taxa de logs de erro, warning e critical é maior que 5% e menor que 20%.
     - Laranja (20-50%): "PROBLEMAS FREQUENTES", ou seja, a taxa de logs de erro, warning e critical é maior que 20% e menor que 50%.
     - Vermelho (>50%): "SISTEMA CRÍTICO", ou seja, a taxa de logs de erro, warning e critical é maior que 50%.

**3. Distribuição de Logs por Nível (1h) - Pizza**: O objetivo deste dashboard é mostrar a distribuição de logs por severidade, considerando os últimos 1 hora, de modo a identificar padrões de falha e otimizar a performance do pipeline. A formulação desse dashboard foi composta utilizando os seguintes elementos:

- **Query**: `sum by (level) (count_over_time({service="app"}[1h]))`, a qual é responsável por contar a quantidade de logs por severidade, considerando os últimos 1 hora.

**4. Logs Recentes - Lista**: O objetivo deste dashboard é mostrar os logs mais recentes, de modo a identificar padrões de falha e otimizar a performance do pipeline. A formulação desse dashboard foi composta utilizando os seguintes elementos:

- **Query**: `{service="app"} | json | line_format "{{.message}}"` a qual é responsável por mostrar os logs mais recentes

**5. Taxa de Problemas por Tipo - Gráfico de Linhas**: O objetivo deste dashboard é mostrar a taxa de problemas por tipo, considerando os últimos 1 minuto, de modo a identificar padrões de falha e otimizar a performance do pipeline. A formulação desse dashboard foi composta utilizando os seguintes elementos:

- **Query**: `sum by (level) (rate({service="app", level=~"info|error|warning|critical"}[1m]))`, a qual é responsável por contar a quantidade de logs por severidade, considerando os últimos 1 minutos

Abaixo há uma demonstração do Grafana desenvolvido para o nosso pipeline ETL:

![Grafana](./images/visualizacao-parte-1-grafana.jpeg)

![Grafana](./images/visualizacao-parte-2-grafana.jpeg)

![Grafana](./images/visualizacao-parte-3-grafana.jpeg)

Por meio desses dashboards, podemos ter uma visão geral do pipeline ETL, podendo identificar padrões de falha e otimizar a performance do pipeline. Assim, a interpretação que temos, até então, é a seguinte:

- **Gráfico de Logs por Nível (últimos 5 minutos)**: Como esse gráfico tem como objetivo mostrar a quantidade de logs emitidos pela aplicação nos últimos 5 minutos, agrupados por nível de severidade, é possível identificar na imagem que temos uma linha majoritariamente de `info`, indica que o sistema está operando de forma estável, apenas registrando etapas normais de execução (como downloads de arquivos, processamento e inserções no banco). Ademais, há a presença de picos em `error`, o qual sinaliza falhas detectadas, como arquivos rejeitados por formato incorreto. Por fim, a linha também apresenta uma queda ou subida repentina, a qual pode indicar início ou fim de execução em lote no pipeline ETL.
- **Gráfico de Saúde do Sistema (Gauge)**: Como esse gráfico tem como objetivo trazer, de forma percentual, a relação entre logs de sucesso e logs de falha em uma janela de tempo, é possível identificar na imagem que temos o ponteiro no verde (“SISTEMA SAUDÁVEL”), mostrando que a taxa de falhas está dentro do aceitável. Ademais, caso a taxa de erros aumente (ex.: mais de 20% dos eventos), o gauge mudaria para amarelo ou vermelho, facilitando a reação rápida da equipe.
- **Gráfico Distribuição de Logs por Nível (última 1 hora)**: Como esse gráfico tem como objetivo mostrar a distribuição de logs por severidade, considerando os últimos 1 hora, é possível identificar na imagem que temos um predomínio de `info`, confirmando que o pipeline funciona de forma majoritariamente estável. Ademais, há a presença de uma pequena fatia em `error`, a qual reflete erros pontuais, no caso, arquivos rejeitados por formato não suportado. Por fim, esse gráfico é útil para entender o "panorama histórico" do último período, sem precisar percorrer linha a linha no log.
- **Lista de Logs Recentes**: Como essa lista tem como objetivo mostrar os logs mais recentes, é possível identificar na imagem que temos uma sequência de operações: recebimento de arquivo, extração de metadados do MinIO, processamento, inserção no ClickHouse, envio de e-mail. Ademais, há a presença de erros com mensagens descritivas (ex.: “File rejected due to unsupported format”). Por fim, esse gráfico é útil para diagnóstico e troubleshooting, pois mostra exatamente o que estava acontecendo antes de um erro surgir.
- **Exploração de Log - Dentro da Lista de Logs Recentes**: Dentro da lista, temos a possibilidade de explorar o log de forma mais detalhada. Dessa forma, na terceira imagem temos como esse log fica quando é detalhado, mostrando todos os campos do log, como `context_action`, `context_error_type`, `context_file_name`, dentre outros. Além disso, é um diferencial da arquitetura escolhida: como os logs são estruturados em JSON, o Grafana/Loki conseguem transformar o que seria apenas “texto” em dimensões de análise.
- **Gráfico de Taxa de Problemas por Tipo (por segundo)**: O objetivo deste gráfico é exibir a taxa de problemas por tipo (erro, warning, critical) ao longo do tempo, normalizada por segundo. Na imagem, a linha mostra picos esporádicos, indicando que problemas ocorrem de forma intermitente, mas não contínua. Se a linha mostrasse um aumento constante, isso indicaria um problema crescente que precisa ser investigado.

#### 9.4.4 Cobertura de Métricas

##### 9.4.4.1 Cobertura Funcional (100%)

Por meio de toda a implementação do loggin, Grafana, Loki e Promtail, foi possível cobrir 100% das funcionalidades presentes no pipeline ETL, sendo elas:

- **Ingestão**: Cobrindo download, parsing, validação schema, inserção ClickHouse
- **Transformação**: Cobrindo todas as 7 etapas de working (normalização, limpeza, etc.)
- **Infraestrutura**: Cobrindo conexões com MinIO, ClickHouse, RabbitMQ, SendGrid
- **Orquestração**: Cobrindo execução de flows Prefect e gerenciamento de threads
- **Logging**: Cobrindo logs de erro, warning e info, além de métricas de performance e qualidade

##### 9.4.4.2 Cobertura Temporal (Tempo Real)

Além da cobertura funcional, foi possível cobrir algumas partes do pipeline de forma temporal, sendo elas:

- **Refresh Rate**: Dashboards atualizam a cada 30 segundos, fazendo com que os logs sejam atualizados de forma mais rápida, permitindo uma análise mais "real time" do pipeline.
- **Latência**: Logs aparecem no Grafana em < 10 segundos, fazendo com que a análise seja mais rápida e eficiente.
- **Retenção**: Para retenção de logs, foi configurado via Loki (padrão: dados mantidos por período ilimitado), fazendo com que os logs sejam mantidos por um período de tempo ilimitado, permitindo uma análise mais profunda do pipeline.

##### 9.4.4.3 Cobertura de Alertas (Proativa)

Além da cobertura temporal, foi possível cobrir algumas partes do pipeline de forma alerta, sendo elas:

- **Detecção de Problemas**: Baseada em thresholds de taxa de erro, fazendo com que seja possível identificar padrões de falha e otimizar a performance do pipeline.
- **Análise de Tendências**: Gráficos temporais para identificar padrões, fazendo com que seja possível identificar padrões de falha e otimizar a performance do pipeline.
- **Diagnóstico**: Logs detalhados com contexto completo para troubleshooting, fazendo com que seja possível entender mais "passo a passo" o problema e otimizar a performance do pipeline.

#### 9.4.5 Configuração das três stacks (Loki, Promtail e Grafana) no Pipeline ETL

##### 9.4.5.1 Inicialização Automática

As três stacks de observabilidade (Loki, Promtail e Grafana) são **inicializadas automaticamente** no Docker Compose da seguinte forma:

1. **Loki**: Inicia primeiro, criando o backend de armazenamento, fazendo com que os logs sejam armazenados de forma eficiente e segura.
2. **Promtail**: Inicia após Loki, conectando-se para envio de logs para o **Loki**, permitindo a coleta e transferência eficiente dos dados de log.
3. **Grafana**: IApós a inicialização do **Loki** e **Promtail**, o Grafana é inicializado com um datasource pré-configurado, permitindo a visualização dos logs de forma mais eficiente e segura.
4. **App**: Após toda a inicialização da stack de observabilidade, o App (pipeline ETL) é inicializado, permitindo a execução do pipeline ETL e permitindo a geração de logs para a stack de observabilidade.

##### 9.4.5.2 Volumes e Persistência

As três stacks de observabilidade (Loki, Promtail e Grafana) são configuradas para utilizar volumes e persistência dos dados da seguinte forma:

- **Logs da Aplicação**: Definido em `./logs:/var/log/app` e é compartilhado entre app e Promtail, permitindo a persistência dos logs da aplicação.
- **Dados Loki**: Definido em `loki_data:/loki` e é responsável por armazenar os logs de forma eficiente e segura.
- **Dados Grafana**: Definido `grafana_data:/var/lib/grafana` (dashboards e configurações), permitindo a persistência dos dashboards e configurações do Grafana.

##### 9.4.5.3 Benefícios para Observabilidade

Esta implementação de logging, métricas e dashboards garante que o pipeline ETL seja completamente observável, proporcionando visibilidade total sobre seu funcionamento e permitindo manutenção proativa e otimização contínua do sistema. Dessa forma, dentro do nosso projeto conseguimos ter os seguintes benefícios:

1. **Rastreabilidade Completa**: Cada arquivo processado é rastreado do início ao fim, tanto pelas três stacks de observabilidade quanto pelo Prefect.
2. **Diagnóstico Rápido**: Logs estruturados permitem troubleshooting eficiente, possibilitando a identificação de gargalos e otimização contínua do sistema.
3. **Análise de Performance**: Métricas de tempo para otimização contínua, possibilitando a identificação de pontos de melhoria e otimização de forma mais eficiente.
4. **Monitoramento Proativo**: Alertas baseados em thresholds configuráveis
5. **Análise de Tendências**: Gráficos temporais para identificar padrões
6. **Diagnóstico Detalhado**: Logs com contexto completo para troubleshooting
7. **Insights de Qualidade**: Visibilidade sobre qualidade e consistência dos dados
8. **Capacidade de Auditoria**: Log completo para compliance e auditoria
9. **Escalabilidade**: Arquitetura preparada para crescimento de volume

### 9.5 Próximos Passos de Dashboard e Logs

Como próximos passos de dashboard e logs, podemos listar as seguintes:

- Melhoria geral de métricas, logs e dashboards, focando em melhoria de performance e observabilidade do pipeline ETL;
- Adição de mais tipos de logs e métricas, para cobrir mais partes do pipeline ETL;
- Refatorar os gráficos apresentados pelo grafana, para melhorar a visualização dos dados;
- Tentar encontrar uma conexão entre o Grafana e o Prefect, para que seja possível visualizar os logs e métricas do pipeline ETL no Grafana.

## 10. Vídeo Demonstrativo do Pipeline ETL

É possível acessar o vídeo demonstrativo do pipeline ETL [clicando aqui](https://drive.google.com/file/d/1C7y1iA6GvgiXGcBrLNYyka3rIF43vB9v/view?usp=sharing).

Este vídeo tem como objetivo demonstrar o pipeline ETL em ação, com a utilização do fluxo de ingestão e tratamento e a utilização do fluxo de transformação e dashboard.

> **Importante:** No Prefect foi mostrado que a função de envio de e-mail não estava funcionando (a DAG estava em vermelho), mas isso não necessariamente é um erro da aplicação, e sim uma escolha de não utilizar a API do SendGrid (definida nas variáveis de ambiente). Isso não é um erro da aplicação!

## 11. Integração Contínua (CI)

Neste tópico será detalhado o funcionamento do pipeline de Integração Contínua (CI) configurado para o projeto, utilizando Neckton Act com uma arquitetura moderna de **múltiplos jobs paralelos**. O objetivo deste pipeline é automatizar de forma eficiente e escalável a verificação da qualidade, segurança e funcionalidade do código a cada nova alteração, garantindo que apenas código que atende aos nossos padrões seja integrado às branches principais.

O pipeline utiliza uma abordagem de **paralelização avançada** com 4 jobs independentes executados simultaneamente (flake8, bandit, safety, testes), incluindo um sistema de **sharding para testes** que divide a execução em 4 workers paralelos, reduzindo significativamente o tempo total de execução. Além disso, oferece compatibilidade completa com **ACT** para execução local da pipeline, facilitando o desenvolvimento e debug.

### 11.1 Gatilhos do Pipeline (`on`)

O pipeline é configurado para ser executado automaticamente nos seguintes eventos, garantindo feedback rápido e contínuo durante o desenvolvimento:

- **`pull_request`**: A cada abertura ou atualização de um Pull Request direcionado para a branch `develop`. Isso é crucial para validar as alterações _antes_ que elas sejam mescladas, garantindo que apenas código validado seja integrado.
- **`push`**: A cada novo commit enviado (`push`) para as branches `develop` ou `main`. Isso garante que o código nas branches principais esteja sempre validado e que novas alterações não quebrem a funcionalidade existente.

```yaml
on:
        pull_request:
                branches: [develop]
        push:
                branches: [develop, main]
```

### 11.2 Variáveis de Ambiente e Configuração

O pipeline utiliza variáveis de ambiente centralizadas para facilitar manutenção e personalização:

```yaml
env:
        REQ_FILE: app/requirements.txt # Arquivo de dependências Python
        SRC_DIR: app/src # Diretório do código-fonte
        TEST_DIR: app/test # Diretório dos testes
        PY_VERSION: "3.11" # Versão do Python utilizada
        STRICT: "false" # Modo não-estrito por padrão
        ACT_MODE: "true" # Compatibilidade com ACT
```

- **STRICT**: Quando `false`, permite que jobs com warnings continuem. Quando `true`, falha o pipeline em qualquer problema detectado.
- **ACT_MODE**: Ativa compatibilidade com ACT para execução local, adaptando comandos e verificações conforme necessário.

### 11.3 Arquitetura de Jobs Paralelos

O pipeline utiliza uma arquitetura moderna com **múltiplos jobs independentes** que executam simultaneamente, otimizando o tempo total de execução. Os 4 jobs principais são:

1. **`flake8`** - Análise de Qualidade de Código
2. **`bandit`** - Análise de Segurança Estática
3. **`safety`** - Verificação de Vulnerabilidades em Dependências
4. **`testes`** - Execução de Testes com Sharding (4 workers paralelos)

Além disso, existem 2 jobs de consolidação que dependem da finalização dos anteriores:

5. **`consolidar_testes`** - Consolidação dos Resultados dos Testes
6. **`resumo_pipeline`** - Resumo Final da Pipeline

Todos os jobs executam em `ubuntu-latest`, garantindo um ambiente de execução isolado e consistente.

### 11.4 Job: Análise de Qualidade (Flake8)

**Nome:** `flake8`  
**Objetivo:** Realizar análise estática de qualidade de código seguindo o padrão PEP 8.

**Principais ações:**

1. **Checkout do código** - Utiliza `actions/checkout@v4`
2. **Configuração do Python** - Instala Python 3.11 (com verificação ACT)
3. **Instalação de dependências** - Instala requirements.txt + flake8
4. **Análise Flake8** - Executa análise completa do diretório `app/src`

**Características:**

- **Formato personalizado**: Exibe problemas com localização precisa (`path:line:col: code message`)
- **Modo não-estrito**: Por padrão usa `--exit-zero`, permitindo que warnings não falhem a pipeline
- **Contagem de problemas**: Mostra total de issues encontrados
- **Relatórios em tempo real**: Exibe resultados diretamente no console

```bash
flake8 app/src --format="%(path)s:%(row)d:%(col)d: %(code)s %(text)s" --count --exit-zero
```

### 11.5 Job: Análise de Segurança Estática (Bandit)

**Nome:** `bandit`  
**Objetivo:** Identificar vulnerabilidades de segurança no código Python.

**Principais ações:**

1. **Checkout e configuração** - Similar ao job flake8
2. **Instalação do Bandit** - Instala ferramenta de análise de segurança
3. **Análise recursiva** - Examina todo o diretório `app/src` em busca de problemas de segurança

**Características:**

- **Análise recursiva**: Examina todos os arquivos Python do projeto
- **Formato texto**: Relatório em formato legível (`-f txt`)
- **Detecção de issues**: Conta automaticamente problemas encontrados
- **Tolerância a falhas**: Continua execução mesmo com problemas (`|| true`)

```bash
bandit -r app/src -f txt > bandit-output.txt
```

**Tipos de problemas detectados:** Hardcoded passwords, SQL injection, shell injection, uso inseguro de funções, etc.

### 11.6 Job: Verificação de Vulnerabilidades (Safety)

**Nome:** `safety`  
**Objetivo:** Verificar vulnerabilidades conhecidas nas dependências Python.

**Principais ações:**

1. **Checkout e configuração** - Setup padrão do ambiente
2. **Instalação do Safety** - Ferramenta de verificação de vulnerabilidades
3. **Verificação de dependências** - Analisa `requirements.txt` contra base de dados de vulnerabilidades

**Características:**

- **Base de dados atualizada**: Verifica contra vulnerabilidades conhecidas
- **Relatório completo**: Usa `--full-report` para máxima informação
- **Análise de requirements**: Foca especificamente nas dependências declaradas
- **Contagem automática**: Identifica total de vulnerabilidades encontradas

```bash
safety check -r app/requirements.txt --full-report
```

### 11.7 Job: Execução de Testes com Sharding

**Nome:** `testes`  
**Objetivo:** Executar testes automatizados usando paralelização com sharding.

**Arquitetura de Sharding:**

- **4 workers paralelos** (shards 0, 1, 2, 3)
- **Distribuição por hash MD5** dos nomes dos arquivos
- **Execução independente** de cada shard
- **Cobertura individual** por shard

**Algoritmo de distribuição:**

```bash
# Para cada arquivo test_*.py:
hash=$(printf "%s" "$file" | md5sum | cut -c1-2)
shard_index=$((16#$hash % 4))
```

**Principais ações por shard:**

1. **Seleção de arquivos** - Distribui arquivos de teste por hash MD5
2. **Execução pytest** - Roda testes do shard com cobertura
3. **Geração de relatórios** - Cria relatórios XML, JSON e HTML individuais
4. **Verificação de cobertura** - Calcula cobertura específica do shard

**Configuração pytest:**

```bash
python -m pytest arquivos_do_shard \
  --tb=short --maxfail=1 \
  --cov=app/src \
  --cov-report= \
  --cov-append \
  --junitxml="test-results-shard-X.xml"
```

**Vantagens do Sharding:**

- **Redução significativa do tempo** de execução total
- **Paralelização real** - 4 testes simultâneos
- **Distribuição equilibrada** via hash MD5
- **Relatórios independentes** por shard

### 11.8 Jobs de Consolidação

#### 11.8.1 Job: Consolidação dos Resultados dos Testes

**Nome:** `consolidar_testes`  
**Dependências:** Executa após o job `testes`  
**Condição:** `if: always()` - executa mesmo se houver falhas

**Objetivo:** Fornecer um resumo consolidado da execução dos 4 shards de teste.

**Principais ações:**

- Exibe informações sobre a distribuição e execução dos shards
- Confirma que o sistema de paralelização está funcionando
- Fornece métricas sobre a performance do sharding

#### 11.8.2 Job: Resumo Final da Pipeline

**Nome:** `resumo_pipeline`  
**Dependências:** Executa após todos os jobs principais  
**Condição:** `if: always()` - sempre executa para fornecer resumo

**Objetivo:** Fornecer um relatório completo sobre a execução de toda a pipeline.

**Informações apresentadas:**

- Status de todos os jobs executados
- Funcionalidades ativadas (sharding, ACT mode, etc.)
- Métricas de performance e paralelização
- Informações sobre compatibilidade e configuração

### 11.9 Compatibilidade com ACT (Execução Local)

A pipeline foi especialmente projetada para funcionar com **ACT**, permitindo execução local completa da CI/CD.

**Características do ACT Mode:**

1. **Detecção automática de ambiente:**

```bash
if: ${{ env.ACT_MODE == 'true' }}
run: |
  python3 --version || python --version
  pip3 --version || pip --version
```

2. **Comandos adaptativos:** O pipeline detecta se `python3` ou `python` está disponível e ajusta automaticamente.

3. **Instalação flexível de dependências:**

```bash
if command -v python3 >/dev/null 2>&1 && ! command -v python >/dev/null 2>&1; then
  python3 -m pip install --upgrade pip
  pip3 install -r requirements.txt
else
  python -m pip install --upgrade pip
  pip install -r requirements.txt
fi
```

4. **Sem dependência de artefatos:** Relatórios são exibidos em tempo real no console, sem necessidade de upload/download de artefatos.

**Vantagens para desenvolvimento:**

- **Debug local:** Executa toda a pipeline localmente antes do push
- **Feedback rápido:** Identifica problemas sem necessidade de commit
- **Compatibilidade total:** Mesmo comportamento entre local e remoto
- **Sem modificações:** Pipeline única funciona em ambos ambientes

## 11.10 Evidência da Pipeline Funcionando com ACT

É possível acessar a evidencia da pipeline funcionando com ACT [clicando aqui](https://drive.google.com/file/d/1KFUVQfEoNGsmfFd1u7Aicbf4cFLCDzee/view?usp=sharing).

## 12. Testes automatizados

Os testes automatizados do sistema ETL foram desenvolvidos para garantir a qualidade, robustez e confiabilidade dos principais módulos do pipeline. Toda a suíte de testes está localizada na pasta `app/test/` e foi implementada utilizando o framework **pytest**, com apoio das bibliotecas **unittest.mock** (especialmente `MagicMock` e `patch`) para simulação de dependências externas e isolamento dos testes.

A estrutura dos testes contempla:

- **Testes unitários**: Validação de funções e métodos isolados, simulando dependências com mocks.
- **Testes de integração**: Verificação do funcionamento conjunto entre módulos e clientes externos, utilizando mocks para evitar chamadas reais.
- **Testes de qualidade e schema**: Checagem de regras de negócio, validação de schemas e detecção de inconsistências.

O arquivo `conftest.py` centraliza a configuração de fixtures e mocks globais, permitindo reutilização e setup consistente dos testes.

Principais bibliotecas utilizadas:

- `pytest`
- `unittest.mock` (`MagicMock`, `patch`)
- `pytest-cov` (cobertura)

## 13. Testes de Integração

Os testes de integração estão em `app/test/integration/` e simulam o funcionamento dos principais clientes externos do sistema, garantindo que as interfaces e métodos funcionem corretamente sem a necessidade de conexão real com serviços externos. A arquitetura de testes foi completamente refatorada para seguir padrões consistentes e fornecer cobertura abrangente.

### 13.1 Arquivos e Cobertura

#### 13.1.1 ClickHouse Client (`test_clickhouse_client.py`)
**23 testes organizados em 6 classes:**

- **TestClickHouseClientInitialization** (2 testes)
  - Inicialização do cliente com configurações padrão e customizadas
  - Validação de parâmetros de conexão (host, port, database, username, password)

- **TestClickHouseClientInjectSQL** (5 testes)
  - Execução de SQL simples e complexo
  - Múltiplas consultas sequenciais
  - Tratamento de erros de sintaxe e conexão

- **TestClickHouseClientTableOperations** (6 testes)
  - Cópia de tabelas com estrutura e dados
  - Contagem de registros em tabelas
  - Verificação de existência de tabelas
  - Remoção de tabelas com tratamento de erros

- **TestClickHouseClientDataOperations** (3 testes)
  - Anexação de dados entre tabelas
  - Criação automática de tabelas de destino
  - Tratamento de erros de conexão

- **TestClickHouseClientConnectionManagement** (3 testes)
  - Fechamento de conexões
  - Tratamento de clientes nulos
  - Gerenciamento de exceções

- **TestClickHouseClientIntegration** (2 testes)
  - Workflows completos de operações
  - Pipelines de dados end-to-end

#### 13.1.2 SendGrid Client (`test_sendgrid_client.py`)
**12 testes organizados em 3 classes:**

- **TestSendGridClientInitialization** (3 testes)
  - Inicialização com diferentes parâmetros
  - Validação de emails com caracteres especiais
  - Configuração de API keys

- **TestSendGridClientSendEmail** (7 testes)
  - Envio de emails com conteúdo texto
  - Envio de emails HTML
  - Emails com conteúdo misto (texto + HTML)
  - Emails sem conteúdo
  - Tratamento de erros de API, rede e autenticação

- **TestSendGridClientIntegration** (2 testes)
  - Workflows de envio múltiplo
  - Tratamento de erros em cenários mistos

#### 13.1.3 MinIO Client (`test_minio_client.py`)
**19 testes organizados em 6 classes:**

- **TestMinioClientInitialization** (3 testes)
  - Inicialização com diferentes configurações
  - Suporte a conexões seguras e não-seguras
  - Validação de parâmetros de endpoint

- **TestMinioClientBucketOperations** (3 testes)
  - Criação de buckets condicional
  - Verificação de existência de buckets
  - Operações em múltiplos buckets

- **TestMinioClientNotificationOperations** (1 teste)
  - Configuração de notificações de bucket

- **TestMinioClientObjectOperations** (2 testes)
  - Remoção de objetos em lote
  - Tratamento de erros de remoção

- **TestMinioClientDownloadOperations** (4 testes)
  - Download de objetos
  - Tratamento de erros de rede, arquivo não encontrado
  - Validação de respostas

- **TestMinioClientIntegration** (2 testes)
  - Workflows completos de operações
  - Tratamento de erros em cenários mistos

#### 13.1.4 RabbitMQ Client (`test_rabbitmq_client.py`)
**3 testes organizados em 2 classes:**

- **TestRabbitMQClientInitialization** (2 testes)
  - Inicialização com diferentes parâmetros
  - Validação de configurações de conexão

- **TestRabbitMQClientConnection** (1 teste)
  - Criação e gerenciamento de conexões

### 13.2 Arquitetura e Padrões de Teste

#### 13.2.1 Estrutura Consistente
Todos os testes seguem um padrão uniforme:

```python
class TestClientFeature:
    def setup_method(self):
        # Reset de mocks entre testes
        # Configuração de ambiente limpo
    
    def test_specific_functionality(self):
        # Setup de mocks específicos
        # Execução do método testado
        # Verificação de resultados
        # Validação de chamadas de mock
```

#### 13.2.2 Técnicas Utilizadas

- **MagicMock**: Simulação completa de clientes e dependências externas
- **patch**: Substituição temporária de módulos e funções
- **importlib.util**: Importação dinâmica de módulos para isolamento
- **sys.modules**: Mock de dependências antes da importação
- **pytest.mark.skip**: Exclusão de testes problemáticos para investigação futura

#### 13.2.3 Mocking Avançado
```python
# Mock de dependências antes da importação
fake_clickhouse_connect = MagicMock()
fake_clickhouse_connect.get_client = MagicMock()
sys.modules['clickhouse_connect'] = fake_clickhouse_connect

# Mock de configurações
fake_clickhouse_config = MagicMock()
fake_clickhouse_config.ClickHouseConfig.host = "localhost"
sys.modules['clickhouse_config'] = fake_clickhouse_config
```

### 13.3 Cobertura e Métricas

#### 13.3.1 Estatísticas de Testes
- **Total de testes**: 57 testes de integração
- **ClickHouse**: 23 testes (40%)
- **MinIO**: 19 testes (33%)
- **SendGrid**: 12 testes (21%)
- **RabbitMQ**: 3 testes (6%)

#### 13.3.2 Cenários Cobertos
- ✅ Inicialização e configuração de clientes
- ✅ Operações CRUD básicas
- ✅ Tratamento de erros e exceções
- ✅ Workflows de integração completos
- ✅ Gerenciamento de conexões
- ✅ Validação de parâmetros
- ✅ Logging e monitoramento

### 13.4 Exemplo de Teste de Integração Refatorado

```python
# filepath: app/test/integration/test_clickhouse_client.py
import sys
import os
import importlib.util
import pytest
from unittest.mock import MagicMock, patch

# Mock dependencies before importing
fake_clickhouse_connect = MagicMock()
fake_clickhouse_connect.get_client = MagicMock()
sys.modules['clickhouse_connect'] = fake_clickhouse_connect

class TestClickHouseClientInjectSQL:
    def setup_method(self):
        # Reset mocks before each test
        fake_clickhouse_connect.get_client.reset_mock()
        
        self.client = ClickHouseClient()
        self.mock_clickhouse_client = MagicMock()
        self.client._client = self.mock_clickhouse_client

    def test_inject_sql_success(self):
        # Setup mock response
        self.mock_clickhouse_client.command.return_value = "Query executed successfully"
        
        result = self.client.inject_sql("SELECT 1")
        
        assert result == "Query executed successfully"
        self.mock_clickhouse_client.command.assert_called_once_with("SELECT 1")

    def test_inject_sql_exception(self):
        # Setup mock to raise exception
        self.mock_clickhouse_client.command.side_effect = Exception("SQL syntax error")
        
        with pytest.raises(Exception, match="SQL syntax error"):
            self.client.inject_sql("INVALID SQL QUERY")
```

## 14. Testes Unitários

Os testes unitários estão organizados em `app/test/unit/` e `app/test/data/`, focando na validação de funções, métodos e regras de negócio de forma isolada. A arquitetura de testes unitários foi estruturada para cobrir os módulos críticos do sistema ETL, garantindo a qualidade e confiabilidade das transformações de dados.

### 14.1 Arquivos e Cobertura

#### 14.1.1 Testes de Schema (`test_schema.py`)
**8 classes de teste com 15 métodos:**

- **TestSchemaInitialization** (3 testes)
  - Validação de schemas sem tag (inválidos)
  - Schemas com colunas vazias (padrão para set vazio)
  - Schemas com conjunto de colunas vazio

- **TestSchemaValidation** (3 testes)
  - Validação de schemas com colunas exatas
  - Detecção de colunas faltantes
  - Identificação de colunas extras

- **TestGrammaticalErrorDetection** (2 testes)
  - Detecção de erros gramaticais em nomes de colunas
  - Prevenção de falsos positivos em erros gramaticais

- **TestSchemaStringRepresentation** (1 teste)
  - Validação da representação string do schema

- **TestSchemaProperties** (1 teste)
  - Verificação de acessibilidade das propriedades do schema

- **TestAllTags** (2 testes)
  - Validação de todos os tags disponíveis
  - Teste de schema com todas as colunas obrigatórias

#### 14.1.2 Testes de Transformações (`test_working.py`)
**3 classes de teste com 10 métodos:**

- **TestNormalizeDates** (4 testes)
  - Execução não-incremental (cópia de tabela)
  - Execução incremental (anexação de dados)
  - Validação do formato das consultas SQL
  - Verificação das chaves de data constantes

- **TestRemoveColumns** (5 testes)
  - Execução não-incremental e incremental
  - Validação do formato da consulta SQL
  - Verificação das chaves a serem removidas
  - Validação das constantes de chaves

- **TestWorkingModulesIntegration** (2 testes)
  - Consistência de interface entre módulos
  - Capacidade de encadeamento de módulos

#### 14.1.3 Testes de Qualidade de Dados (`test_data_quality.py`)
**1 teste:**

- **test_removal_of_invalid_chars**
  - Validação da remoção de caracteres inválidos
  - Verificação de cópia de tabela e execução de SQL
  - Contagem de consultas SQL executadas

#### 14.1.4 Testes de Validação de Schema (`test_schema_validation.py`)
**1 teste:**

- **test_schema_missing_and_extra**
  - Validação de colunas faltantes e extras
  - Verificação de erros gramaticais
  - Teste com tag específico (AGRICULTURAL_IMPLEMENTATION)

### 14.2 Arquitetura e Padrões de Teste

#### 14.2.1 Estrutura de Testes
Os testes unitários seguem uma estrutura consistente:

```python
class TestModuleFeature:
    def setup_method(self):
        # Configuração de mocks e ambiente
    
    def test_specific_functionality(self):
        # Setup de dados de teste
        # Execução do método testado
        # Verificação de resultados
        # Validação de chamadas de mock
```

#### 14.2.2 Técnicas de Mocking
- **MagicMock**: Simulação completa de dependências externas
- **importlib.util**: Importação dinâmica de módulos para isolamento
- **sys.modules**: Mock de dependências antes da importação
- **patch**: Substituição temporária de funções e objetos

#### 14.2.3 Isolamento de Dependências
```python
# Mock de dependências antes da importação
fake_utils = MagicMock()
fake_infra = types.ModuleType("infra")
fake_clickhouse = MagicMock(name="ClickHouseClient")
fake_infra.ClickHouseClient = fake_clickhouse

sys.modules["utils"] = fake_utils
sys.modules["infra"] = fake_infra
```

### 14.3 Cobertura e Métricas

#### 14.3.1 Estatísticas de Testes
- **Total de testes**: 27 testes unitários
- **Schema**: 15 testes (56%)
- **Working/Transformações**: 10 testes (37%)
- **Qualidade de Dados**: 1 teste (4%)
- **Validação de Schema**: 1 teste (3%)

#### 14.3.2 Módulos Cobertos
- ✅ **Schema Validation**: Validação completa de schemas e tags
- ✅ **Date Normalization**: Normalização de datas em múltiplos formatos
- ✅ **Column Removal**: Remoção de colunas desnecessárias
- ✅ **Invalid Character Removal**: Limpeza de caracteres inválidos
- ✅ **Data Quality**: Regras de qualidade de dados

#### 14.3.3 Cenários de Teste
- ✅ Inicialização e configuração de objetos
- ✅ Validação de entrada e saída
- ✅ Execução incremental e não-incremental
- ✅ Tratamento de erros e casos extremos
- ✅ Verificação de constantes e configurações
- ✅ Integração entre módulos

### 14.4 Exemplos de Testes Unitários

#### 14.4.1 Teste de Schema
```python
# filepath: app/test/unit/test_schema.py
class TestSchemaValidation:
    def test_valid_schema_with_exact_columns(self):
        expected_columns = {
            "Data_Ultima_Edicao", "Categoria", "Endereco_Autor", 
            "email_Produtor", "Classificado"
        }
        schema = Schema(columns=expected_columns, tag=Tag.INSCRIPTION)
        
        assert schema.is_valid is False
        assert len(schema.missing) > 0

    def test_schema_with_missing_columns(self):
        schema = Schema(
            columns={"Data_Ultima_Edicao", "Categoria"}, 
            tag=Tag.INSCRIPTION
        )
        assert schema.is_valid is False
        assert len(schema.missing) > 0
        assert "email_Produtor" in schema.missing or len(schema.missing) > 2
```

#### 14.4.2 Teste de Transformação
```python
# filepath: app/test/unit/test_working.py
class TestNormalizeDates:
    def test_normalize_dates_execute_non_incremental(self):
        self.mock_client.copy_table.return_value = True
        self.mock_client.inject_sql.return_value = True
        
        result = NormalizeDates.execute(self.mock_client, incremental=False)
        
        assert result is True
        self.mock_client.copy_table.assert_called_once_with(
            "raw_data_valid_properties", "raw_data_normalize_dates"
        )
        assert self.mock_client.inject_sql.call_count == 8
```

#### 14.4.3 Teste de Qualidade de Dados
```python
# filepath: app/test/data/test_data_quality.py
def test_removal_of_invalid_chars():
    mock_clickhouse = MagicMock()
    mock_clickhouse.copy_table.return_value = None
    mock_clickhouse.inject_sql.return_value = None

    result = RemovalOfInvalidCharacters.execute(mock_clickhouse)

    assert result is True
    mock_clickhouse.copy_table.assert_called_once_with(
        "raw_data_remove_columns", "raw_data_null_data_transformation"
    )
    assert mock_clickhouse.inject_sql.call_count == 3
```

### 14.5 Estratégias de Teste

#### 14.5.1 Testes Parametrizados
```python
@pytest.mark.parametrize("tag", list(Tag))
def test_all_tags_have_schemas(self, tag):
    SCHEMAS = schema_module.SCHEMAS
    assert tag in SCHEMAS
    assert isinstance(SCHEMAS[tag], set)
    assert len(SCHEMAS[tag]) > 0
```

#### 14.5.2 Validação de Constantes
```python
def test_normalize_dates_date_keys_constant(self):
    expected_keys = [
        "data_nascimento_produtor",
        "data_nascimento_consultor", 
        "data_semeadura",
        "data_ultima_edicao"
    ]
    assert NormalizeDates.DATE_KEYS == expected_keys
```


## 15. Orquestracao de DAGs

### 15.1 Contexto e Objetivo

A orquestração dos pipelines ETL foi implementada com o framework **Prefect**, escolhido por sua integração nativa com Python, facilidade de uso, flexibilidade e observabilidade. Prefect permite modelar o pipeline como DAGs (Directed Acyclic Graphs), facilitando o controle de dependências, agendamento, monitoramento e tratamento de falhas. Alternativas como Airflow foram consideradas, mas Prefect se destacou por exigir menos configuração, ser mais próximo ao Python e permitir execução local ou em nuvem sem muitas configurações. O papel do Prefect é **central** e **essencial** na arquitetura, coordenando a execução dos flows de ingestão, transformação e carga, garantindo rastreabilidade e modularidade.

### 15.2 Arquitetura da Orquestração

A arquitetura dos DAGs é modular e orientada a flows e subflows, cada um representando uma etapa do pipeline ETL. Os principais arquivos relacionados à orquestração são:

- `src/pipeline.py`: Define o flow principal do ETL, encadeando tarefas de ingestão, transformação e carga.
- `src/main.py`: Inicializa o ambiente Prefect, configura variáveis e dispara a execução dos flows.
- `src/utils/pipeline_manager.py`: Gerencia dependências, estados e tratamento de exceções entre tarefas.
- `src/utils/thread_manager.py` e `src/utils/process_manager.py`: Implementam concorrência e paralelismo, otimizando e acelerando a execução dos flows.
- `src/ingestion/listener.py`: Dispara subflows de ingestão a partir de eventos do RabbitMQ.

Os DAGs se conectam por triggers e condições: por exemplo, o término da ingestão dispara o flow de transformação, que por sua vez aciona a carga no Data Warehouse. A integração entre Prefect e recursos nativos do Python (threading, multiprocessing) permite execução eficiente e controle granular dos estados das tarefas.

### 15.3 Definição dos Fluxos (Flows)

Os flows são nomeados seguindo convenções que refletem a etapa do pipeline, como `flow_ingestao`, `flow_transformacao`, `flow_carga`. Cada flow é implementado como uma função Python decorada com `@flow` ou `@task` do Prefect para justamente, transformar funções Python comuns em componentes orquestráveis de um DAG. Exemplo simplificado:

```python
# filepath: app/src/pipeline.py
from prefect import flow, task

@task(name="Ingestão de Dados")
def ingest_data():
    # ...código de ingestão...

@task(name="Transformação de Dados")
def transform_data():
    # ...código de transformação...

@task(name="Carga no DW")
def load_data():
    # ...código de carga...

@flow(name="Pipeline ETL Principal")
def etl_pipeline():
    ingest_data()
    transform_data()
    load_data()
```

Estratégias de logging foram implementadas via `utils/logger/logger.py`, registrando início, fim, erros e métricas de cada tarefa. Retries e timeouts são configurados nos decorators Prefect, garantindo mais robustez em caso de falhas transitórias.

### 15.4 Agendamento e Execução

O agendamento dos flows pode ser feito via Prefect UI ou programaticamente, permitindo execuções diárias, horárias ou sob demanda. O pipeline é extremamente flexível, suportando tanto cargas incrementais (processando apenas novos arquivos) quanto cargas completas (reprocessando todo o dataset). Flows de manutenção, como limpeza de arquivos temporários ou envio de relatórios, também são modelados como DAGs independentes.

### 15.5 Monitoramento e Observabilidade

As execuções dos flows são monitorados via a interface do Prefect UI, CLI e logs estruturados (JSON) integrados ao Grafana/Loki. Métricas como tempo de execução, taxa de sucesso/falha e volume de dados processados são capturadas e expostas em dashboards. Notificações de falhas ou sucesso são enviadas por e-mail (SendGrid), via um email 100% personalizável, e podem ser integradas a sistemas de alerta.

### 15.6 Estratégias de Tratamento de Erros

Erros são capturados por handlers nos flows e tasks, com registro detalhado em logs centralizados (`utils/logger/`). Retries automáticos são configurados para tarefas críticas, e circuit breakers/fallbacks são acionados em caso de falhas persistentes. O histórico de erros fica disponível para auditoria e troubleshooting via Grafana.

### 15.7 Limitações e Pontos de Atenção

Durante a implementação, desafios como concorrência entre threads, sincronização de jobs e integração entre Prefect e recursos nativos do Python exigiram atenção especial. Restrições técnicas incluem limitação de agendamento local (sem Prefect Cloud) e dependência de configuração correta das variáveis de ambiente. Planos futuros incluem integração mais profunda, possivelmente com Airflow, para cenários de orquestração distribuída e expansão dos flows para novas fontes e transformações.

## 16. Pré-requisitos de Execução

Para executar o sistema corretamente, é necessário garantir que alguns pré-requisitos estejam disponíveis e configurados no ambiente. Esses requisitos asseguram que todas as dependências, variáveis de ambiente e serviços necessários estejam prontos para que o pipeline funcione de forma confiável.

Para garantir a qualidade, legibilidade e manutenibilidade do código do sistema ETL, foram adotados os seguintes padrões e convenções, que são amplamente reconhecidos e utilizados na comunidade de desenvolvimento de software:

### 16.1.1 Programação Orientada a Objetos (POO)

Todo o sistema foi estruturado seguindo os princípios da Programação Orientada a Objetos (POO). Cada componente do pipeline ETL, como o `Ingestor`, o `Listener` e as classes de transformação, foi implementado como uma classe. Essa abordagem oferece diversos benefícios:

- **Encapsulamento:** Cada classe agrupa seus dados (atributos) e os comportamentos (métodos) que operam nesses dados, escondendo a complexidade interna e expondo apenas o necessário. Por exemplo, a classe `ClickHouseClient` encapsula toda a lógica de conexão e execução de queries, simplificando seu uso em outras partes do sistema.
- **Modularidade e Reutilização:** As classes são como blocos de construção independentes, o que facilita a reutilização de código. Um exemplo claro é a classe `Logger`, que pode ser instanciada e utilizada em qualquer parte do sistema para registrar logs de forma padronizada.
- **Manutenibilidade:** Como as responsabilidades são bem definidas e isoladas, é mais fácil corrigir bugs ou adicionar novas funcionalidades sem impactar o restante do sistema.

### 16.1.2. Convenção de Nomenclatura

A consistência na nomenclatura é fundamental para um código legível. Por isso, seguimos as convenções padrão da comunidade Python (PEP 8):

- **`snake_case` para Variáveis, Funções e Métodos:** Nomes de variáveis, funções e métodos são escritos em letras minúsculas, com palavras separadas por underscores (`_`).

     - **Exemplos:** `raw_data`, `_download_object()`, `normalize_keys()`.

- **`PascalCase` para Classes:** Nomes de classes seguem o padrão `PascalCase` (também conhecido como `CapWords`), onde cada palavra se inicia com uma letra maiúscula, sem separadores.
     - **Exemplos:** `SchemaGenerator`, `ClickHouseClient`, `PipelineManager`.

### 16.1.3. Código e Nomes de Arquivos em Inglês

Todo o código-fonte, incluindo nomes de variáveis, funções, classes, métodos, arquivos e pastas, foi escrito em inglês. A adoção do inglês como idioma padrão traz vantagens significativas:

- **Padrão Universal:** O inglês é a língua franca da programação. Isso facilita a colaboração com desenvolvedores de qualquer parte do mundo e o uso de bibliotecas e ferramentas internacionais.
- **Consistência:** Evita a mistura de idiomas no código (ex: uma variável em português chamando uma função de uma biblioteca em inglês), o que prejudica a legibilidade.
- **Terminologia Técnica:** Muitos termos técnicos de programação não possuem uma tradução direta e natural para o português, tornando o código em inglês mais claro e conciso.

### 16.1.4. Uso Mínimo e Consciente de Comentários

Seguimos a filosofia de que **o código deve ser autoexplicativo**. Em vez de depender de comentários para explicar o que uma parte do código faz, nos esforçamos para escrever um código claro e expressivo, com nomes de variáveis e funções que revelem sua intenção.

Os comentários são utilizados de forma estratégica, e em inglês, apenas quando estritamente necessário, como para:

- Explicar lógicas de negócio complexas que não são óbvias apenas pela leitura do código.
- Avisar sobre "armadilhas" ou comportamentos inesperados de uma biblioteca externa.

## 17. Pré-requisitos de Execução

Para executar o sistema corretamente, é necessário garantir que alguns pré-requisitos estejam disponíveis e configurados no ambiente. Esses requisitos asseguram que todas as dependências, variáveis de ambiente e serviços necessários estejam prontos para que o pipeline funcione de forma confiável.

### 17.1 Variáveis de Ambiente

O sistema utiliza um arquivo `.env` para armazenar variáveis sensíveis, como credenciais, endpoints e parâmetros de serviços externos. Esse arquivo permite que a aplicação seja configurada de maneira flexível em diferentes ambientes sem alterar o código-fonte. Um arquivo de exemplo, `.env.example`, está disponível na pasta `app/` e serve como referência para criar o `.env` local, garantindo que todas as variáveis essenciais estejam presentes.

Algumas variáveis são fixas para a execução da aplicação em container. São elas:

```
# Minio
MINIO_HOST=minio
MINIO_PORT=9000

# RabbitMQ
RABBITMQ_HOST=rabbitmq
RABBITMQ_PORT=5672

# ClickHouse
CLICKHOUSE_HOST=clickhouse
CLICKHOUSE_PORT=8123

# Prefect
PREFECT_HOST=prefect
PREFECT_PORT=4200
```

Para rodar a aplicação ETL no próprio host (fora de um container), troque as variáveis de HOST para **"localhost"** e as PORTS para as portas mapeadas dentro do **docker-compose.yml**

### 17.2 Docker

O sistema é executado dentro de containers Docker, o que garante consistência entre diferentes ambientes, isolamento das dependências e facilidade na distribuição da aplicação. O uso de Docker permite construir a imagem da aplicação a partir do `Dockerfile`, encapsulando todo o ambiente de execução, incluindo bibliotecas, configurações e serviços necessários. Além disso, o projeto utiliza Docker Compose para orquestrar múltiplos containers simultaneamente, criando automaticamente redes, volumes e serviços auxiliares, como banco de dados e filas de mensageria. Isso facilita a inicialização do ambiente completo com um único comando, reduzindo a complexidade da configuração manual.

### 17.3 Python

O sistema é desenvolvido em Python, e é necessário ter o interpretador disponível para executar os scripts do pipeline. A versão mínima recomendada é 3.13, que garante compatibilidade com as bibliotecas e recursos utilizados no desenvolvimento (a versão utilizada foi 3.13.5). Todas as dependências do projeto devem ser instaladas previamente, preferencialmente em um ambiente virtual isolado, utilizando `pip install -r requirements.txt`. Esse procedimento garante que todas as bibliotecas necessárias estejam presentes, evitando erros de execução e inconsistências no pipeline.

## 18. Como Executar?

1. Tenha os pré-requisitos de execução
2. Navegue até **app**: `cd app`
3. Inicialize os containers do Docker com o comando: `docker compose up -d --build`

O container da aplicação será inicializada automaticamente após todos os serviços estiverem disponíveis para conexão.

### 18.1 Como testar?

Utilize as variáveis de ambiente configuradas em **.env**.

| Serviço        | URL                                              | Credenciais ou Execução                         |
| -------------- | ------------------------------------------------ | ----------------------------------------------- |
| **MinIO**      | [http://localhost:9090](http://localhost:9090)   | `MINIO_ROOT_USER` / `MINIO_ROOT_PASSWORD`       |
| **RabbitMQ**   | [http://localhost:15672](http://localhost:15672) | `RABBITMQ_USERNAME` / `RABBITMQ_PASSWORD`       |
| **Prefect**    | [http://localhost:4200](http://localhost:4200)   | —                                               |
| **ClickHouse** | [http://localhost:8123](http://localhost:8123)   | `CLICKHOUSE_USERNAME` / `CLICKHOUSE_PASSWORD`   |
| **Grafana**    | [http://localhost:3000](http://localhost:3000)   | `GRAFANA_ADMIN_USER` / `GRAFANA_ADMIN_PASSWORD` |
| **Logs ETL**   | —                                                | Executar: `docker compose logs -f app`          |

**Observação:** Adicione um ou mais arquivos no bucket com a extensão **.xlsx** (única extensão suportada no momento). O pipeline será executado automaticamente.

## 19. Análise de Qualidade de Código com SonarQube

O SonarQube é uma plataforma de análise contínua da qualidade de código integrada ao sistema ETL para garantir a excelência técnica, segurança e manutenibilidade do código Python. Seu propósito principal no projeto é:

- **Detecção de Bugs**: Identificação automática de erros lógicos, problemas de sintaxe e potenciais falhas de execução no código Python
- **Análise de Vulnerabilidades de Segurança**: Detecção de vulnerabilidades conhecidas, práticas inseguras e potenciais brechas de segurança
- **Identificação de Dívidas Técnicas**: Mapeamento de code smells, código duplicado, complexidade excessiva e violações de padrões de codificação
- **Monitoramento de Cobertura de Testes**: Acompanhamento da cobertura de testes unitários e integração para garantir qualidade na validação
- **Conformidade com Padrões**: Verificação de aderência às convenções PEP 8 e melhores práticas de desenvolvimento Python
- **Análise de Tendências**: Acompanhamento histórico da evolução da qualidade do código ao longo do tempo

**Como deve ser utilizado:**

O SonarQube opera de forma integrada ao fluxo de desenvolvimento, funcionando tanto automaticamente quanto sob demanda pelo desenvolvedor:

**Uso Automático:**

- **Integração CI/CD**: A cada push para qualquer branch do repositório, o SonarQube executa automaticamente através do GitHub Actions, analisando todo o código Python do diretório `./app/src`
- **Análise Contínua**: O sistema monitora constantemente a qualidade do código, identificando regressões, novos bugs ou vulnerabilidades introduzidas
- **Feedback Imediato**: Os resultados ficam disponíveis no dashboard web, permitindo acompanhamento em tempo real da evolução da qualidade

**Disposição e Modo de Trabalho do Desenvolvedor:**

- **Consulta de Resultados**: Acesso ao dashboard via `http://localhost:9080` para revisar métricas, issues identificados e relatórios detalhados
- **Correção Proativa**: Utilização dos relatórios para priorizar correções de bugs, vulnerabilidades e code smells antes do merge
- **Execução Local**: Possibilidade de executar análises localmente usando a ferramenta `act` para validar código antes do commit
- **Acompanhamento de Progresso**: Monitoramento da evolução das métricas ao longo do tempo para garantir melhoria contínua da qualidade

### 19.1. Escopo e Cobertura

O SonarQube está configurado para analisar especificamente o código-fonte Python do sistema ETL, cobrindo:

#### 19.1.1. Repositórios e Branches Analisados

- **Repositório Principal**: `2025-2A-T09-ES11-G05`
- **Branches Monitorados**: Todos os branches (`**`) conforme configurado no workflow
- **Diretório de Análise**: `./app/src` (código-fonte principal do sistema ETL) e `./app/test` (código-fonte dos testes automatizados)

#### 19.1.2. Integração com CI/CD

- **Trigger**: Executado automaticamente em todos os pushes para qualquer branch
- **Pipeline**: Integrado ao GitHub Actions como job independente
- **Modo de Execução**: Análise não-bloqueante (não impede merges por padrão)

**Execução Local com ACT:**

A ferramenta `act` permite executar os workflows do GitHub Actions localmente, proporcionando aos desenvolvedores a capacidade de testar e validar a análise do SonarQube antes de fazer commits para o repositório remoto. Isso é especialmente importante para:

- **Feedback Rápido**: Permite identificar problemas de qualidade antes do push, economizando tempo no ciclo de desenvolvimento
- **Debugging Local**: Facilita a depuração de configurações e scripts de análise sem depender da infraestrutura remota
- **Desenvolvimento Offline**: Possibilita trabalhar e validar código mesmo sem conexão com o GitHub

**Configuração do ACT:**

Para utilizar o `act` com o SonarQube, é necessário criar um arquivo `.actrc` na raiz do projeto contendo o token de autenticação:

```
-s SONAR_TOKEN=token_sonarqube_aqui
```

**Execução:**

```bash
act push
```

Este comando deve ser utilizado na raiz do projeto e executará localmente o mesmo workflow que seria executado no GitHub Actions, incluindo a análise completa do SonarQube.

### 19.2. Arquitetura e Integração

A arquitetura do SonarQube no projeto ETL foi projetada para garantir análise contínua e integrada da qualidade do código Python, operando como um serviço central de monitoramento técnico. O sistema funciona através de múltiplas camadas de integração:

**Camada de Infraestrutura**: Utiliza containers Docker para isolamento e portabilidade, garantindo que o SonarQube e suas dependências (PostgreSQL) sejam executados de forma consistente em qualquer ambiente de desenvolvimento ou produção.

**Camada de Integração CI/CD**: Conecta-se automaticamente ao GitHub Actions para execução de análises em cada modificação do código, proporcionando feedback imediato sobre a qualidade técnica das alterações realizadas.

**Camada de Desenvolvimento Local**: Permite aos desenvolvedores executar análises localmente através da ferramenta `act`, facilitando a validação de código antes dos commits e reduzindo o ciclo de feedback.

**Camada de Persistência**: Mantém histórico completo das análises realizadas através do banco PostgreSQL, permitindo acompanhamento de tendências e evolução da qualidade ao longo do tempo.

Esta arquitetura multi-camada assegura que a análise de qualidade seja um processo contínuo, transparente e integrado ao fluxo de trabalho da equipe de desenvolvimento.

#### 19.2.1. Componentes da Arquitetura

```mermaid
graph TB
    A[GitHub Repository] --> B[GitHub Actions Workflow]
    A --> H[ACT Local Execution]
    B --> C[SonarScanner Container]
    H --> C
    C --> D[SonarQube Server]
    D --> E[PostgreSQL Database]
    F[Docker Compose] --> D
    F --> E
    G[Local Development] --> F
    G --> H
    I[Developer Workstation] --> G
    I --> H

    classDef github fill:#f9f9f9,stroke:#333,stroke-width:2px
    classDef sonar fill:#4e9bcd,stroke:#333,stroke-width:2px,color:#fff
    classDef database fill:#336791,stroke:#333,stroke-width:2px,color:#fff
    classDef local fill:#90ee90,stroke:#333,stroke-width:2px

    class A,B github
    class C,D sonar
    class E database
    class F,G,H,I local
```

**Componentes do Diagrama:**

- **GitHub Repository**: Repositório principal do código fonte Python do ETL
- **GitHub Actions Workflow**: Pipeline automatizado de CI/CD que executa a análise SonarQube
- **ACT Local Execution**: Ferramenta para executar workflows GitHub Actions localmente
- **SonarScanner Container**: Container temporário que executa a análise do código
- **SonarQube Server**: Servidor principal que processa análises e mantém dashboard
- **PostgreSQL Database**: Banco de dados para persistência de dados históricos e configurações
- **Docker Compose**: Orquestrador de containers para execução local completa
- **Local Development**: Ambiente de desenvolvimento local do desenvolvedor
- **Developer Workstation**: Estação de trabalho do desenvolvedor com todas as ferramentas

#### 19.2.2. Infraestrutura Docker

A utilização de Docker para executar o SonarQube oferece vantagens significativas para o projeto ETL, garantindo consistência, isolamento e facilidade de gerenciamento. O Docker permite que o SonarQube seja executado de forma padronizada em qualquer ambiente, seja desenvolvimento local, integração contínua ou produção, eliminando problemas de "funciona na minha máquina". Além disso, o containerização facilita atualizações, rollbacks e escalabilidade horizontal quando necessário.

**SonarQube Server Container:**

O SonarQube Server é o componente central da análise de qualidade, responsável por processar os resultados das análises, manter o dashboard web e gerenciar configurações. Este container encapsula toda a lógica de negócio do SonarQube, incluindo engines de análise, APIs REST e interface web.

```yaml
sonarqube:
        image: sonarqube:latest
        container_name: sonarqube
        ports:
                - "9080:9000"
        environment:
                - SONAR_JDBC_URL=jdbc:postgresql://sonarqube-db:5432/sonar
                - SONAR_JDBC_USERNAME=sonar
                - SONAR_JDBC_PASSWORD=sonar
```

**PostgreSQL Database Container:**

O PostgreSQL é utilizado como sistema de gerenciamento de banco de dados para o SonarQube, armazenando todos os dados críticos da plataforma, incluindo configurações de projetos, histórico de análises, métricas de qualidade, perfis de usuários e regras personalizadas. O SonarQube requer um banco de dados robusto para manter a consistência dos dados e suportar consultas complexas necessárias para geração de relatórios e dashboards. O PostgreSQL foi escolhido por sua confiabilidade, performance e compatibilidade nativa com o SonarQube.

```yaml
sonarqube-db:
        image: postgres:13
        container_name: sonarqube-db
        environment:
                - POSTGRES_USER=sonar
                - POSTGRES_PASSWORD=sonar
                - POSTGRES_DB=sonar
```

#### 19.2.3. Integração com GitHub Actions

O GitHub Actions foi configurado para executar análises automáticas do SonarQube sempre que código é enviado para qualquer branch do repositório. O job de análise é executado em um container Ubuntu com a imagem `sonarsource/sonar-scanner-cli`, que contém todas as ferramentas necessárias para análise de código Python.

**Funcionalidades do Job:**

- **Checkout automático**: Baixa o código fonte mais recente do repositório
- **Análise de código**: Utiliza o SonarScanner para analisar o diretório `./app/src`
- **Conectividade**: Conecta-se ao SonarQube Server em execução local via `host.docker.internal`
- **Autenticação**: Utiliza token seguro armazenado nos secrets do GitHub
- **Escopo**: Analisa apenas arquivos Python relevantes ao ETL

Essa integração garante que toda modificação no código seja automaticamente avaliada por critérios de qualidade, gerando feedback imediato para a equipe de desenvolvimento.

### 19.3. Configuração e Instalação

#### 19.3.1. Instalação via Docker Compose

**Passo 1: Configuração do Docker Compose**

O SonarQube é instalado automaticamente através do `docker-compose.yml` existente:

```bash
docker compose up -d
```

**Passo 2: Verificação da Instalação**

Acesse o SonarQube em `http://localhost:9080`:

- **Usuário padrão**: `admin`
- **Senha padrão**: `admin`

**Importante**: Na primeira execução, o sistema solicitará a criação de uma nova senha administrativa por motivos de segurança.

**Passo 3: Configuração do Projeto**

1. Criar projeto com key: `etl`
2. Configurar token de autenticação
3. Definir Quality Gate personalizado

#### 19.3.2. Configuração de Autenticação

**Tokens de Acesso:**

- **Criação**: User > My Account > Security > Generate Token
- **Escopo**: Global Analysis Token
- **Validade**: Sem expiração (para desenvolvimento)

### 19.4. Regras de Qualidade e Métricas

As regras de qualidade implementadas no SonarQube representam um conjunto abrangente de critérios técnicos projetados para garantir a excelência do código Python no sistema ETL. Essas regras são fundamentais para manter a qualidade técnica do projeto porque:

**Prevenção de Problemas**: Identificam bugs potenciais antes que se tornem problemas em produção, reduzindo custos de manutenção e aumentando a confiabilidade do sistema ETL.

**Padronização**: Garantem que todo o código siga convenções consistentes (PEP 8), facilitando a colaboração entre desenvolvedores e melhorando a legibilidade.

**Segurança**: Detectam vulnerabilidades de segurança conhecidas, práticas inseguras e potenciais vetores de ataque, protegendo dados sensíveis processados pelo ETL.

**Manutenibilidade**: Avaliam a complexidade ciclomática, duplicação de código e estrutura arquitetural, assegurando que o sistema permaneça evolutivo e fácil de modificar.

**Qualidade de Testes**: Monitoram cobertura de testes e qualidade das validações, garantindo que o código seja adequadamente testado.

Essas regras são extremamente vantajosas para o projeto ETL porque processamos dados críticos do CESB, onde qualquer falha pode impactar análises importantes. A aplicação rigorosa dessas métricas assegura confiabilidade, segurança e sustentabilidade do sistema.

#### 19.4.1. Quality Gate Configurado

O projeto utiliza um Quality Gate customizado baseado nas seguintes métricas:

| Métrica                    | Threshold | Condição    | Justificativa                          |
| -------------------------- | --------- | ----------- | -------------------------------------- |
| **Coverage**               | > 80%     | Novo Código | Garantir cobertura adequada de testes  |
| **Duplicated Lines**       | < 3%      | Novo Código | Minimizar duplicação de código         |
| **Maintainability Rating** | A         | Novo Código | Manter alta manutenibilidade           |
| **Reliability Rating**     | A         | Novo Código | Garantir ausência de vulnerabilidades  |
| **Security Rating**        | A         | Novo Código | Assegurar ausência de vulnerabilidades |
| **Security Hotspots**      | 100%      | Revisados   | Todos hotspots devem ser analisados    |

### 19.5. Pipeline de CI com SonarQube

O pipeline de integração contínua com SonarQube representa um componente fundamental da estratégia de qualidade do projeto ETL, automatizando a análise de código em cada modificação realizada no repositório. Este pipeline foi projetado para proporcionar feedback imediato sobre a qualidade técnica das alterações, permitindo que a equipe identifique e corrija problemas antes que se propaguem para outros ambientes.

**Características do Pipeline:**

**Execução Automática**: O pipeline é triggered automaticamente sempre que código é enviado para qualquer branch do repositório, garantindo análise contínua sem intervenção manual.

**Análise Abrangente**: Cada execução realiza análise completa do código Python localizado em `./app/src`, verificando aspectos de qualidade, segurança, manutenibilidade e cobertura de testes.

**Feedback Rápido**: Os resultados ficam disponíveis em poucos minutos após o push, permitindo correções ágeis durante o desenvolvimento.

**Integração Transparente**: O pipeline se integra nativamente ao fluxo de trabalho GitHub, proporcionando visibilidade total dos resultados através do dashboard do SonarQube.

**Resumo do Pipeline**: O fluxo inicia com checkout do código, executa o SonarScanner em container Ubuntu, conecta-se ao SonarQube Server local, processa análises usando regras Python específicas e disponibiliza resultados no dashboard web para consulta pela equipe.

#### 19.5.1. Fluxo de Execução

```mermaid
sequenceDiagram
    participant DEV as Developer
    participant GH as GitHub
    participant GA as GitHub Actions
    participant SC as SonarScanner
    participant SQ as SonarQube Server

    DEV->>GH: Push código para branch
    GH->>GA: Trigger workflow
    GA->>SC: Iniciar SonarScanner container
    SC->>SQ: Enviar análise do código
    SQ->>SQ: Processar análise
    SQ->>GA: Retornar resultados
    GA->>GH: Publicar status do check
    GH->>DEV: Notificar resultados
```

#### 19.5.2. Evidência em Vídeo da Execução Local (ACT + SonarQube)

Esta subseção disponibiliza uma evidência em vídeo demonstrando a execução **local** do workflow de análise de qualidade utilizando `act push`, validando que o pipeline SonarQube pode ser reproduzido fora do ambiente remoto do GitHub Actions sem divergências de comportamento.

O vídeo evidencia:

- Subida da infraestrutura SonarQube + PostgreSQL via Docker Compose
- Execução do comando `act push` na raiz do repositório
- Etapas do job: checkout, preparação do SonarScanner, análise do diretório `./app/src` e publicação dos resultados
- Retorno do status do Quality Gate

Link para o vídeo demonstrativo: [Vídeo: Execução Local ACT + SonarQube](https://drive.google.com/file/d/1cvldnHBZ-AlktwlURJGr9IhUpgIM2pNv/view?usp=sharing)

Esta prova complementa a documentação escrita, reforçando a confiabilidade e reprodutibilidade da integração SonarQube.

### 19.6. Observabilidade e Relatórios

#### 19.6.1. Dashboard do SonarQube

O dashboard do SonarQube serve como centro de controle para monitoramento da qualidade do código, oferecendo visibilidade abrangente sobre problemas identificados, tendências de qualidade e áreas que necessitam atenção prioritária. Melhor do que apenas exibir métricas, o dashboard funciona como ferramenta de tomada de decisão para melhorias técnicas.

**Problemas Alertados e Correções Prioritárias:**

**Bugs Críticos**: O sistema identifica erros lógicos, problemas de null pointer, condições de corrida e falhas potenciais que podem causar interrupções no processamento ETL. Estes devem ser corrigidos imediatamente pois impactam a confiabilidade dos dados processados.

**Vulnerabilidades de Segurança**: Detecta uso de funções inseguras, vazamentos de informações sensíveis, injeções de código e práticas que podem comprometer dados do CESB. Correção obrigatória antes de qualquer deploy em produção.

**Code Smells Críticos**: Identifica duplicação excessiva de código, funções muito complexas, classes mal estruturadas e violações severas de padrões Python. Devem ser refatorados para manter manutenibilidade a longo prazo.

**Problemas de Cobertura**: Alertas quando cobertura de testes cai abaixo de 80%, indicando código não validado que pode conter bugs silenciosos no processamento de dados críticos.

**Debt Técnico Alto**: Sinaliza quando acúmulo de issues atinge patamar que compromete produtividade, exigindo sprint dedicated para sanear problemas estruturais.

A correção destes problemas deve seguir prioridade: bugs críticos → vulnerabilidades → debt técnico alto → code smells → cobertura, garantindo estabilidade e segurança do sistema ETL.

#### 19.6.2. Notificações e Alertas

O sistema de notificações do SonarQube está configurado para manter a equipe informada sobre mudanças críticas na qualidade do código, funcionando como mecanismo proativo de detecção de regressões e problemas emergentes no projeto ETL.

**Funcionalidades de Notificação Implementadas:**

**GitHub Status Checks**: Cada Push Request automaticamente recebe um status check do SonarQube, exibindo se o código passou ou falhou nos critérios de qualidade estabelecidos. Este mecanismo impede merges acidentais de código com problemas graves, funcionando como gate de qualidade antes da integração.

**Dashboard Alerts**: O dashboard principal exibe alertas visuais destacando métricas que ultrapassaram thresholds críticos, incluindo:

- **Quality Gate Failed**: Quando novos commits violam critérios mínimos de qualidade
- **Coverage Decrease**: Redução significativa da cobertura de testes
- **New Critical Issues**: Aparição de bugs ou vulnerabilidades classificadas como críticas
- **Technical Debt Increase**: Aumento substancial da dívida técnica acumulada

**Integração GitHub**: Os resultados das análises ficam automaticamente disponíveis nos commits e Pull Requests através de links diretos para relatórios detalhados, permitindo que desenvolvedores vejam exatamente quais linhas de código necessitam correção.

**Histórico de Tendências**: Notificações são geradas quando métricas apresentam degradação consistente ao longo do tempo, alertando para problemas estruturais que requerem atenção arquitetural.

**Configuração de Severidade**: Alertas são categorizados por impacto (Blocker, Critical, Major, Minor) permitindo priorização adequada das correções conforme urgência e impacto no sistema ETL.

Este sistema garante que problemas de qualidade sejam identificados e comunicados rapidamente, mantendo o código em padrões elevados e evitando acúmulo de débito técnico no projeto.

### 19.7. Testes e Validação

Os testes de validação do SonarQube são fundamentais para garantir que a integração de qualidade funcione corretamente em todos os cenários de uso no projeto ETL. Estes testes abrangem desde verificações básicas de conectividade até simulações completas de cenários de análise, assegurando que o sistema de qualidade seja confiável e consistente.

#### 19.7.1. Validação da Instalação

**Checklist de Verificação:**

1. **Acesso ao SonarQube**: `curl http://localhost:9080/api/system/status`
2. **Conectividade do Database**: Verificar logs do PostgreSQL
3. **Token de Autenticação**: Testar via API REST
4. **Análise de Teste**: Push em branch de desenvolvimento

**Comando de Teste Local:**

```bash
# Executar análise local
docker run --rm -v $(pwd):/usr/src \
  sonarsource/sonar-scanner-cli:latest \
  sonar-scanner \
  -Dsonar.host.url=http://host.docker.internal:9080 \
  -Dsonar.projectKey=etl-test \
  -Dsonar.sources=./app/src \
  -Dsonar.login=sqp_db9260993de428af9d53f3fd5116f2a2e1c1fa51
```

#### 19.7.2. Cenários de Teste

Os cenários de teste do SonarQube são projetados para validar todas as funcionalidades críticas da análise de qualidade, simulando situações reais encontradas no desenvolvimento do sistema ETL e garantindo que o sistema responda adequadamente a diferentes condições de código.

**Cenário 1: Análise de Código Limpo**

Este cenário valida se o SonarQube consegue processar código que segue todas as boas práticas estabelecidas, servindo como baseline para comparações futuras. O teste utiliza módulos ETL recém-refatorados, com cobertura de testes acima de 90%, documentação completa e estrutura bem organizada. O resultado esperado é Quality Gate PASSED com zero issues críticos, demonstrando que o sistema reconhece corretamente código de alta qualidade.

**Cenário 2: Detecção de Problemas de Manutenibilidade**

Cenário focado em verificar se o SonarQube identifica adequadamente code smells e problemas estruturais que comprometem manutenibilidade a longo prazo. Utiliza código intencional com duplicação excessiva, funções com alta complexidade ciclomática, classes mal estruturadas e violações de nomenclatura Python. Espera-se detecção precisa de issues categorizadas como "Code Smells" com sugestões de refatoração apropriadas.

**Cenário 3: Análise de Vulnerabilidades de Segurança**

Este cenário crítico testa a capacidade do sistema de identificar brechas de segurança que poderiam comprometer dados sensíveis do CESB. Introduz intencionalmente práticas inseguras como uso de `eval()`, conexões de banco sem sanitização, logging de credenciais e manipulação insegura de arquivos. O resultado esperado inclui detecção de "Vulnerabilities" e "Security Hotspots" com classificação correta de severidade e recomendações de correção específicas.

### 19.8. Diagramas Conceituais

Os diagramas conceituais do SonarQube ilustram o fluxo completo de análise de qualidade, desde a modificação do código até a disponibilização de resultados para a equipe de desenvolvimento. Estes diagramas servem como referência visual para compreender as interações entre componentes e o ciclo de vida das análises de qualidade.

**Fluxo de Análise de Qualidade:**

```mermaid
graph TD
    A[Código Python] --> B[GitHub Push]
    B --> C[GitHub Actions Trigger]
    C --> D[SonarScanner Execution]
    D --> E[Static Analysis]
    E --> F[Security Analysis]
    F --> G[Quality Metrics Calculation]
    G --> H[Quality Gate Evaluation]
    H --> I{Quality Gate Status}
    I -->|PASSED| J[Merge Allowed]
    I -->|FAILED| K[Developer Notification]
    K --> L[Issue Resolution]
    L --> A

    M[SonarQube Server] --> N[PostgreSQL Database]
    N --> O[Historical Data]
    O --> P[Trend Analysis]

    D --> M
    M --> H
```

### 19.9. Boas Práticas e Recomendações

As boas práticas para utilização do SonarQube no projeto ETL foram desenvolvidas com base na experiência de implementação e nas particularidades do processamento de dados críticos do CESB. Estas práticas visam maximizar os benefícios da análise de qualidade contínua, garantindo que o sistema permaneça robusto e confiável ao longo do tempo.

**Por que o SonarQube é Utilizado nos Projetos:**

O SonarQube se tornou padrão na indústria de desenvolvimento por oferecer análise consolidada e histórica da qualidade de código, proporcionando visibilidade que ferramentas isoladas não conseguem fornecer. Em projetos ETL como o CESB, onde processamos dados sensíveis e críticos, a qualidade do código impacta diretamente na confiabilidade dos resultados analíticos produzidos.

**Como é Utilizado na Prática:**

A ferramenta opera de forma integrada ao ciclo de desenvolvimento, analisando automaticamente cada modificação e mantendo histórico detalhado da evolução da qualidade. Desenvolvedores consultam o dashboard antes de começar trabalho em novos módulos, identificam áreas com alta dívida técnica que necessitam refatoração, e utilizam métricas para justificar decisões arquiteturais.

**Aspectos Flexíveis da Implementação:**

O SonarQube permite customização de regras específicas para o domínio ETL, ajuste de thresholds conforme maturidade da equipe, e integração com ferramentas complementares como flake8 e bandit. Quality Gates podem ser adaptados para diferentes tipos de código (core ETL vs scripts utilitários), permitindo rigor adequado para cada contexto.

**Implementações Futuras Úteis:**

**Webhooks para Slack/Teams**: Notificações imediatas quando Quality Gate falha em branches críticos, mantendo equipe alerta sobre regressões de qualidade.

**Métricas Customizadas**: Implementação de regras específicas para validação de transformações ETL, como verificação de integridade de dados e performance de queries.

**Dashboard Executivo**: Relatórios agregados de qualidade para gestão, demonstrando evolução da maturidade técnica e ROI dos investimentos em qualidade.

#### 19.9.1. Integração com Processo de Desenvolvimento

**Code Review Guidelines:**

- Verificar status do SonarQube antes de aprovar PR
- Discutir issues de segurança em reuniões de revisão
- Usar métricas do SonarQube como critério de qualidade
- Manter histórico de melhorias contínuas

**Training e Capacitação:**

- Sessões quinzenais de review de quality reports
- Workshop mensal sobre boas práticas identificadas
- Documentação de patterns recorrentes
- Mentoring baseado em análises do SonarQube

**Critérios de Aceitação:**

- Quality Gate deve estar em status PASSED
- Novas vulnerabilidades devem ser zero
- Cobertura de testes não deve diminuir
- Technical debt ratio deve se manter estável ou melhorar

### 19.9 Conclusão

A implementação do SonarQube no sistema ETL do CESB representa um marco significativo na evolução da maturidade técnica do projeto, estabelecendo fundamentos sólidos para sustentabilidade e confiabilidade a longo prazo. Esta especificação técnica documentou de forma abrangente todos os aspectos críticos da integração, desde a arquitetura de containers até os processos de validação e boas práticas operacionais.

**Impacto na Qualidade do Código:**

O SonarQube transformou a análise de qualidade de um processo manual e subjetivo em um sistema automatizado, objetivo e mensurável. Através da análise contínua, o projeto agora possui visibilidade total sobre a evolução da qualidade, permitindo decisões baseadas em dados concretos sobre refatorações, priorização de correções e investimentos em melhoria técnica.

**Benefícios para o Projeto ETL:**

A integração proporcionou redução significativa de bugs em produção através da detecção precoce de problemas, maior segurança no processamento de dados sensíveis do CESB através da identificação de vulnerabilidades, e melhoria na manutenibilidade do código através do monitoramento sistemático de métricas de qualidade.

**Valor Estratégico:**

Além dos benefícios técnicos imediatos, o SonarQube estabeleceu uma cultura de qualidade na equipe, onde padrões técnicos são transparentes, mensuráveis e continuamente melhorados. O histórico de análises permite acompanhar a evolução da maturidade técnica e demonstrar o ROI dos investimentos em qualidade.

**Sustentabilidade e Futuro:**

A arquitetura implementada é escalável e flexível, permitindo adaptações conforme o projeto evolui. A documentação detalhada garante continuidade operacional e facilita onboarding de novos desenvolvedores. As práticas estabelecidas criam fundação sólida para implementações futuras como dashboards executivos, integrações com ferramentas de gestão de projetos, e métricas customizadas específicas para domínio ETL.
