# Inteli - Instituto de Tecnologia e Liderança

<br>
<p align="center">
<a href= "https://www.inteli.edu.br/"><img src="https://www.inteli.edu.br/wp-content/uploads/2024/05/logo.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
</p>
<br>

# Governança de Dados para a CESB

## 📋 Sumário

- [Integrantes](#integrantes)
- [Professores](#professores)
  - [Orientador(a)](#orientadora)
  - [Instrutores](#instrutores)
- [Visão Geral](#viso-geral)
- [Estrutura de pastas](#estrutura-de-pastas)
- [Como Executar](#como-executar)
- [Objetivo do Projeto](#objetivo-do-projeto)
- [Arquitetura da Solução](#arquitetura-da-soluo)
- [Estrutura das Documentações](#estrutura-das-documentaes)
- [Histórico de lançamentos](#histrico-de-lanamentos)
- [Licença/License](#licenalicense)

## 👨‍🎓 Integrantes:

- <a href="https://www.linkedin.com/in/biancablins/">Bianca Borges</a>
- <a href="https://www.linkedin.com/in/bruna-brasil-alexandre/">Bruna Brasil</a>
- <a href="https://www.linkedin.com/in/joselitojunior/">Joselito Júnior Motta de Carvalho</a>
- <a href="https://www.linkedin.com/in/raphaela-guiland-ferraz/">Raphaela Guiland Ferraz</a>
- <a href="https://www.linkedin.com/in/théo-tosto-7a0a9922b/">Theo Tosto</a>
- <a href="https://www.linkedin.com/in/thomasreitzfeld/">Thomas Reitzfeld</a>

## 👩‍🏫 Professores:

### Orientador(a)

- <a href="https://www.linkedin.com/in/hermano-peixoto-1091796/">Hermano Peixoto</a>

### Instrutores

- <a href="https://www.linkedin.com/in/filipe-gon%C3%A7alves-08a55015b/">Afonso Brandão</a>
- <a href="https://www.linkedin.com/in/filipe-gon%C3%A7alves-08a55015b/">Filipe Gonçalves</a>
- Geraldo Magella
- <a href="https://www.linkedin.com/in/rafael-jacomossi-6135b0a1/">Rafael Jacomossi</a>
- <a href="https://www.linkedin.com/in/francisco-escobar/">Francisco Escobar</a>

## 📜 Visão Geral

&emsp; Este projeto é resultado de uma colaboração entre alunos do Inteli e o Comitê Estratégico Soja Brasil (CESB), com o objetivo de desenvolver uma solução de engenharia de software que otimize a sanitização, a organização e a visualização de dados de manejo de áreas com produção de soja. A proposta é criar uma ferramenta capaz de corrigir dados discrepantes, padronizar informações coletadas ao longo de 16 safras e disponibilizar dashboards interativos para análise e compartilhamento de melhores práticas agronômicas. A iniciativa surge como resposta a desafios recorrentes no CESB, como inconsistências no preenchimento, falta de padronização histórica e dificuldade em extrair insights de forma ágil. Ao focar em qualidade de dados, padronização e visualização estratégica, o projeto contribui diretamente para a geração de conhecimento e o aumento sustentável da produtividade da soja no Brasil.

## 📁 Estrutura de pastas

```
2025-2A-T09-ES11-G05/
├── docs/
│   ├── images/
│   ├── Contextualização-e-Especificação-de-Requisitos-do-Projeto.md
│   ├── Especificação-Técnica-do-Sistema-ETL.md
│   ├── Especificação-dos-Dashboards-em-Power-BI.md
│   ├── Especificação-dos-Dashboards-em-Power-BI-versão2.md
│   ├── Gestão-Evolutiva-do-Projeto-Sprint-*.md
│   ├── Governança-de-Dados-do-Projeto.md
│   └── Modelagem-Dimensional-do-Data-Warehouse.md
│
├── app/
│   ├── src/
│   │   ├── main.py
│   │   ├── pipeline.py
│   │   │
│   │   ├── ingestion/
│   │   │   ├── ingestor.py
│   │   │   ├── listener.py
│   │   │   ├── html/
│   │   │   ├── schema/
│   │   │   └── sql/
│   │   │
│   │   ├── working/
│   │   │   ├── normalize_*.py
│   │   │   └── remove_*.py
│   │   │
│   │   ├── infra/
│   │   │   ├── dl/minio/
│   │   │   ├── dw/clickhouse/
│   │   │   ├── email/sendgrid/
│   │   │   └── queue/rabbitmq/
│   │   │
│   │   └── utils/
│   │       ├── logger/
│   │       ├── files_manager.py
│   │       ├── pipeline_manager.py
│   │       ├── process_manager.py
│   │       ├── thread_manager.py
│   │       ├── sql_utils.py
│   │       └── timer.py
│   │
│   ├── test/
│   │   ├── unit/
│   │   ├── integration/
│   │   └── data/
│   │
│   ├── logs/
│   ├── grafana/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── requirements.txt
│   ├── loki-config.yml
│   ├── promtail-config.yml
│   └── wait-for-all.sh
│
├── dashboards/
│   ├── BI - sprint 2_OG.pbix
│   └── CESB_Dash.pbix
│
│
└── README.md
```

### 📚 **docs/**

Documentação técnica e estratégica completa do projeto, incluindo especificações de requisitos, arquitetura do sistema ETL, modelagem dimensional do data warehouse, governança de dados, gestão evolutiva por sprint e especificações dos dashboards em Power BI. Esta pasta serve como repositório central de conhecimento do projeto.

### 🏗️ **app/**

Aplicação principal do sistema ETL desenvolvida em Python. Contém toda a infraestrutura de código, configurações, testes e monitoramento necessários para o funcionamento do pipeline de dados.

#### **app/src/**

Código fonte da aplicação, organizado em módulos especializados:

- **`main.py`**: Ponto de entrada da aplicação, responsável por inicializar o sistema e coordenar a execução do pipeline ETL.

- **`pipeline.py`**: Orquestrador principal do pipeline ETL, gerencia o fluxo de dados desde a ingestão até a disponibilização no data warehouse.

- **`ingestion/`**: Módulos especializados na ingestão de dados de diferentes fontes:

  - **`ingestor.py`**: Ingestor principal que coordena a coleta de dados
  - **`listener.py`**: Sistema de escuta para filas de mensagens
  - **`html/`**: Processamento de emails HTML para extração de dados
  - **`schema/`**: Geração e validação de schemas de dados
  - **`sql/`**: Operações SQL para manipulação de dados brutos

- **`working/`**: Módulos de transformação e limpeza de dados:

  - **`normalize_*.py`**: Scripts de normalização de dados (datas, geolocalização, chaves)
  - **`remove_*.py`**: Scripts de limpeza e remoção de dados inválidos

- **`infra/`**: Infraestrutura e integrações com sistemas externos:

  - **`dl/minio/`**: Integração com MinIO para armazenamento no Data Lake
  - **`dw/clickhouse/`**: Integração com ClickHouse para o Data Warehouse
  - **`email/sendgrid/`**: Integração com SendGrid para envio de emails
  - **`queue/rabbitmq/`**: Integração com RabbitMQ para filas de mensagens

- **`utils/`**: Utilitários e gerenciadores reutilizáveis:
  - **`logger/`**: Sistema de logging centralizado
  - **`files_manager.py`**: Gerenciamento de arquivos e operações de I/O
  - **`pipeline_manager.py`**: Gerenciamento do ciclo de vida do pipeline
  - **`process_manager.py`**: Gerenciamento de processos e threads
  - **`thread_manager.py`**: Controle de concorrência e paralelização
  - **`sql_utils.py`**: Utilitários para operações SQL
  - **`timer.py`**: Utilitários para medição de tempo e performance

#### **app/test/**

Sistema de testes abrangente:

- **`unit/`**: Testes unitários para validação de componentes individuais
- **`integration/`**: Testes de integração para validação de fluxos completos
- **`data/`**: Testes de qualidade de dados e validação de schemas

#### **Configurações e Infraestrutura**

- **`logs/`**: Armazenamento de logs da aplicação
- **`grafana/`**: Configurações do Grafana para monitoramento e visualização de métricas
- **`Dockerfile`**: Configuração para containerização da aplicação
- **`docker-compose.yml`**: Orquestração de containers e serviços
- **`requirements.txt`**: Dependências Python do projeto
- **`loki-config.yml`**: Configuração do Loki para agregação de logs
- **`promtail-config.yml`**: Configuração do Promtail para coleta de logs
- **`wait-for-all.sh`**: Script de inicialização que aguarda a disponibilidade de todos os serviços

### 📊 **dashboards/**

Dashboards em Power BI para visualização e análise dos dados processados:

- **`BI - sprint 2_OG.pbix`**: Dashboard principal com visões gerais e KPIs
- **`CESB_Dash.pbix`**: Dashboard específico para o CESB com métricas agrícolas

### 📦 **artifacts/**

Artefatos gerados pelo sistema durante o processamento, incluindo relatórios, exports e arquivos temporários.

### 📄 **README.md**

Documentação principal do projeto, contendo visão geral, objetivos, arquitetura, instruções de instalação e histórico de versões.

## 🛠️ Como Executar

### 📋 Pré-requisitos

Antes de executar o projeto, certifique-se de ter instalado:

- **Docker** (versão 20.10 ou superior)
- **Docker Compose** (versão 2.0 ou superior)
- **Git** (para clonar o repositório)
- **Python 3.9+** (para desenvolvimento local)

### 🚀 Execução com Docker (Recomendado)

#### 1. **Clone o repositório**

```bash
git clone https://github.com/Inteli-College/2025-2A-T09-ES11-G05.git
cd 2025-2A-T09-ES11-G05
```

#### 2. **Configure as variáveis de ambiente**

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```env
# Configurações do MinIO (Data Lake)
MINIO_ENDPOINT=localhost:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin

# Configurações do ClickHouse (Data Warehouse)
CLICKHOUSE_HOST=localhost
CLICKHOUSE_PORT=9000
CLICKHOUSE_USER=default
CLICKHOUSE_PASSWORD=

# Configurações do RabbitMQ
RABBITMQ_HOST=localhost
RABBITMQ_PORT=5672
RABBITMQ_USER=guest
RABBITMQ_PASSWORD=guest

# Configurações do SendGrid
SENDGRID_API_KEY=sua_api_key_aqui

# Configurações do Grafana
GRAFANA_ADMIN_PASSWORD=admin123
```

#### 3. **Execute o projeto**

```bash
# Navegue para a pasta da aplicação
cd app

# Execute com Docker Compose
docker-compose up -d

# Para ver os logs em tempo real
docker-compose logs -f
```

#### 4. **Acesse os serviços**

- **Grafana**: http://localhost:3000 (admin/admin123)
- **MinIO Console**: http://localhost:9001 (minioadmin/minioadmin)
- **ClickHouse**: http://localhost:8123

### 🐍 Execução Local (Desenvolvimento)

#### 1. **Instale as dependências**

```bash
cd app
pip install -r requirements.txt
```

#### 2. **Configure os serviços externos**

Certifique-se de que os seguintes serviços estejam rodando:

- **MinIO** (Data Lake)
- **ClickHouse** (Data Warehouse)
- **RabbitMQ** (Message Queue)
- **Grafana** (Monitoramento)

#### 3. **Execute a aplicação**

```bash
# Execute o pipeline ETL
python src/main.py

# Ou execute o pipeline diretamente
python src/pipeline.py
```

### 🧪 Executando Testes

```bash
# Execute todos os testes
pytest

# Execute testes específicos
pytest test/unit/          # Testes unitários
pytest test/integration/   # Testes de integração
pytest test/data/          # Testes de qualidade de dados

# Execute com cobertura
pytest --cov=src --cov-report=html
```

### 📊 Monitoramento

#### **Grafana Dashboards**

1. Acesse http://localhost:3000
2. Login: `admin` / `admin123`
3. Os dashboards estarão disponíveis automaticamente

#### **Logs**

```bash
# Ver logs da aplicação
docker-compose logs -f app

# Ver logs específicos
docker-compose logs -f minio
docker-compose logs -f clickhouse
docker-compose logs -f rabbitmq
```

### 🔧 Comandos Úteis

```bash
# Parar todos os serviços
docker-compose down

# Reconstruir containers
docker-compose up --build

# Limpar volumes (cuidado: remove dados)
docker-compose down -v

# Executar em modo de desenvolvimento
docker-compose -f docker-compose.dev.yml up

# Ver status dos containers
docker-compose ps
```

### 🐛 Solução de Problemas

#### **Problema: Porta já em uso**

```bash
# Verificar processos usando as portas
lsof -i :3000  # Grafana
lsof -i :9000  # MinIO
lsof -i :8123  # ClickHouse
```

#### **Problema: Erro de permissão**

```bash
# Dar permissão ao script
chmod +x wait-for-all.sh
```

#### **Problema: Dependências não encontradas**

```bash
# Reinstalar dependências
pip install -r requirements.txt --force-reinstall
```

### 📝 Notas Importantes

- **Primeira execução**: Pode demorar alguns minutos para baixar as imagens Docker
- **Dados**: Os dados são persistidos em volumes Docker
- **Desenvolvimento**: Use `docker-compose.dev.yml` para desenvolvimento com hot-reload
- **Produção**: Configure adequadamente as variáveis de ambiente para produção

## 📚 Estrutura das Documentações

- [Contextualização e Especificação de Requisitos do Projeto](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md): Documentação que contém toda a contextualização do projeto, os requisitos funcionais e não funcionais, os testes de usabilidade e os critérios de aceitação.
- [Especificação Técnica do Sistema ETL](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Especificação-Técnica-do-Sistema-ETL.md)
- [Especificacao dos Dashboards em Power BI](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Especificação-dos-Dashboards-em-Power%20BI.md): Documentação que contém a especificação dos dashboards em Power BI em sua primeira versão.
- [Especificacao dos Dashboards em Power BI Versão 2](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Especificação-dos-Dashboards-em-Power-BI-versão2.md): Documentação que contém a especificação dos dashboards em Power BI em sua segunda versão.
- [Gestão Evolutiva do Projeto Sprint 1 ](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Gestão-Evolutiva-do-Projeto-Sprint-1.md): Documentação que contém a gestão evolutiva do projeto sprint 1.
- [Gestão Evolutiva do Projeto Sprint 2](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Gestão-Evolutiva-do-Projeto-Sprint-2.md): Documentação que contém a gestão evolutiva do projeto sprint 2.
- [Gestão Evolutiva do Projeto Sprint 3](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Gestão-Evolutiva-do-Projeto-Sprint-3.md): Documentação que contém a gestão evolutiva do projeto sprint 3.
- [Gestão Evolutiva do Projeto Sprint 4](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Gestão-Evolutiva-do-Projeto-Sprint-4.md): Documentação que contém a gestão evolutiva do projeto sprint 4.
- [Gestão Evolutiva do Projeto Sprint 5](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Gestão-Evolutiva-do-Projeto-Sprint-5.md): Documentação que contém a gestão evolutiva do projeto sprint 5.
- [Governança de Dados do Projeto](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Governança-de-Dados-do-Projeto.md): Documentação que contém a proposta de governança de dados do projeto.
- [Modelagem Dimensional do Data Warehouse](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Modelagem-Dimensional-do-Data-Warehouse.md): Documentação que contém a modelagem dimensional do data warehouse.
- [Solução Dashboard](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Solução-Dashboard.md): Documentação que contém a solução final dos dashboards.
- [Manual Implementação Parceiro](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Manual_Implementação_Parceiro.md): Documentação que contém o manual de implementação para o parceiro.
- [Análise Financeira do Projeto](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Análise-Financeira-do-Projeto.md): Documentação que contém a análise financeira do projeto.

## 🎯 Objetivo do Projeto

Desenvolver uma solução para dados de manejo agrícola que:

- Identifique e corrija automaticamente dados discrepantes ou preenchidos de forma incorreta;
- Padronize variáveis coletadas ao longo das 16 safras, mantendo consistência histórica;
- Organize as informações em uma base estruturada, facilitando análises comparativas;
- Disponibilize dashboards interativos para visualização rápida e intuitiva das informações;
- Permita extrair e compartilhar práticas agronômicas eficazes com parceiros e produtores;
- Apoie a tomada de decisão estratégica visando o aumento sustentável da produtividade da soja no Brasil.

## 🏗️ Arquitetura da Solução

O sistema ETL foi desenvolvido seguindo a arquitetura de medallion (Bronze, Silver, Gold) e utiliza as seguintes tecnologias:

### **Componentes Principais**

- **Data Lake (MinIO)**: Armazenamento de dados brutos
- **Data Warehouse (ClickHouse)**: Armazenamento de dados processados
- **Message Queue (RabbitMQ)**: Orquestração de processos
- **Email Service (SendGrid)**: Notificações e alertas
- **Monitoring (Grafana + Loki)**: Monitoramento e observabilidade

### **Pipeline ETL**

1. **Extract**: Coleta de dados de emails HTML
2. **Transform**: Normalização, limpeza e validação
3. **Load**: Carregamento no data warehouse
4. **Visualization**: Dashboards em Power BI

### **Tecnologias Utilizadas**

- **Python 3.9+**: Linguagem principal
- **Docker & Docker Compose**: Containerização
- **MinIO**: Data Lake
- **ClickHouse**: Data Warehouse
- **RabbitMQ**: Message Broker
- **SendGrid**: Email Service
- **Grafana**: Monitoring
- **Power BI**: Visualização

## 🗓️ Histórico de lançamentos

### **v0.1.0** - 15/08/2025

- **[Sprint 1] Contextualização e Especificação de Requisitos do Projeto - versão 1**
- **[Sprint 1] Modelagem Dimensional do Data Warehouse - versão 1**
- **[Sprint 1] Especificação dos Dashboards em Power BI - versão 1**
- **[Sprint 1] Gestão Evolutiva do Projeto - Sprint 1**

### **v0.2.0** - 29/08/2025

- **[Sprint 2] Contextualização e Especificação de Requisitos do Projeto - versão 2**
- **[Sprint 2] Modelagem Dimensional do Data Warehouse - versão 2**
- **[Sprint 2] Especificação dos Dashboards em Power BI - versão 2**
- **[Sprint 2] Governança de Dados do Projeto - versão 1**
- **[Sprint 2] Gestão Evolutiva do Projeto - Sprint 2**

### **v0.3.0** - 12/09/2025

- **[Sprint 3] Pipeline ETL - versão 1**
- **[Sprint 3] Governança de Dados do Projeto - versão 2**
- **[Sprint 3] Gestão Evolutiva do Projeto - Sprint 3**

### **v0.4.0** - 26/09/2025

- **[Sprint 4] Pipeline ETL - versão 2**
- **[Sprint 4] Dashboards - versão 1**
- **[Sprint 4] Gestão Evolutiva do Projeto - Sprint 4**

### **v0.5.0** - 09/10/2025

- **[Sprint 5] Dashboards - versão 2**
- **[Sprint 5] Documentação Técnica de Projeto**
- **[Sprint 5] Análise Financeira do Projeto**
- **[Sprint 5] Gestão Evolutiva do Projeto - Sprint 5**

<br>

## 📋 Licença/License

<p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/">
  <a property="dct:title" rel="cc:attributionURL" href="https://github.com/Inteli-College/2025-1A-T12-ES11-G05">Projeto CESB</a> by 
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.inteli.edu.br/">Inteli,</a> 
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/biancablins/">Bianca Borges</a>, 
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/bruna-brasil-alexandre/">Bruna Brasil</a>, 
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/joselitojunior/">Joselito Júnior Motta de Carvalho</a>, 
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/raphaela-guiland-ferraz/">Raphaela Guiland Ferraz</a>, 
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/théo-tosto-7a0a9922b/">Theo Tosto</a>, 
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.linkedin.com/in/thomasreitzfeld/">Thomas Reitzfeld</a> 
  is licensed under 
  <a href="https://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">
    Creative Commons Attribution 4.0 International
    <img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1" alt="">
    <img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1" alt="">
  </a>
</p>
