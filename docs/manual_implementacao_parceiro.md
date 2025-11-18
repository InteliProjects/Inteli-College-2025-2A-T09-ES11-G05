# Manual de Implementação do Projeto para o Parceiro

Este documento tem como objetivo fornecer um guia detalhado para a implementação prática do projeto desenvolvido pela equipe para o CESB, de modo a facilitar a transição operacional para a equipe de TI do CESB.

## Sumário

- [1. Tecnologias Utilizadas](#1-tecnologias-utilizadas)
- [2. Clonagem do Repositório](#2-clonagem-do-repositório)
- [3. Instalação de Dependências Linguagem ou Framework Utilizado do Processo de ETL](#3-instalação-de-dependências-linguagem-ou-framework-utilizado-do-processo-etl)
- [4. Implantação/Execução do Pipeline ETL](#4-implantação-execução-do-pipeline-etl)
- [5. Como criar agendamentos do ETL](#5-como-criar-agendamentos-do-etl)
- [6. Instalar ambiente e configurar o Data Warehouse](#6-instalar-ambiente-e-configurar-o-data-warehouse)
- [7. Ajuste dos relatórios para apontar para o banco de dados do Data Warehouse](#7-ajuste-dos-relatórios-para-apontar-para-o-banco-de-dados-do-data-warehouse)

## 1. Tecnologias Utilizadas

Este projeto utiliza uma stack tecnológica moderna para o desenvolvimento de um sistema ETL completo. As tecnologias foram selecionadas considerando escalabilidade, performance e facilidade de manutenção.

### 1.1 Linguagem de Programação

- **Python 3.13**: Linguagem principal para desenvolvimento do pipeline ETL
- **Docker**: Containerização da aplicação
- **Docker Compose**: Orquestração de containers

### 1.2 Armazenamento de Dados

- **MinIO (Latest)**: Data Lake para armazenamento de dados brutos (compatível com API S3)
- **ClickHouse (Latest)**: Data Warehouse analítico para dados processados
- **PostgreSQL 13**: Banco de dados para SonarQube

### 1.3 Mensageria e Orquestração

- **RabbitMQ 3-management**: Message broker para comunicação assíncrona
- **Prefect 3-latest**: Orquestração e gerenciamento de workflows ETL

### 1.4 Monitoramento e Observabilidade

- **Grafana (Latest)**: Dashboards e visualização de métricas
- **Loki (Latest)**: Agregação e armazenamento de logs
- **Promtail (Latest)**: Coleta e envio de logs para Loki

### 1.5 Análise de Qualidade

- **SonarQube (Latest)**: Análise de qualidade de código
- **PostgreSQL 13**: Banco de dados do SonarQube

### 1.6 Email e Notificações

- **SendGrid API**: Serviço de envio de emails e notificações de sucesso ou falha na ingestão dos dados anexados.

### 1.7 Visualização de Dados

- **Power BI**: Dashboards e relatórios interativos

### 1.8 Principais Bibliotecas Python

> **Referência**: Todas as dependências e suas versões específicas estão documentadas no arquivo `app/requirements.txt`, o qual pode ser utilizado para instalação de dependências por meio do comando `pip install -r requirements.txt`.

- **FastAPI 0.116.1**: Framework web para APIs
- **Pandas 2.3.2**: Manipulação e análise de dados
- **SQLAlchemy 2.0.43**: ORM para banco de dados
- **ClickHouse-Connect 0.8.18**: Conector para ClickHouse
- **Pika 1.3.2**: Cliente RabbitMQ
- **MinIO 7.2.16**: Cliente para MinIO
- **SendGrid 6.12.4**: Cliente SendGrid
- **Pydantic 2.11.7**: Validação de dados
- **Alembic 1.16.5**: Migrações de banco de dados
- **Uvicorn 0.35.0**: Servidor ASGI
- **Pytest**: Framework de testes
- **Black**: Formatação de código
- **Flake8**: Linting de código
- **Bandit**: Análise de segurança

### 1.9 Ferramentas de Desenvolvimento

- **Git**: Controle de versão do código-fonte
- **GitHub**: Repositório remoto do código-fonte
- **Visual Studio Code**: IDE de desenvolvimento
- **Docker Desktop**: Ambiente de containerização

### 1.10 Arquitetura de Dados

- **Arquitetura Medallion**: Bronze, Silver, Gold layers
- **ETL Pipeline**: Extract, Transform, Load
- **Data Lake**: MinIO para dados brutos
- **Data Warehouse**: ClickHouse para dados processados
- **Message Queue**: RabbitMQ para orquestração

## 2. Clonagem do Repositório

Para obter o código-fonte do projeto, é necessário clonar o repositório oficial hospedado no GitHub. Este passo fará o download de todos os arquivos necessários para o seu ambiente local.

### 2.1 Pré-requisitos

Antes de prosseguir, certifique-se de que você possui o `Git` instalado em sua máquina. Para verificar, execute o comando abaixo no seu terminal:

```bash
git --version
```

Caso não o tenha instalado, você pode baixá-lo em [git-scm.com](https://git-scm.com/).

### 2.2 Acesso ao Repositório

O acesso ao repositório atual do projeto é restrito e requer permissões prévias. Certifique-se de que seu usuário do GitHub foi adicionado como colaborador ao projeto do Inteli. Para uma melhor experiência de desenvolvimento e segurança, recomendamos a configuração de uma chave SSH na sua conta do GitHub.

### 2.3 Instruções para Clonagem

Você pode clonar o repositório utilizando o método HTTPS ou SSH:

**Acesso via HTTPS:**
Este método solicita seu usuário e senha (ou um Personal Access Token) do GitHub.

```bash
git clone https://github.com/Inteli-College/2025-2A-T09-ES11-G05.git
```

**Acesso via SSH (Recomendado):**
Este método utiliza a sua chave SSH configurada e não exige a digitação de credenciais a cada interação com o repositório.

```bash
git clone git@github.com:Inteli-College/2025-2A-T09-ES11-G05.git
```

### 2.4 Navegando para o Projeto

Após a clonagem, uma pasta chamada `2025-2A-T09-ES11-G05` será criada. Entre no diretório do projeto com o comando:

```bash
cd 2025-2A-T09-ES11-G05
```

> **Importante**: A branch principal e estável do projeto é a `main`. Todos os comandos e configurações descritos neste manual partem do pressuposto que você está trabalhando a partir desta branch.

Com o repositório clonado localmente, o próximo passo é a instalação das dependências necessárias para a execução do pipeline de ETL.

## 3. Instalação de Dependências Linguagem ou Framework Utilizado do Processo de ETL

Nesta etapa será apresentado um guia completo para instalação de todas as dependências necessárias para executar o pipeline ETL do projeto. O processo está dividido em etapas que garantem a configuração adequada do ambiente de desenvolvimento e produção.

### 3.1 Pré-requisitos do Sistema

Antes de iniciar a instalação das dependências, certifique-se de que seu sistema atende aos seguintes requisitos:

#### 3.1.1 Sistema Operacional

- **Windows**: Windows 10/11 (64-bit) ou Windows Server 2019/2022
- **macOS**: macOS 10.15 (Catalina) ou superior
- **Linux**: Ubuntu 20.04 LTS ou superior, CentOS 8+, ou distribuições equivalentes

#### 3.1.2 Recursos Mínimos

- **RAM**: 8 GB (recomendado 16 GB)
- **Armazenamento**: 20 GB de espaço livre
- **CPU**: 4 cores (recomendado 8 cores)
- **Rede**: Conexão estável com a internet

### 3.2 Instalação do Python

O projeto utiliza Python 3.13 como linguagem principal. Siga os passos abaixo para instalação:

#### 3.2.1 Windows

1. **Download do Python**:

   - Acesse [python.org/downloads](https://www.python.org/downloads/)
   - Baixe a versão Python 3.13.x para Windows
   - Execute o instalador como administrador

2. **Configuração da Instalação**:

   - Marque "Add Python to PATH"
   - Marque "Install for all users"
   - Clique em "Install Now"

3. **Verificação da Instalação**:
   ```cmd
   python --version
   pip --version
   ```

#### 3.2.2 macOS

1. **Usando Homebrew (Recomendado)**:

   ```bash
   # Instalar Homebrew (se não tiver)
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

   # Instalar Python
   brew install python@3.13
   ```

2. **Usando pyenv (Alternativa)**:

   ```bash
   # Instalar pyenv
   brew install pyenv

   # Instalar Python 3.13
   pyenv install 3.13.0
   pyenv global 3.13.0
   ```

3. **Verificação da Instalação**:
   ```bash
   python3 --version
   pip3 --version
   ```

#### 3.2.3 Linux (Ubuntu/Debian)

1. **Atualizar repositórios**:

   ```bash
   sudo apt update
   sudo apt upgrade -y
   ```

2. **Instalar Python 3.13**:

   ```bash
   # Adicionar repositório deadsnakes
   sudo apt install software-properties-common
   sudo add-apt-repository ppa:deadsnakes/ppa
   sudo apt update

   # Instalar Python 3.13
   sudo apt install python3.13 python3.13-venv python3.13-pip
   ```

3. **Configurar aliases**:

   ```bash
   echo 'alias python=python3.13' >> ~/.bashrc
   echo 'alias pip=pip3.13' >> ~/.bashrc
   source ~/.bashrc
   ```

4. **Verificação da Instalação**:
   ```bash
   python --version
   pip --version
   ```

### 3.3 Instalação do Docker e Docker Compose

O projeto utiliza Docker para containerização. Siga os passos abaixo:

#### 3.3.1 Windows

1. **Download do Docker Desktop**:

   - Acesse [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/)
   - Baixe Docker Desktop para Windows
   - Execute o instalador como administrador

2. **Configuração**:

   - Marque "Use WSL 2 instead of Hyper-V"
   - Reinicie o computador após a instalação

3. **Verificação**:
   ```cmd
   docker --version
   docker-compose --version
   ```

#### 3.3.2 macOS

1. **Usando Homebrew**:

   ```bash
   brew install --cask docker
   ```

2. **Ou download direto**:

   - Acesse [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/)
   - Baixe Docker Desktop para Mac
   - Instale o arquivo .dmg

3. **Verificação**:
   ```bash
   docker --version
   docker-compose --version
   ```

#### 3.3.3 Linux (Ubuntu/Debian)

1. **Instalar Docker**:

   ```bash
   # Remover versões antigas
   sudo apt remove docker docker-engine docker.io containerd runc

   # Instalar dependências
   sudo apt update
   sudo apt install apt-transport-https ca-certificates curl gnupg lsb-release

   # Adicionar chave GPG oficial
   curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

   # Adicionar repositório
   echo "deb [arch=amd64 signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

   # Instalar Docker
   sudo apt update
   sudo apt install docker-ce docker-ce-cli containerd.io docker-compose-plugin
   ```

2. **Configurar usuário**:

   ```bash
   sudo usermod -aG docker $USER
   newgrp docker
   ```

3. **Verificação**:
   ```bash
   docker --version
   docker compose version
   ```

### 3.4 Criação do Ambiente Virtual Python

É recomendado utilizar um ambiente virtual para isolar as dependências do projeto:

#### 3.4.1 Criar Ambiente Virtual

```bash
# Navegar para o diretório do projeto
cd 2025-2A-T09-ES11-G05

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate
```

#### 3.4.2 Verificar Ativação do Ambiente

Após ativar o ambiente virtual, você deve ver `(venv)` no início do prompt do terminal:

```bash
# Deve aparecer algo como:
(venv) user@computer:~/2025-2A-T09-ES11-G05$
```

### 3.5 Instalação das Dependências Python

Com o ambiente virtual ativado, instale todas as dependências do projeto:

#### 3.5.1 Atualizar pip

```bash
# Atualizar pip para a versão mais recente
python -m pip install --upgrade pip
```

#### 3.5.2 Instalar Dependências do Projeto

```bash
# Navegar para o diretório app
cd app

# Instalar todas as dependências do requirements.txt
pip install -r requirements.txt
```

#### 3.5.3 Verificar Instalação das Principais Bibliotecas

```bash
# Verificar instalação das bibliotecas principais
python -c "import fastapi; print('FastAPI:', fastapi.__version__)"
python -c "import pandas; print('Pandas:', pandas.__version__)"
python -c "import sqlalchemy; print('SQLAlchemy:', sqlalchemy.__version__)"
python -c "import clickhouse_connect; print('ClickHouse Connect:', clickhouse_connect.__version__)"
python -c "import pika; print('Pika:', pika.__version__)"
python -c "import minio; print('MinIO:', minio.__version__)"
python -c "import sendgrid; print('SendGrid:', sendgrid.__version__)"
```

### 3.6 Instalação de Ferramentas de Desenvolvimento

Para desenvolvimento e manutenção do código, instale as ferramentas de qualidade:

#### 3.6.1 Ferramentas de Linting e Formatação

```bash
# Verificar se as ferramentas foram instaladas
black --version
flake8 --version
bandit --version
```

#### 3.6.2 Ferramentas de Teste

```bash
# Verificar instalação do pytest
pytest --version
```

### 3.7 Configuração de Variáveis de Ambiente

Crie um arquivo `.env` na pasta `app` com as configurações necessárias:

```bash
# Navegar para o diretório app
cd app

# Criar arquivo .env
touch .env
```

#### 3.7.1 Exemplo de Arquivo .env

```env
# Configurações do ClickHouse
CLICKHOUSE_HOST=localhost
CLICKHOUSE_PORT=8123
CLICKHOUSE_USER=default
CLICKHOUSE_PASSWORD=
CLICKHOUSE_DATABASE=cesb_dw

# Configurações do MinIO
MINIO_ENDPOINT=localhost:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin
MINIO_SECURE=False

# Configurações do RabbitMQ
RABBITMQ_HOST=localhost
RABBITMQ_PORT=5672
RABBITMQ_USER=guest
RABBITMQ_PASSWORD=guest

# Configurações do SendGrid
SENDGRID_API_KEY=your_sendgrid_api_key_here
SENDGRID_FROM_EMAIL=noreply@cesb.com.br

# Configurações do Prefect
PREFECT_API_URL=http://localhost:4200/api
```

### 3.8 Verificação Completa da Instalação

Execute os seguintes comandos para verificar se tudo foi instalado corretamente:

#### 3.8.1 Verificar Python e Dependências

```bash
# Verificar versão do Python
python --version

# Verificar pip
pip --version

# Listar pacotes instalados
pip list
```

#### 3.8.2 Verificar Docker

```bash
# Verificar Docker
docker --version

# Verificar Docker Compose
docker compose version

# Testar Docker (opcional)
docker run hello-world
```

#### 3.8.3 Testar Importação das Bibliotecas

```bash
# Criar script de teste
cat > test_imports.py << EOF
try:
    import fastapi
    import pandas
    import sqlalchemy
    import clickhouse_connect
    import pika
    import minio
    import sendgrid
    import pydantic
    import uvicorn
    print("✅ Todas as bibliotecas principais foram importadas com sucesso!")
except ImportError as e:
    print(f"❌ Erro ao importar biblioteca: {e}")
EOF

# Executar teste
python test_imports.py

# Remover arquivo de teste
rm test_imports.py
```

### 3.9 Solução de Problemas Comuns

#### 3.9.1 Problemas com pip

```bash
# Se houver problemas com pip, reinstalar
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

#### 3.9.2 Problemas com Dependências

```bash
# Limpar cache do pip
pip cache purge

# Reinstalar dependências
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

#### 3.9.3 Problemas com Docker

```bash
# Reiniciar serviço Docker
# Windows/macOS: Reiniciar Docker Desktop
# Linux:
sudo systemctl restart docker
```

### 3.10 Próximos Passos

Após a instalação bem-sucedida de todas as dependências, você estará pronto para:

1. **Configurar o ambiente de containers** (tópico 4)
2. **Executar o pipeline ETL** (tópico 4)
3. **Configurar o Data Warehouse** (tópico 6)

> **Importante**: Mantenha sempre o ambiente virtual ativado durante o desenvolvimento e execução do projeto. Para desativar o ambiente virtual, execute o comando `deactivate`.

## 4. Implantação/Execução do Pipeline ETL

Este tópico apresenta o processo de implantação e execução do pipeline ETL, focando na operação prática do sistema após a instalação das dependências.

### 4.1 Inicialização do Sistema

Com todas as dependências instaladas e configuradas, é possível inicializar o sistema ETL desenvolvido, seguindo os passos que serão descritos de forma extensiva logo abaixo.

#### 4.1.1 Executar o Pipeline ETL

Para iniciar o pipeline ETL completo, é necessário utilizar o Docker, uma vez que prezamos pela portabilidade do sistema e facilidade de execução. Dessa forma, execute os seguintes comandos:

```bash
# Navegar para o diretório do projeto
cd 2025-2A-T09-ES11-G05/app

# Executar todos os serviços do pipeline
docker compose up -d
```

#### 4.1.2 Verificar Status dos Serviços

Após a inicialização, verifique se todos os serviços dentro dos containers do Dockerestão funcionando:

```bash
# Verificar status dos containers
docker compose ps

# Verificar logs da aplicação principal
docker compose logs app

# Verificar se todos os serviços estão prontos
docker compose logs | grep "ready"
```

### 4.2 Operação do Pipeline ETL

Com toda a infraestrutura inicializada, é possível realizar o upload de dados para o MinIO, que serão processados automaticamente pelo pipeline ETL.

#### 4.2.1 Upload de Dados

O pipeline ETL processa automaticamente arquivos Excel (formatos `.xlsx` ou `.xls`) enviados para o MinIO. Para acessá-lo, siga os passos abaixo:

1. **Acesse o MinIO Console**: [http://localhost:9090](http://localhost:9090)
2. **Login**: Use as credenciais configuradas no arquivo `.env`
3. **Navegue para o bucket `sources`**: [http://localhost:9090/sources](http://localhost:9090/sources)
4. **Faça upload de arquivos Excel** (nos formatos `.xlsx` ou `.xls`) dentro do [MinIO](http://localhost:9090/sources)
5. **Aguarde o processamento automático**

#### 4.2.2 Monitoramento do Processamento

Agora, com todos os componentes do sistema inicializados, é possível monitorar o processamento dos dados. Para isso, execute os seguintes comandos:

```bash
# Acompanhar logs em tempo real
docker compose logs -f app

# Verificar processamento no ClickHouse
docker exec -it clickhouse clickhouse-client --query "SELECT COUNT(*) FROM raw_data"

# Verificar tabelas de transformação
docker exec -it clickhouse clickhouse-client --query "SHOW TABLES"
```

### 4.3 Execução Manual do Pipeline

Caso necessário, é possível executar o pipeline de transformação de ETL manualmente, isto é, sem dependência do Docker. Para isso, siga os passos abaixo:

#### 4.3.1 Executar Transformações Manualmente

Para executar o pipeline de transformação de dados manualmente, utilize o comando abaixo:

```bash
# Ativar ambiente virtual
source venv/bin/activate  # macOS/Linux
# ou
venv\Scripts\activate     # Windows

# Navegar para o diretório src
cd app/src

# Executar pipeline de transformação
python pipeline.py
```

#### 4.3.2 Executar Aplicação Listener

Para executar apenas o listener que processa novos arquivos, utilize o comando abaixo:

```bash
# Executar aplicação principal (listener)
python main.py
```

### 4.4 Verificação dos Dados Processados

Com o pipeline de transformação de dados executado, é possível verificar se os dados foram processados corretamente. Para isso, siga os passos abaixo:

#### 4.4.1 Verificar Dados Brutos

```bash
# Conectar ao ClickHouse
docker exec -it clickhouse clickhouse-client

# Verificar dados brutos
SELECT COUNT(*) FROM raw_data;
SELECT * FROM raw_data LIMIT 5;
```

#### 4.4.2 Verificar Dados Transformados

```bash
# Verificar tabelas intermediárias
SELECT COUNT(*) FROM raw_data_normalize_keys;
SELECT COUNT(*) FROM raw_data_remove_columns;
SELECT COUNT(*) FROM raw_data_null_data_transformation;

# Verificar views dimensionais
SELECT COUNT(*) FROM view_propriedades;
SELECT COUNT(*) FROM view_custos;
SELECT COUNT(*) FROM view_tecnologia;
```

### 4.5 Controle de Execução

Caso necessário, é possível parar o pipeline de transformação de dados. Para isso, siga os passos abaixo:

#### 4.5.1 Parar o Pipeline

```bash
# Parar todos os serviços
docker compose down

# Parar apenas a aplicação
docker compose stop app
```

#### 4.5.2 Reiniciar o Pipeline

```bash
# Reiniciar todos os serviços
docker compose restart

# Reiniciar apenas a aplicação
docker compose restart app
```

### 4.6 Monitoramento de Logs

Caso necessário, é possível monitorar os logs dos serviços do sistema. Para isso, siga os passos abaixo:

#### 4.6.1 Logs da Aplicação

```bash
# Logs em tempo real
docker compose logs -f app

# Logs com timestamp
docker compose logs -f --timestamps app

# Logs de erro específicos
docker compose logs app | grep ERROR
```

#### 4.6.2 Logs dos Serviços

```bash
# Logs do ClickHouse
docker compose logs -f clickhouse

# Logs do MinIO
docker compose logs -f minio

# Logs do RabbitMQ
docker compose logs -f rabbitmq
```

### 4.7 Teste de Funcionamento

Os pipeline ETL foi desenvolvido para garantir a consistência dos dados processados e, para isso, realizamos alguns testes para validar se o funcionamento do pipeline de transformação de dados está ocorrendo de forma correta. Para isso, caso seja necessário rodar os testes de forma manual, siga os passos abaixo:

#### 4.7.1 Teste Completo do Pipeline

1. **Faça upload de um arquivo Excel** no MinIO (bucket `sources`)
2. **Aguarde o processamento automático** (verificar logs)
3. **Verifique os dados no ClickHouse**:

```bash
# Verificar se os dados foram inseridos
docker exec -it clickhouse clickhouse-client --query "SELECT COUNT(*) FROM raw_data"

# Verificar se as transformações foram executadas
docker exec -it clickhouse clickhouse-client --query "SELECT COUNT(*) FROM raw_data_normalize_keys"
```

#### 4.7.2 Verificar Notificações por Email

Se configurado o SendGrid, verifique se os emails de notificação foram enviados após o processamento.

### 4.8 Solução de Problemas

Caso necessário, é possível solucionar problemas que possam ocorrer no funcionamento do pipeline ETL. Para isso, siga os passos abaixo:

#### 4.8.1 Pipeline Não Processa Arquivos

```bash
# Verificar se o listener está rodando
docker compose logs app | grep "listening"

# Verificar conexão com RabbitMQ
docker compose logs app | grep "rabbitmq"

# Reiniciar a aplicação
docker compose restart app
```

#### 4.8.2 Dados Não Aparecem no ClickHouse

```bash
# Verificar conexão com ClickHouse
docker compose logs app | grep "clickhouse"

# Verificar se a tabela existe
docker exec -it clickhouse clickhouse-client --query "SHOW TABLES"

# Verificar logs de erro
docker compose logs app | grep "ERROR"
```

### 4.9 Manutenção do Sistema

Em casos especiais, é possível realizar a manutenção do sistema, visando um melhor desempenho e funcionamento de forma geral. Para isso, siga os passos abaixo:

#### 4.9.1 Limpeza de Dados Temporários

```bash
# Limpar arquivos temporários
docker exec -it app rm -rf /app/ingestion/tmp/*

# Limpar logs antigos
docker compose logs --tail=1000 > logs_backup.txt
docker compose logs --since=1h > logs_recent.txt
```

#### 4.9.2 Backup dos Dados

```bash
# Backup do ClickHouse
docker exec clickhouse clickhouse-backup create backup_$(date +%Y%m%d_%H%M%S)

# Backup dos volumes
docker run --rm -v clickhouse_data:/data -v $(pwd):/backup alpine tar czf /backup/clickhouse_backup.tar.gz -C /data .
```

### 4.10 Próximos Passos

Após toda a execução bem-sucedida do pipeline ETL, você estará pronto para:

1. **Configurar agendamentos automáticos** (tópico 5)
2. **Configurar o Data Warehouse** (tópico 6)
3. **Ajustar relatórios** (tópico 7)

> **Importante**: O pipeline ETL funciona de forma contínua, processando automaticamente novos arquivos enviados ao MinIO. Para parar o processamento, execute `docker compose down`.

## 5. Como criar agendamentos do ETL

Atualmente, o projeto não possui um sistema de agendamento implementado. O pipeline ETL funciona de forma contínua, processando automaticamente arquivos enviados ao MinIO. Este tópico apresenta diferentes abordagens para implementar agendamentos automáticos do pipeline ETL, permitindo execuções programadas e controle mais granular do processamento.

### 5.1 Visão Geral do Agendamento

O agendamento do pipeline ETL permite:

- **Execução programada**: Executar o pipeline em horários específicos
- **Processamento em lotes**: Processar dados em intervalos regulares
- **Controle de recursos**: Evitar sobrecarga do sistema
- **Manutenção programada**: Executar limpezas e otimizações
- **Monitoramento**: Acompanhar execuções agendadas

### 5.2 Opções de Implementação

Existem várias abordagens para implementar agendamentos no projeto. Cada uma possui suas vantagens e desvantagens:

#### 5.2.1 Cron Jobs (Linux/macOS)

**Vantagens:**

- Simples de implementar
- Nativo do sistema operacional
- Baixo overhead
- Configuração via arquivos de texto

**Desvantagens:**

- Limitado a sistemas Unix-like
- Sem interface visual
- Dificuldade de monitoramento

#### 5.2.2 Task Scheduler (Windows)

**Vantagens:**

- Nativo do Windows
- Interface gráfica
- Configuração visual
- Integração com sistema

**Desvantagens:**

- Limitado ao Windows
- Menos flexível que cron
- Dependência do sistema operacional

#### 5.2.3 Prefect (Recomendado)

**Vantagens:**

- Já está no stack tecnológico
- Interface web para monitoramento
- Retry automático em falhas
- Logs detalhados
- Escalabilidade

**Desvantagens:**

- Curva de aprendizado
- Dependência de infraestrutura adicional

#### 5.2.4 Apache Airflow

**Vantagens:**

- Ferramenta especializada em orquestração
- Interface web rica
- DAGs (Directed Acyclic Graphs)
- Monitoramento avançado

**Desvantagens:**

- Mais complexo de configurar
- Overhead maior
- Curva de aprendizado significativa

### 5.3 Implementação com Cron Jobs

Esta é a abordagem mais simples e direta para implementar agendamentos.

#### 5.3.1 Configuração Básica

```bash
# Editar crontab
crontab -e

# Adicionar agendamentos
# Executar pipeline diariamente às 02:00
0 2 * * * cd /path/to/project/app && docker compose exec app python src/pipeline.py

# Executar limpeza semanal aos domingos às 03:00
0 3 * * 0 cd /path/to/project/app && docker compose exec app python src/cleanup.py

# Executar backup mensal no dia 1 às 01:00
0 1 1 * * cd /path/to/project/app && docker compose exec app python src/backup.py
```

#### 5.3.2 Script de Agendamento

Crie um script para facilitar o gerenciamento:

```bash
# Criar script de agendamento
cat > schedule_etl.sh << 'EOF'
#!/bin/bash

# Configurações
PROJECT_DIR="/path/to/2025-2A-T09-ES11-G05/app"
LOG_DIR="/var/log/etl"
DATE=$(date +%Y%m%d_%H%M%S)

# Criar diretório de logs se não existir
mkdir -p $LOG_DIR

# Função para executar pipeline
run_pipeline() {
    echo "[$DATE] Iniciando pipeline ETL..." >> $LOG_DIR/etl.log
    cd $PROJECT_DIR

    # Executar pipeline
    docker compose exec -T app python src/pipeline.py >> $LOG_DIR/etl_$DATE.log 2>&1

    if [ $? -eq 0 ]; then
        echo "[$DATE] Pipeline executado com sucesso" >> $LOG_DIR/etl.log
    else
        echo "[$DATE] Erro na execução do pipeline" >> $LOG_DIR/etl.log
    fi
}

# Função para limpeza
run_cleanup() {
    echo "[$DATE] Iniciando limpeza..." >> $LOG_DIR/etl.log
    cd $PROJECT_DIR

    # Limpar arquivos temporários
    docker compose exec -T app find /app/ingestion/tmp -type f -mtime +7 -delete

    echo "[$DATE] Limpeza concluída" >> $LOG_DIR/etl.log
}

# Função para backup
run_backup() {
    echo "[$DATE] Iniciando backup..." >> $LOG_DIR/etl.log
    cd $PROJECT_DIR

    # Backup do ClickHouse
    docker compose exec -T clickhouse clickhouse-backup create backup_$DATE

    echo "[$DATE] Backup concluído" >> $LOG_DIR/etl.log
}

# Executar função baseada no parâmetro
case $1 in
    "pipeline")
        run_pipeline
        ;;
    "cleanup")
        run_cleanup
        ;;
    "backup")
        run_backup
        ;;
    *)
        echo "Uso: $0 {pipeline|cleanup|backup}"
        exit 1
        ;;
esac
EOF

# Tornar executável
chmod +x schedule_etl.sh
```

#### 5.3.3 Configuração do Crontab

```bash
# Configurar crontab
crontab -e

# Adicionar as seguintes linhas:
# Pipeline diário às 02:00
0 2 * * * /path/to/schedule_etl.sh pipeline

# Limpeza semanal aos domingos às 03:00
0 3 * * 0 /path/to/schedule_etl.sh cleanup

# Backup mensal no dia 1 às 01:00
0 1 1 * * /path/to/schedule_etl.sh backup

# Verificar crontab configurado
crontab -l
```

### 5.4 Implementação com Prefect

Esta é a abordagem recomendada, aproveitando o Prefect que já está no stack tecnológico.

#### 5.4.1 Configuração do Prefect

```bash
# Navegar para o diretório do projeto
cd 2025-2A-T09-ES11-G05/app

# Ativar ambiente virtual
source venv/bin/activate  # macOS/Linux
# ou
venv\Scripts\activate     # Windows

# Instalar dependências do Prefect (se não estiver no requirements.txt)
pip install prefect[server]
```

#### 5.4.2 Criar Flow de Agendamento

```python
# Criar arquivo: app/src/scheduled_flows.py
from prefect import flow, task
from datetime import datetime, timedelta
import subprocess
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@task
def run_etl_pipeline():
    """Executa o pipeline ETL completo"""
    try:
        logger.info("Iniciando execução do pipeline ETL")

        # Executar pipeline via Docker
        result = subprocess.run([
            "docker", "compose", "exec", "-T", "app",
            "python", "src/pipeline.py"
        ], capture_output=True, text=True, cwd="/path/to/project/app")

        if result.returncode == 0:
            logger.info("Pipeline ETL executado com sucesso")
            return True
        else:
            logger.error(f"Erro na execução do pipeline: {result.stderr}")
            return False

    except Exception as e:
        logger.error(f"Erro inesperado: {e}")
        return False

@task
def cleanup_temp_files():
    """Limpa arquivos temporários antigos"""
    try:
        logger.info("Iniciando limpeza de arquivos temporários")

        # Limpar arquivos temporários
        result = subprocess.run([
            "docker", "compose", "exec", "-T", "app",
            "find", "/app/ingestion/tmp", "-type", "f", "-mtime", "+7", "-delete"
        ], capture_output=True, text=True)

        logger.info("Limpeza concluída")
        return True

    except Exception as e:
        logger.error(f"Erro na limpeza: {e}")
        return False

@task
def backup_data():
    """Executa backup dos dados"""
    try:
        logger.info("Iniciando backup dos dados")

        # Backup do ClickHouse
        result = subprocess.run([
            "docker", "compose", "exec", "-T", "clickhouse",
            "clickhouse-backup", "create", f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        ], capture_output=True, text=True)

        logger.info("Backup concluído")
        return True

    except Exception as e:
        logger.error(f"Erro no backup: {e}")
        return False

@flow(name="ETL Pipeline Diário")
def daily_etl_flow():
    """Flow para execução diária do pipeline ETL"""
    logger.info("Iniciando flow diário do ETL")

    # Executar pipeline
    pipeline_success = run_etl_pipeline()

    if pipeline_success:
        logger.info("Flow diário concluído com sucesso")
    else:
        logger.error("Flow diário falhou")

    return pipeline_success

@flow(name="Limpeza Semanal")
def weekly_cleanup_flow():
    """Flow para limpeza semanal"""
    logger.info("Iniciando limpeza semanal")

    cleanup_success = cleanup_temp_files()

    if cleanup_success:
        logger.info("Limpeza semanal concluída")
    else:
        logger.error("Limpeza semanal falhou")

    return cleanup_success

@flow(name="Backup Mensal")
def monthly_backup_flow():
    """Flow para backup mensal"""
    logger.info("Iniciando backup mensal")

    backup_success = backup_data()

    if backup_success:
        logger.info("Backup mensal concluído")
    else:
        logger.error("Backup mensal falhou")

    return backup_success

if __name__ == "__main__":
    # Executar flows manualmente para teste
    daily_etl_flow()
```

#### 5.4.3 Configurar Deployments

```python
# Criar arquivo: app/src/deploy_schedules.py
from prefect import serve
from prefect.client.schemas.schedules import CronSchedule
from scheduled_flows import daily_etl_flow, weekly_cleanup_flow, monthly_backup_flow

# Configurar deployments com agendamentos
if __name__ == "__main__":
    # Deploy do pipeline diário (02:00 todos os dias)
    daily_etl_flow.serve(
        name="etl-daily",
        cron="0 2 * * *",
        tags=["etl", "daily"]
    )

    # Deploy da limpeza semanal (03:00 aos domingos)
    weekly_cleanup_flow.serve(
        name="cleanup-weekly",
        cron="0 3 * * 0",
        tags=["cleanup", "weekly"]
    )

    # Deploy do backup mensal (01:00 no dia 1)
    monthly_backup_flow.serve(
        name="backup-monthly",
        cron="0 1 1 * *",
        tags=["backup", "monthly"]
    )
```

#### 5.4.4 Executar Prefect Server

```bash
# Iniciar servidor Prefect
prefect server start

# Em outro terminal, executar deployments
cd 2025-2A-T09-ES11-G05/app
python src/deploy_schedules.py
```

### 5.5 Implementação com Docker Compose

Para uma solução mais integrada, é possível usar Docker Compose com agendamentos.

#### 5.5.1 Criar Serviço de Agendamento

```yaml
# Adicionar ao docker-compose.yml
version: '3.8'

services:
  # ... outros serviços existentes ...

  scheduler:
    build: .
    command: python src/scheduler.py
    volumes:
      - ./src:/app/src
      - ./logs:/app/logs
    environment:
      - PREFECT_API_URL=http://prefect:4200/api
    depends_on:
      - app
      - clickhouse
      - minio
    restart: unless-stopped
```

#### 5.5.2 Script de Agendamento

```python
# Criar arquivo: app/src/scheduler.py
import schedule
import time
import subprocess
import logging
from datetime import datetime

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/app/logs/scheduler.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def run_pipeline():
    """Executa o pipeline ETL"""
    try:
        logger.info("Executando pipeline ETL agendado")

        # Executar pipeline
        result = subprocess.run([
            "python", "src/pipeline.py"
        ], capture_output=True, text=True)

        if result.returncode == 0:
            logger.info("Pipeline executado com sucesso")
        else:
            logger.error(f"Erro no pipeline: {result.stderr}")

    except Exception as e:
        logger.error(f"Erro inesperado: {e}")

def cleanup_system():
    """Limpa arquivos temporários"""
    try:
        logger.info("Executando limpeza do sistema")

        # Limpar arquivos temporários
        subprocess.run([
            "find", "/app/ingestion/tmp", "-type", "f", "-mtime", "+7", "-delete"
        ])

        logger.info("Limpeza concluída")

    except Exception as e:
        logger.error(f"Erro na limpeza: {e}")

# Configurar agendamentos
schedule.every().day.at("02:00").do(run_pipeline)
schedule.every().sunday.at("03:00").do(cleanup_system)

if __name__ == "__main__":
    logger.info("Iniciando scheduler do ETL")

    while True:
        schedule.run_pending()
        time.sleep(60)  # Verificar a cada minuto
```

### 5.6 Monitoramento de Agendamentos

Independente da abordagem escolhida, é importante implementar monitoramento.

#### 5.6.1 Logs de Agendamento

```bash
# Criar diretório de logs
mkdir -p logs/scheduler

# Configurar rotação de logs
cat > /etc/logrotate.d/etl-scheduler << EOF
/var/log/etl/*.log {
    daily
    missingok
    rotate 30
    compress
    delaycompress
    notifempty
    create 644 root root
}
EOF
```

#### 5.6.2 Notificações por Email

```python
# Adicionar ao script de agendamento
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_notification(subject, body, success=True):
    """Envia notificação por email"""
    try:
        # Configurações do email (usar SendGrid ou SMTP)
        msg = MIMEMultipart()
        msg['From'] = "noreply@cesb.com.br"
        msg['To'] = "admin@cesb.com.br"
        msg['Subject'] = subject

        msg.attach(MIMEText(body, 'plain'))

        # Enviar email (implementar com SendGrid)
        logger.info(f"Notificação enviada: {subject}")

    except Exception as e:
        logger.error(f"Erro ao enviar notificação: {e}")
```

### 5.7 Configuração de Produção

Para ambiente de produção, considere as seguintes práticas:

#### 5.7.1 Configuração de Recursos

```bash
# Limitar recursos do container de agendamento
docker run -d \
  --name etl-scheduler \
  --memory="1g" \
  --cpus="0.5" \
  --restart=unless-stopped \
  your-image:latest
```

#### 5.7.2 Backup de Configurações

```bash
# Backup das configurações de agendamento
tar -czf scheduler_config_$(date +%Y%m%d).tar.gz \
  /etc/crontab \
  /var/spool/cron \
  /path/to/schedule_etl.sh
```

### 5.8 Teste e Validação

#### 5.8.1 Teste Manual

```bash
# Testar execução manual
./schedule_etl.sh pipeline

# Verificar logs
tail -f /var/log/etl/etl.log

# Verificar status dos containers
docker compose ps
```

#### 5.8.2 Validação de Agendamentos

```bash
# Verificar crontab
crontab -l

# Verificar logs do sistema
grep CRON /var/log/syslog

# Testar execução em horário específico
date
# Aguardar horário agendado e verificar logs
```

### 5.9 Solução de Problemas

#### 5.9.1 Agendamentos Não Executam

```bash
# Verificar se o cron está rodando
sudo systemctl status cron

# Verificar permissões
ls -la /path/to/schedule_etl.sh

# Verificar logs do cron
grep CRON /var/log/syslog | tail -20
```

#### 5.9.2 Falhas na Execução

```bash
# Verificar logs específicos
tail -f /var/log/etl/etl.log

# Verificar status dos containers
docker compose ps

# Reiniciar serviços se necessário
docker compose restart
```

### 5.10 Próximos Passos

Após implementar o agendamento, você estará pronto para:

1. **Configurar o Data Warehouse**
2. **Ajustar relatórios**
3. **Monitorar execuções agendadas**
4. **Implementar alertas e notificações**

> **Importante**: Escolha a abordagem de agendamento que melhor se adequa à sua infraestrutura e necessidades. Para ambientes simples, use cron jobs. Para ambientes mais complexos com necessidade de monitoramento, use Prefect.

## 6. Instalar ambiente e configurar o Data Warehouse

Este tópico apresenta a configuração específica do ClickHouse como Data Warehouse, incluindo estrutura de tabelas, modelagem dimensional, otimizações e manutenção. As etapas de instalação do Docker e execução inicial já foram cobertas nos tópicos anteriores.

### 6.1 Arquitetura do Data Warehouse

O Data Warehouse implementado utiliza ClickHouse, um banco de dados colunar otimizado para análise de grandes volumes de dados.

#### 6.1.1 Camadas de Dados

O sistema segue a arquitetura Medallion com três camadas:

- **Bronze (Raw Data)**: Dados brutos ingeridos do Data Lake (MinIO)
- **Silver (Transformed Data)**: Dados limpos e transformados
- **Gold (Views Analíticas)**: Views dimensionais para análise

#### 6.1.2 Estrutura de Tabelas

```sql
-- Camada Bronze: Dados brutos
raw_data

-- Camada Silver: Transformações intermediárias
raw_data_normalize_keys
raw_data_remove_columns
raw_data_null_data_transformation
raw_data_normalize_dates
raw_data_normalize_geo
raw_data_normalize_enums

-- Camada Gold: Views dimensionais
view_propriedades
view_custos
view_tecnologia
view_fato_propriedades
```

### 6.2 Acessar o ClickHouse

Existem diferentes formas de acessar e gerenciar o ClickHouse:

#### 6.2.1 Via Cliente de Linha de Comando

```bash
# Acessar o ClickHouse via Docker
docker exec -it clickhouse clickhouse-client

# Acessar com query direta
docker exec -it clickhouse clickhouse-client --query "SELECT * FROM system.databases"

# Acessar com arquivo SQL
docker exec -it clickhouse clickhouse-client < script.sql
```

#### 6.2.2 Via Interface HTTP

O ClickHouse expõe uma interface HTTP na porta 8123:

```bash
# Consulta via curl
curl 'http://localhost:8123/?query=SELECT%20version()'

# Consulta com dados
curl 'http://localhost:8123/' --data 'SELECT COUNT(*) FROM raw_data'

# Consulta com formato JSON
curl 'http://localhost:8123/?query=SELECT%20*%20FROM%20raw_data%20LIMIT%2010&default_format=JSONEachRow'
```

#### 6.2.3 Via Ferramentas Gráficas

**DBeaver (Recomendado):**

1. Baixe e instale o [DBeaver](https://dbeaver.io/download/)
2. Crie nova conexão ClickHouse
3. Configure:
   - **Host**: localhost
   - **Port**: 8123
   - **Database**: cesb_dw
   - **User**: default
   - **Password**: (deixe em branco)

**DataGrip:**

1. Abra o DataGrip
2. New → Data Source → ClickHouse
3. Configure as mesmas informações

### 6.3 Estrutura do Database

O Data Warehouse utiliza um único database chamado `cesb_dw` que contém todas as tabelas e views.

#### 6.3.1 Verificar Database

```sql
-- Verificar databases existentes
SHOW DATABASES;

-- Usar database
USE cesb_dw;

-- Verificar tabelas
SHOW TABLES;

-- Verificar estrutura de uma tabela
DESCRIBE raw_data;
```

#### 6.3.2 Schema das Tabelas Principais

**Tabela: raw_data (Bronze)**

```sql
-- Estrutura da tabela de dados brutos
CREATE TABLE IF NOT EXISTS raw_data (
    id UUID DEFAULT generateUUIDv4(),
    data_arquivo String,
    municipio String,
    estado String,
    regiao String,
    area_total Nullable(Float64),
    tipo_imovel String,
    situacao_imovel String,
    valor_terra Nullable(Float64),
    valor_benfeitoria Nullable(Float64),
    valor_total Nullable(Float64),
    tecnologia_tratamento String,
    capacidade_projeto Nullable(Float64),
    ano_implantacao Nullable(Int32),
    custo_investimento Nullable(Float64),
    created_at DateTime DEFAULT now()
) ENGINE = MergeTree()
ORDER BY (created_at, id);
```

**Views Dimensionais (Gold)**

As views são criadas automaticamente pelo pipeline ETL a partir de arquivos SQL localizados em `app/src/views/sql/`. Principais views:

```sql
-- View de propriedades
view_propriedades: Dados geográficos e características das propriedades

-- View de custos
view_custos: Custos de investimento e valores

-- View de tecnologia
view_tecnologia: Tecnologias de tratamento e capacidades

-- View fato
view_fato_propriedades: Tabela fato para análises multidimensionais
```

### 6.4 Configurações de Performance

O ClickHouse já está otimizado, mas pode ser ajustado conforme a necessidade.

#### 6.4.1 Configurações de Memória

```bash
# Editar arquivo de configuração do ClickHouse
docker exec -it clickhouse bash

# Ajustar configurações (opcional)
cat >> /etc/clickhouse-server/config.d/memory.xml << EOF
<clickhouse>
    <max_memory_usage>10000000000</max_memory_usage>
    <max_memory_usage_for_user>10000000000</max_memory_usage_for_user>
    <max_bytes_before_external_group_by>8000000000</max_bytes_before_external_group_by>
    <max_bytes_before_external_sort>8000000000</max_bytes_before_external_sort>
</clickhouse>
EOF

# Reiniciar ClickHouse
docker compose restart clickhouse
```

#### 6.4.2 Otimização de Queries

```sql
-- Verificar plano de execução
EXPLAIN SELECT * FROM view_propriedades WHERE estado = 'SP';

-- Verificar estatísticas de tabelas
SELECT
    table,
    formatReadableSize(sum(data_compressed_bytes)) AS compressed_size,
    formatReadableSize(sum(data_uncompressed_bytes)) AS uncompressed_size,
    round(sum(data_compressed_bytes) / sum(data_uncompressed_bytes), 2) AS ratio
FROM system.parts
WHERE database = 'cesb_dw'
GROUP BY table;

-- Verificar uso de memória
SELECT
    query,
    memory_usage,
    formatReadableSize(memory_usage) AS readable_memory
FROM system.query_log
WHERE type = 'QueryFinish'
ORDER BY memory_usage DESC
LIMIT 10;
```

#### 6.4.3 Índices e Particionamento

```sql
-- Verificar partes da tabela
SELECT
    table,
    partition,
    name,
    rows,
    formatReadableSize(bytes_on_disk) AS size
FROM system.parts
WHERE database = 'cesb_dw' AND table = 'raw_data'
ORDER BY partition, name;

-- Otimizar tabela (merge de partes)
OPTIMIZE TABLE raw_data FINAL;
```

### 6.5 Gerenciamento de Views

As views dimensionais são criadas automaticamente pelo pipeline, mas podem ser gerenciadas manualmente.

#### 6.5.1 Verificar Views Existentes

```sql
-- Listar todas as views
SELECT name, create_table_query
FROM system.tables
WHERE database = 'cesb_dw' AND engine = 'View';

-- Verificar definição de uma view específica
SHOW CREATE TABLE view_propriedades;
```

#### 6.5.2 Recriar Views Manualmente

```bash
# Acessar diretório de views
cd app/src/views/sql

# Executar script SQL específico
docker exec -i clickhouse clickhouse-client < view_propriedades.sql

# Ou executar todas as views
for file in *.sql; do
    echo "Executando $file..."
    docker exec -i clickhouse clickhouse-client < "$file"
done
```

#### 6.5.3 Atualizar Views

```sql
-- Dropar view existente
DROP VIEW IF EXISTS view_propriedades;

-- Recriar view (executar SQL do arquivo)
-- Ou usar o script Python
docker compose exec app python src/views/views_manager.py
```

### 6.6 Monitoramento do Data Warehouse

#### 6.6.1 Verificar Saúde do Sistema

```sql
-- Verificar status do servidor
SELECT * FROM system.metrics LIMIT 10;

-- Verificar queries em execução
SELECT
    query_id,
    user,
    query,
    elapsed,
    formatReadableSize(memory_usage) AS memory
FROM system.processes;

-- Verificar queries recentes
SELECT
    query_start_time,
    query_duration_ms,
    query,
    read_rows,
    formatReadableSize(read_bytes) AS read_size
FROM system.query_log
WHERE type = 'QueryFinish'
ORDER BY query_start_time DESC
LIMIT 20;
```

#### 6.6.2 Monitorar Volume de Dados

```sql
-- Tamanho total do database
SELECT
    database,
    formatReadableSize(sum(bytes_on_disk)) AS total_size
FROM system.parts
WHERE database = 'cesb_dw'
GROUP BY database;

-- Tamanho por tabela
SELECT
    table,
    formatReadableSize(sum(bytes_on_disk)) AS size,
    sum(rows) AS total_rows
FROM system.parts
WHERE database = 'cesb_dw'
GROUP BY table
ORDER BY sum(bytes_on_disk) DESC;

-- Crescimento de dados
SELECT
    toDate(event_date) AS date,
    formatReadableSize(sum(bytes_on_disk)) AS daily_size
FROM system.parts
WHERE database = 'cesb_dw'
GROUP BY date
ORDER BY date DESC
LIMIT 30;
```

#### 6.6.3 Verificar Performance

```sql
-- Queries mais lentas
SELECT
    type,
    query_start_time,
    query_duration_ms / 1000 AS duration_seconds,
    read_rows,
    formatReadableSize(read_bytes) AS data_read,
    substring(query, 1, 100) AS query_preview
FROM system.query_log
WHERE type = 'QueryFinish'
ORDER BY query_duration_ms DESC
LIMIT 10;

-- Uso de CPU
SELECT
    event_time,
    ProfileEvent_OSCPUVirtualTimeMicroseconds / 1000000 AS cpu_seconds
FROM system.metric_log
ORDER BY event_time DESC
LIMIT 10;
```

### 6.7 Backup e Recuperação

#### 6.7.1 Backup Manual

```bash
# Backup de tabela específica
docker exec clickhouse clickhouse-client --query "SELECT * FROM cesb_dw.raw_data FORMAT Native" > backup_raw_data.native

# Backup de estrutura (schema)
docker exec clickhouse clickhouse-client --query "SHOW CREATE TABLE cesb_dw.raw_data" > schema_raw_data.sql

# Backup de todas as views
docker exec clickhouse clickhouse-client --query "SELECT concat('DROP VIEW IF EXISTS ', name, '; ', create_table_query, ';') FROM system.tables WHERE database = 'cesb_dw' AND engine = 'View'" > backup_views.sql
```

#### 6.7.2 Backup com ClickHouse Backup Tool

```bash
# Instalar clickhouse-backup (se não estiver instalado)
docker exec clickhouse bash -c "wget https://github.com/AlexAkulov/clickhouse-backup/releases/latest/download/clickhouse-backup-linux-amd64.tar.gz && tar -xzvf clickhouse-backup-linux-amd64.tar.gz -C /usr/local/bin/"

# Criar backup completo
docker exec clickhouse clickhouse-backup create full_backup_$(date +%Y%m%d_%H%M%S)

# Listar backups
docker exec clickhouse clickhouse-backup list

# Restaurar backup
docker exec clickhouse clickhouse-backup restore full_backup_20250107_143000
```

#### 6.7.3 Backup de Volumes Docker

```bash
# Parar containers
docker compose stop clickhouse

# Backup do volume
docker run --rm \
  -v clickhouse_data:/data \
  -v $(pwd)/backups:/backup \
  alpine tar czf /backup/clickhouse_data_$(date +%Y%m%d_%H%M%S).tar.gz -C /data .

# Reiniciar container
docker compose start clickhouse
```

#### 6.7.4 Restauração de Dados

```bash
# Restaurar de arquivo Native
cat backup_raw_data.native | docker exec -i clickhouse clickhouse-client --query "INSERT INTO cesb_dw.raw_data FORMAT Native"

# Restaurar schema
cat schema_raw_data.sql | docker exec -i clickhouse clickhouse-client

# Restaurar views
cat backup_views.sql | docker exec -i clickhouse clickhouse-client
```

### 6.8 Segurança e Controle de Acesso

#### 6.8.1 Criar Usuários

```sql
-- Criar usuário somente leitura
CREATE USER analyst IDENTIFIED WITH plaintext_password BY 'senha_segura';

-- Conceder permissões de leitura
GRANT SELECT ON cesb_dw.* TO analyst;

-- Criar usuário para ETL
CREATE USER etl_user IDENTIFIED WITH plaintext_password BY 'senha_etl';

-- Conceder permissões completas
GRANT ALL ON cesb_dw.* TO etl_user;
```

#### 6.8.2 Gerenciar Permissões

```sql
-- Listar usuários
SELECT * FROM system.users;

-- Verificar permissões
SHOW GRANTS FOR analyst;

-- Revogar permissões
REVOKE SELECT ON cesb_dw.view_custos FROM analyst;

-- Remover usuário
DROP USER analyst;
```

#### 6.8.3 Configurar Acesso Remoto

```bash
# Editar configuração de rede
docker exec -it clickhouse bash

cat >> /etc/clickhouse-server/config.d/network.xml << EOF
<clickhouse>
    <listen_host>::</listen_host>
    <listen_host>0.0.0.0</listen_host>
</clickhouse>
EOF

# Reiniciar ClickHouse
docker compose restart clickhouse
```

### 6.9 Manutenção do Data Warehouse

#### 6.9.1 Limpeza de Dados Antigos

```sql
-- Verificar dados mais antigos
SELECT
    min(created_at) AS oldest_data,
    max(created_at) AS newest_data,
    COUNT(*) AS total_rows
FROM raw_data;

-- Deletar dados antigos (exemplo: dados com mais de 1 ano)
ALTER TABLE raw_data DELETE WHERE created_at < now() - INTERVAL 1 YEAR;

-- Verificar operações de mutação
SELECT * FROM system.mutations WHERE table = 'raw_data';
```

#### 6.9.2 Otimização Regular

```sql
-- Otimizar tabela (consolidar partes)
OPTIMIZE TABLE raw_data FINAL;

-- Verificar fragmentação
SELECT
    table,
    count() AS parts_count,
    sum(rows) AS total_rows
FROM system.parts
WHERE database = 'cesb_dw' AND active
GROUP BY table;

-- Se houver muitas partes (>100), executar otimização
```

#### 6.9.3 Limpeza de Logs

```sql
-- Limpar logs antigos de queries
TRUNCATE TABLE system.query_log;

-- Limpar logs de métricas
TRUNCATE TABLE system.metric_log;

-- Configurar retenção automática
ALTER TABLE system.query_log MODIFY TTL event_date + INTERVAL 30 DAY;
```

### 6.10 Testes e Validação

#### 6.10.1 Validar Integridade dos Dados

```sql
-- Verificar consistência de dados
SELECT
    COUNT(*) AS total,
    COUNT(DISTINCT id) AS unique_ids,
    COUNT(*) - COUNT(DISTINCT id) AS duplicates
FROM raw_data;

-- Verificar valores nulos
SELECT
    countIf(municipio IS NULL) AS null_municipio,
    countIf(estado IS NULL) AS null_estado,
    countIf(valor_total IS NULL) AS null_valor_total
FROM raw_data;

-- Verificar ranges de valores
SELECT
    min(valor_total) AS min_valor,
    max(valor_total) AS max_valor,
    avg(valor_total) AS avg_valor,
    median(valor_total) AS median_valor
FROM raw_data
WHERE valor_total IS NOT NULL;
```

#### 6.10.2 Teste de Performance

```sql
-- Teste de consulta simples
SELECT count() FROM raw_data;

-- Teste de agregação
SELECT
    estado,
    COUNT(*) AS total,
    SUM(valor_total) AS valor_total_sum
FROM view_propriedades
GROUP BY estado
ORDER BY valor_total_sum DESC;

-- Teste de join (views)
SELECT
    p.estado,
    p.municipio,
    c.custo_investimento,
    t.tecnologia_tratamento
FROM view_propriedades p
LEFT JOIN view_custos c ON p.id = c.id
LEFT JOIN view_tecnologia t ON p.id = t.id
LIMIT 100;
```

### 6.11 Integração com Power BI

O Data Warehouse está pronto para ser consumido pelo Power BI.

#### 6.11.1 Configurar Conexão

1. **Abrir Power BI Desktop**
2. **Obter Dados → Mais → Banco de Dados → ClickHouse**
3. **Configurar conexão**:
   - **Servidor**: localhost:8123
   - **Banco de dados**: cesb_dw
   - **Modo de conectividade**: Import ou DirectQuery
4. **Selecionar views**: `view_propriedades`, `view_custos`, `view_tecnologia`

#### 6.11.2 Queries Otimizadas para Power BI

```sql
-- Query otimizada para importação
SELECT
    id,
    municipio,
    estado,
    regiao,
    tipo_imovel,
    valor_total,
    ano_implantacao,
    tecnologia_tratamento
FROM view_fato_propriedades
WHERE created_at >= today() - INTERVAL 1 YEAR;
```

### 6.12 Troubleshooting

#### 6.12.1 ClickHouse Não Inicia

```bash
# Verificar logs do container
docker logs clickhouse

# Verificar se a porta está sendo usada
netstat -tulpn | grep 8123

# Verificar espaço em disco
df -h

# Verificar memória disponível
free -h

# Reiniciar container
docker compose restart clickhouse
```

#### 6.12.2 Queries Muito Lentas

```sql
-- Verificar queries em execução
SELECT
    query_id,
    elapsed,
    read_rows,
    formatReadableSize(memory_usage) AS memory,
    query
FROM system.processes;

-- Matar query lenta
KILL QUERY WHERE query_id = 'identificador-da-query';

-- Otimizar tabelas
OPTIMIZE TABLE raw_data FINAL;
```

#### 6.12.3 Dados Não Aparecem

```bash
# Verificar se o pipeline está rodando
docker compose logs app | tail -50

# Verificar se há dados no MinIO
# Acessar http://localhost:9090

# Verificar se há mensagens no RabbitMQ
# Acessar http://localhost:15672

# Verificar logs de erro no ClickHouse
docker exec clickhouse clickhouse-client --query "SELECT * FROM system.errors"
```

### 6.13 Documentação e Recursos

#### 6.13.1 Documentação Oficial

- [ClickHouse Documentation](https://clickhouse.com/docs)
- [ClickHouse SQL Reference](https://clickhouse.com/docs/en/sql-reference)
- [ClickHouse Best Practices](https://clickhouse.com/docs/en/guides/best-practices)

#### 6.13.2 Comandos Úteis

```bash
# Acessar ClickHouse CLI
docker exec -it clickhouse clickhouse-client

# Exportar dados para CSV
docker exec clickhouse clickhouse-client --query "SELECT * FROM view_propriedades FORMAT CSV" > dados.csv

# Exportar dados para JSON
docker exec clickhouse clickhouse-client --query "SELECT * FROM view_propriedades FORMAT JSONEachRow" > dados.json

# Importar dados de CSV
cat dados.csv | docker exec -i clickhouse clickhouse-client --query "INSERT INTO raw_data FORMAT CSV"
```

### 6.14 Próximos Passos

Após configurar o Data Warehouse, você estará pronto para:

1. **Ajustar relatórios do Power BI** para apontar para o ClickHouse (tópico 7)
2. **Criar novos dashboards** utilizando as views dimensionais
3. **Implementar novos modelos analíticos**
4. **Configurar alertas e monitoramento** via Grafana

## 7. Ajuste dos relatórios para apontar para o banco de dados do Data Warehouse

Este tópico descreve o processo para conectar a ferramenta de visualização de dados, Power BI, ao Data Warehouse em ClickHouse e ajustar os relatórios existentes para utilizar a nova fonte de dados centralizada.

### 7.1 Pré-requisitos

Antes de iniciar, garanta que você possui:
1. Power BI Desktop: A versão mais recente instalada em sua máquina. Você pode baixá-lo na [Microsoft Store](https://www.google.com/search?q=https://aka.ms/pbi-desktop-store&authuser=1).
2. Ambiente Local em Execução: Todos os serviços do projeto (ClickHouse, MinIO, etc.) devem estar em execução. Utilize o comando docker compose up -d na raiz do projeto.
3. Acesso à Rede: O Power BI precisa conseguir acessar o container do ClickHouse. Como o container expõe a porta `8123`, a conexão via `localhost:8123` deve funcionar sem problemas.

### 7.2 Conectando o Power BI ao ClickHouse

O primeiro passo é estabelecer uma conexão entre o Power BI e o Data Warehouse.

#### 7.2.1 Criando uma Nova Fonte de Dados

1. Abra o Power BI Desktop.

2. Na guia Página Inicial, clique em Obter dados.

3. Na janela que se abre, selecione Banco de Dados na lista de categorias à esquerda.

4. Procure e selecione o conector ClickHouse. Clique em Conectar.

5. Na janela de configuração da conexão, preencha os seguintes campos:
* Na janela de configuração da conexão, preencha os seguintes campos:
* Servidor: localhost:8123 (ou o endereço do servidor se estiver em um ambiente externo).
* Banco de dados: `cesb_dw`.
* Modo de Conectividade de Dados: Você tem duas opções principais:
    * Importar: O Power BI irá copiar os dados do ClickHouse para o arquivo .pbix. As atualizações precisam ser agendadas. (Recomendado para melhor performance dos relatórios).
    * DirectQuery: O Power BI consultará o ClickHouse em tempo real a cada interação no relatório. Útil para dados que mudam constantemente, mas pode ser mais lento.
6. Clique em OK. Como a configuração padrão do ClickHouse não exige credenciais, a conexão deve ser estabelecida diretamente.

#### 7.2.2 Selecionando as Views para Análise

1. Após a conexão ser bem-sucedida, o navegador do Power BI será exibido.

2. Você verá uma lista de todas as tabelas e views disponíveis no banco de dados `cesb_dw`.

3. Selecione as views da camada Gold, que são preparadas para análise e consumo nos relatórios. Dê preferência a elas em vez das tabelas brutas (`raw_data`).
* `view_propriedades`
* `view_custos`
* `view_tecnologia`
* `view_fato_propriedades`
4. Clique em Carregar para importar os dados (se escolheu o modo "Importar") ou para configurar o modelo (se escolheu "DirectQuery").

### 7.3 Ajustando Relatórios Existentes

Se você possui um relatório `.pbix`que atualmente utiliza outra fonte de dados (como arquivos Excel ou CSV), siga os passos abaixo para "apontá-lo" para o ClickHouse.

#### 7.3.1 Alterando a Fonte de Dados

1. Abra o arquivo `.pbix` do relatório existente.

2. Na guia Página Inicial, clique em **Transformar dados**. Isso abrirá o Editor do Power Query.

3. No Editor do Power Query, na guia Página Inicial, clique em **Configurações da fonte de dados**.

4. Na lista de fontes de dados, selecione a fonte antiga (ex: o caminho para uma pasta com arquivos Excel).

5. Clique em **Alterar Fonte....**

6.Aqui, o processo pode variar. A forma mais segura é criar uma nova consulta para o ClickHouse (como no passo 7.2) e depois mesclar ou substituir as etapas da consulta antiga.

#### 7.3.2 Mapeando Campos e Corrigindo Erros (Recomendado)

A substituição direta da fonte de dados pode causar erros se os nomes das colunas ou tipos de dados forem diferentes. A abordagem mais robusta é:

1. No Editor do Power Query, conecte-se à nova fonte de dados do ClickHouse (seguindo o passo 7.2) sem remover a antiga. Você terá as consultas antigas e as novas lado a lado.

2. Compare as colunas e os tipos de dados entre a consulta antiga e a nova.

3. Em seu relatório, clique em um visual que está com erro.

4. No painel de Visualizações, substitua os campos da fonte de dados antiga pelos campos correspondentes da nova fonte de dados (ClickHouse).

5. Faça isso para todos os visuais do relatório.

6. Após garantir que todos os visuais e medidas DAX estão funcionando com a nova fonte, você pode excluir as consultas da fonte de dados antiga no Editor do Power Query.

### 7.4 Boas Práticas e Otimização

* Utilize as Views: Sempre construa seus relatórios sobre as views da camada Gold (`view_*`). Elas já contêm a lógica de negócio, limpeza e transformações necessárias, garantindo consistência.

* Modelo de Dados: No Power BI, vá para a exibição de Modelo (o terceiro ícone na barra esquerda) e garanta que os relacionamentos entre as views foram criados corretamente. O Power BI geralmente detecta isso, mas é bom verificar.

* Otimização de Consultas: Se estiver usando DirectQuery e notar lentidão, considere criar views ainda mais agregadas no ClickHouse para atender a dashboards específicos, reduzindo a carga de processamento.

* Atualização de Dados: Se estiver usando o modo Importar, configure uma atualização agendada no serviço do Power BI Online para manter seus dados atualizados. Isso exigirá a instalação de um gateway de dados se o seu Data Warehouse não for acessível publicamente.

### 7.5 Solução de Problemas Comuns

* **Erro de Conexão:**
    * Verifique se os containers do Docker estão em execução (`docker compose ps`).

    * Certifique-se de que não há um firewall bloqueando a porta `8123`.

    * Confirme se o nome do servidor (`localhost:8123`) e do banco de dados (`cesb_dw`) estão corretos.

* **Relatório Quebrado Após Mudar a Fonte:**
    * Isso geralmente ocorre por nomes de colunas diferentes. Verifique no Editor do Power Query se os nomes das colunas da nova fonte correspondem exatamente aos da antiga. Se não, renomeie-os na própria consulta do Power Query.
    * Tipos de dados incompatíveis (ex: texto em vez de número) também podem quebrar visuais. Corrija os tipos de dados na etapa "Tipo Alterado" do Power Query.

> **Importante**: Ao finalizar o ajuste, salve o arquivo `.pbix` com um novo nome (ex: `Relatorio_Vendas_DW.pbix`) para manter um backup da versão original que utilizava a fonte de dados antiga. Isso garante uma reversão fácil caso seja necessário.