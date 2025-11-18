# Gestão Evolutiva do Projeto Sprint 1

# Sumário

- [1. Organização da Sprint 1](#1-organização-da-sprint-1)
    - [1.1. Estruturação do Backlog](#11-estruturação-do-backlog)
    - [1.2. Épicos (features)](#12-épicos-features)
    - [1.3. User Stories](#13-user-stories)
    - [1.4. Tasks](#14-tasks)
- [2. Métricas da Sprint 1](#2-métricas-da-sprint-1)
    - [2.1. Throughput](#21-throughput)
    - [2.2. Cycle Time](#22-cycle-time)
    - [2.3. Burndown Chart](#23-burndown-chart)
- [3. Sprint 2](#3-sprint-2)
    - [3.1. Épicos (features)](#31-épicos-features)
    - [3.2. User Stories](#32-user-stories)
    - [3.3. Tasks](#33-tasks)
- [4. Conformidade com o Escritório De Projetos](#4-conformidade-com-o-escritório-de-projetos)
- [5. Políticas de Gestão de Configuração](#5-políticas-de-gestão-de-configuração)

# 1. Organização da Sprint 1

## 1.1. Estruturação do Backlog

Estruturamos o backlog do projeto seguindo a seguinte estrutura:

- Ententendemos todos os artefatos individualmente
- Identificamos cada tópico dentro dos artefatos
- Realizamos a divisão de tasks com base nos tópicos de cada um dos artefatos
- A divisão, por hora, ocorreu por meio da planning em grupo, onde cada membro do grupo contribuiu com a divisão das tasks.

Dentro dos cards do backlog, adicionamos os seguintes itens:

- Título do card: A nomenclatura do card contém:
  - Identificador do artefato da adalove por meio da primeira palavra do nome do artefato (exemplo: Aretfato de `Contextualização e Especificação de Requisitos do Projeto - versão 1` identificamos como `[Contextualização]`)
  - Nome do tópico do respectivo artefato
- Descrição do card: A descrição do card contém:
  - Nome completo do artefato
  - Descrição presente no artefato dentro da Adalove, facilitando a visualização do que precisa ser realizado dentro da task
  - User Storie, uma vez que achamos mais fácil e simples num primeiro momento descrevê-la dentro de cada card, contemplando o que precisa ser realizado dentro da task
  - Critérios de avaliação previstos dentro do artefato
  - Informações adicionais, como o nome do arquivo markdown que determinada task precisa estar presente.

## 1.2 Épicos (features)

Para criarmos as features, **criamos uma nova coluna dentro do nosso quadro da sprint 1 do Trello**, uma vez que não seria necessária nenhuma integração com ferramentas pagas ou outra complicação, de modo a tornar o processo mais simples e rápido. Dessa forma, essa coluna se chama `Épicos` e contém os épicos que contemplam a sprint 1 - a imagem abaixo ilustra a coluna:

![Épicos](./images/epicos.png)

Por meio desses épicos, conseguimos usar uma extensão do Trello denominada `Card Relationships`, que nos permite relacionar os cards de uma coluna a outra, de modo a criar uma hierarquia entre os cards. As imagens abaixo ilustram como cada Épico se relacionou com as tasks do backlog:

**Épico: Contextualização e Especificação de Requisitos do Projeto - versão 1**

![Épico: Contextualização e Especificação de Requisitos do Projeto - versão 1](./images/epico_contextualizacao.png)

**Épico: Modelagem Dimensional do Data Warehouse - versão 1**

![Épico: Modelagem Dimensional do Data Warehouse](./images/epico_modelagem_dimensional.png)

**Épico: Especificação dos Dashboards em Power BI**

![Épico: Especificação dos Dashboards em Power BI](./images/epico_dashboards.png)

**Épico: Gestão Evolutiva do Projeto**

![Épico: Gestão Evolutiva do Projeto](./images/epico_gestao_evolutiva.png)

Resumo dos épicos em formato de tabela:

| ID  | Feature (Épico)                                           | Objetivo                                          | Status    |
| --- | --------------------------------------------------------- | ------------------------------------------------- | --------- |
| F01 | Contextualização e Especificação de Requisitos            | Consolidar requisitos funcionais e não funcionais | Backlog   |
| F02 | Gestão da Sprint 1                                        | Registro da gestão e evolução da sprint           | Concluído |
| F03 | Gestão da Sprint 2                                        | Planejamento completo da Sprint 2                 | Concluído |
| F04 | Especificação — Tabela de Rastreabilidade RF ↔ Dashboards | Mapear relação requisitos/dashboards              | Concluído |
| F05 | Especificação — Visão Geral & Descrição de Dashboards     | Detalhar estrutura e KPIs                         | Concluído |

## 1.3. User Stories

Dentro de cada task, criamos uma user story, uma vez que achamos mais fácil e simples num primeiro momento descrevê-la dentro de cada card, contemplando o que precisa ser realizado dentro da task. Ademais, é válido destacar que a escrita da user story foi realizada levando em consideração o épico que a task está relacionada. Abaixo há uma tabela que relaciona as user stories com as tasks:

| Nome do Card                                                             | User Story                                                                                                                                                                                                                                                                                                                       |
| ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Cenário Organizacional e de Governança**                               | **Como** membro da equipe de análise de requisitos, **eu quero** reunir e descrever o contexto organizacional, estratégico e de governança do parceiro, **para que** possamos entender o ambiente em que o projeto será executado e garantir que as decisões de escopo e estratégia estejam alinhadas à realidade institucional. |
| **1.3. Governança de Dados do Parceiro**                                 | **Como** especialista em dados, **eu quero** mapear a estrutura de governança de dados do parceiro, incluindo práticas técnicas, legais e organizacionais, **para que** possamos avaliar o nível de maturidade da organização no uso e gestão de dados e garantir conformidade com a LGPD.                                       |
| **2. Requisitos Funcionais (RFs)**                                       | **Como** analista de requisitos, **eu quero** redigir os requisitos funcionais utilizando o formato de user story com personas reais, **para que** a equipe compreenda claramente as funcionalidades do sistema e consiga rastreá-las com testes.                                                                                |
| **3. Requisitos Não Funcionais (RNFs)**                                  | **Como** responsável pela qualidade do sistema, **eu quero** especificar requisitos não funcionais com base na ISO 25010, utilizando user stories e atributos como desempenho, segurança e usabilidade, **para que** o sistema atenda aos padrões de qualidade esperados e seja possível validá-los por meio de testes.          |
| **4. Testes de Usuário e Critérios de Aceitação**                        | **Como** membro da equipe de validação, **eu quero** estruturar testes de usuário para cada requisito funcional e não funcional, **para que** seja possível validar de forma objetiva e mensurável se os requisitos foram corretamente implementados.                                                                            |
| **5. Tabela de Correlação RF ↔ RNF**                                     | **Como** analista de requisitos, **eu quero** criar uma tabela que relacione cada requisito funcional aos requisitos não funcionais associados, **para que** seja possível visualizar como os atributos de qualidade sustentam as funcionalidades e garantir coerência entre os requisitos do projeto.                           |
| **1. Tabelas de Fato**                                                   | **Como** modelador de dados do projeto, **eu quero** identificar e documentar as tabelas de fato do data warehouse, definindo nome, granularidade e medidas, **para que** possamos representar com precisão os eventos e transações dos processos de negócio analisados.                                                         |
| **[Modelagem] 2. Tabelas de Dimensão**                                   | **Como** modelador de dados, **eu quero** estruturar as tabelas de dimensão nomeando-as, listando atributos relevantes e identificando hierarquias, **para que** as análises tenham o contexto descritivo necessário para gerar insights.                                                                                        |
| **[Modelagem] 3. Data Mapping**                                          | **Como** responsável pela modelagem e integração de dados, **eu quero** mapear os campos das bases operacionais para os atributos das tabelas de fato e dimensão, **para que** seja possível garantir consistência e rastreabilidade na carga de dados do DW.                                                                    |
| **[Modelagem] 4. Transformações ETL**                                    | **Como** engenheiro de dados, **eu quero** documentar todas as transformações envolvidas no processo de ETL, incluindo limpezas, joins, deduplicações e padronizações, **para que** o pipeline de dados seja transparente, consistente e confiável.                                                                              |
| **[Especificação] 1. Visão Geral e 2. Descrição dos Dashboards Criados** | **Como** analista de BI do projeto, **eu quero** descrever a visão geral e os detalhes técnicos de cada dashboard criado, **para que** os dashboards estejam bem documentados, respondam às perguntas-chave do negócio e sejam facilmente compreendidos.                                                                         |
| **[Especificação] 3. Tabela de Rastreabilidade RF ↔ Dashboards**         | **Como** analista de requisitos e BI, **eu quero** relacionar cada requisito funcional aos dashboards que o atendem, **para que** possamos garantir rastreabilidade entre os objetivos do projeto e as entregas analíticas realizadas.                                                                                           |
| **[Especificação] 4. Medidas DAX Criadas**                               | **Como** desenvolvedor de dashboards, **eu quero** documentar todas as medidas DAX criadas, incluindo nome, fórmula e finalidade, **para que** o uso das medidas seja transparente e facilite a manutenção das análises.                                                                                                         |

## 1.4 Tasks

| Nome da Task                                                             | Descrição Resumida                                                                                        |
| ------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------- |
| **Cenário Organizacional e de Governança**                               | Levantar dados institucionais do parceiro: nome, setor, localização, missão, histórico, produtos/serviços |
|                                                                          | Pesquisar cenário do setor: concorrência, tendências, desafios, oportunidades                             |
|                                                                          | Definir objetivos claros com verbos de ação                                                               |
|                                                                          | Delimitar escopo e fora de escopo com justificativas                                                      |
|                                                                          | Modelar o fluxo de valor da organização com diagrama                                                      |
|                                                                          | Criar matriz de stakeholders (poder x interesse)                                                          |
| **1.3. Governança de Dados do Parceiro**                                 | Levantar estrutura de governança de dados (comitês, responsáveis, ferramentas)                            |
|                                                                          | Documentar controle de acessos, permissões, auditoria e rastreabilidade                                   |
|                                                                          | Identificar políticas de segurança da informação (criptografia, backups, etc)                             |
|                                                                          | Mapear práticas de adequação à LGPD (consentimento, dados sensíveis, direitos)                            |
|                                                                          | Verificar política de uso de dados (análises, modelos, BI)                                                |
|                                                                          | Listar métricas de qualidade e processos de correção de inconsistências                                   |
| **2. Requisitos Funcionais (RFs)**                                       | Criar user stories reais com personas e ações claras                                                      |
|                                                                          | Numerar cada RF (RF01, RF02...)                                                                           |
|                                                                          | Associar cada RF a pelo menos um teste de usuário                                                         |
| **3. Requisitos Não Funcionais (RNFs)**                                  | Definir atributos ISO 25010 aplicáveis (ex: desempenho, usabilidade)                                      |
|                                                                          | Redigir os RNFs como user stories com personas reais                                                      |
|                                                                          | Numerar cada RNF (RNF01, RNF02...)                                                                        |
|                                                                          | Associar cada RNF a pelo menos um teste de usuário                                                        |
| **4. Testes de Usuário e Critérios de Aceitação**                        | Criar template de teste com: pré-condição, execução, resultado esperado, pós-condição                     |
|                                                                          | Redigir um teste para cada RF                                                                             |
|                                                                          | Redigir um teste para cada RNF                                                                            |
| **5. Tabela de Correlação RF ↔ RNF**                                     | Criar tabela com RFs nas linhas e RNFs nas colunas                                                        |
|                                                                          | Relacionar RFs aos RNFs com marcação visual (ex: “X”)                                                     |
|                                                                          | Validar coerência entre requisitos e atributos de qualidade                                               |
| **1. Tabelas de Fato**                                                   | Nomear tabelas de fato (ex: Fato_Colheita)                                                                |
|                                                                          | Definir granularidade de cada fato (por evento, por safra, etc)                                           |
|                                                                          | Listar as medidas relevantes por tabela (ex: produtividade, custo, tempo)                                 |
| **[Modelagem] 2. Tabelas de Dimensão**                                   | Nomear tabelas de dimensão (ex: Dim_Produtor, Dim_Safra)                                                  |
|                                                                          | Listar atributos descritivos relevantes                                                                   |
|                                                                          | Identificar hierarquias existentes (ex: Município → Estado)                                               |
| **[Modelagem] 3. Data Mapping**                                          | Mapear campo da origem → campo no DW                                                                      |
|                                                                          | Definir tabela de destino (fato ou dimensão)                                                              |
|                                                                          | Descrever tipo de transformação ou agregação aplicada                                                     |
| **[Modelagem] 4. Transformações ETL**                                    | Listar limpezas (ex: remoção de nulos, padronização de datas)                                             |
|                                                                          | Descrever joins entre fontes distintas                                                                    |
|                                                                          | Identificar regras de deduplicação e uso de chave surrogate                                               |
|                                                                          | Padronizar nomenclaturas, unidades e categorias (ex: sim/não → booleano)                                  |
| **[Especificação] 1. Visão Geral e 2. Descrição dos Dashboards Criados** | Descrever objetivo geral dos dashboards (perguntas de negócio)                                            |
|                                                                          | Para cada dashboard: nome, objetivo, filtros, medidas, visuais e justificativas                           |
|                                                                          | Inserir prints ou link de acesso (Power BI Service)                                                       |
| **[Especificação] 3. Tabela de Rastreabilidade RF ↔ Dashboards**         | Relacionar RFs com dashboards que os atendem                                                              |
|                                                                          | Indicar tipo visual principal e medidas usadas                                                            |
|                                                                          | Criar tabela final com colunas: RF, Dashboard, Visual, Medidas                                            |
| **[Especificação] 4. Medidas DAX Criadas**                               | Listar cada medida: nome, fórmula em DAX, objetivo e uso                                                  |

# 2. Métricas da Sprint 1

## 2.1 Throughput

Para calcular o throughput, utilizamos a fórmula:

```
Throughput = Total de pontos entregues / Total de itens entregues
```

Além desse cálculo, contamos com uma extensão no Trello chamada `Corello`, a qual nos ajudou, de forma mais visual, a entender como foi a evolução do throughput da sprint 1. Dessa forma, de acordo com a imagem abaixo, podemos perceber que **todos os cards da sprint 1 foram entregues** até o fechamento da sprint, o que nos mostra que o throughput da sprint 1 foi de 100%.

![Throughput](./images/throughput.png)

O dashboard do Corrello apresenta métricas claras e objetivas sobre o desempenho da Sprint 1, demonstrando resultados excepcionais:

**Métricas Principais:**

- **Cards Velocity**: 16 cards processados
- **Cards entregues em datas corretas**: 0 cards atrasados
- **Cards entregues em datas atrasadas**: 0 cards fora do prazo
- **Cards status de completude da sprint 1**: 16 cards concluídos

**Análise de Performance:**

1. **Throughput Perfeito**: A equipe conseguiu processar e entregar 16 cards durante a Sprint 1, demonstrando alta capacidade de execução.

2. **Zero Atrasos**: Todos os cards foram entregues dentro do prazo estabelecido, evidenciando:

   - Planejamento realista e eficaz
   - Boa estimativa de capacidade da equipe
   - Execução disciplinada do cronograma

3. **100% de Conclusão**: Todos os 16 cards planejados foram completados, indicando:
   - Escopo bem definido e gerenciável
   - Comprometimento total da equipe
   - Ausência de impedimentos críticos

Este resultado de throughput demonstra uma equipe madura e bem organizada, capaz de:

- Planejar adequadamente o escopo da sprint
- Manter consistência na entrega
- Cumprir compromissos assumidos
- Trabalhar de forma previsível e confiável

O throughput de 16 cards com 0% de atraso estabelece uma baseline sólida para o planejamento das próximas sprints, permitindo estimativas mais precisas de capacidade e cronograma.

## 2.2 Cycle Time

Através da extensão `Corello`, conseguimos calcular o cycle time da sprint 1, uma vez que a mesma nos permite visualizar o tempo de cada card, desde o momento em que ele é criado até o momento em que ele é fechado. Abaixo há uma imagem que ilustra o gráfico de cycle time da sprint 1 e, também, outra imagem que resume o cycle time da sprint 1.

![Cycle Time](./images/cycle_time.png)

![Cycle Time](./images/cycle_time_resumo.png)

Com base nos dados apresentados pelos gráficos de cycle time, podemos extrair insights importantes sobre o fluxo de trabalho da equipe durante a Sprint 1:

**Tempo Total em Progresso:**

- **50% dos cards** foram completados em **8 dias** ou menos
- **85% dos cards** foram completados em **9 dias** ou menos
- **95% dos cards** foram completados em **9 dias** ou menos

**Análise por Estágio do Workflow:**

1. **Backlog**: Os cards permaneceram no backlog por períodos variados:

   - 50% dos cards: até 5 dias
   - 85% dos cards: até 7 dias
   - 95% dos cards: até 8 dias

2. **Em Desenvolvimento**: Esta foi a fase mais longa do processo:

   - 50% dos cards: até 1 dia
   - 85% dos cards: até 4 dias
   - 95% dos cards: até 7 dias

3. **Aguardando Review** e **Em Review**: Ambas as fases de revisão foram muito eficientes:
   - Consistentemente 1 dia para todos os percentis (50%, 85%, 95%)

O gráfico de controle mostra uma evolução interessante do cycle time ao longo da sprint. Observa-se que houve uma tendência de aumento gradual no cycle time durante os primeiros dias (13-14 de agosto), atingindo um pico de aproximadamente 8-9 dias, seguido por uma estabilização em torno de 8 dias.

Esta análise revela que a equipe teve um processo de revisão muito eficiente (apenas 1 dia tanto para "Aguardando Review" quanto para "Em Review"), mas o tempo em desenvolvimento foi o principal gargalo, variando significativamente entre os cards. O tempo no backlog também mostrou variação, sugerindo que alguns cards ficaram esperando para serem iniciados por mais tempo que outros.

A consistência nos tempos de review (sempre 1 dia) indica um processo de qualidade bem estabelecido e ágil da equipe.

## 2.3 Burndown Chart

A extensão `Corello` também nos permite visualizar o burndown chart da sprint 1, uma vez que a mesma nos permite visualizar o progresso da sprint 1, desde o momento em que ela é iniciada até o momento em que ela é fechada. Abaixo há uma imagem que ilustra o gráfico de burndown chart da sprint 1.

![Burndown Chart](./images/burndown_chart.png)

Analisando o gráfico de burndown da Sprint 1, podemos observar um padrão interessante de trabalho da equipe. A linha azul sólida representa o trabalho real executado, enquanto a linha pontilhada laranja representa o trabalho ideal planejado.

O gráfico mostra que durante os primeiros dias da sprint (4 a 7 de agosto), não houve progresso significativo, mantendo-se próximo a 15 cards pendentes. A partir do dia 8 de agosto (sexta-feira), iniciou-se um progresso constante e acelerado, com a equipe conseguindo manter um ritmo de entrega consistente até aproximadamente o dia 15 de agosto.

É notável que a equipe conseguiu superar a linha ideal de progresso a partir do meio da sprint, finalizando todas as 12 tarefas antes do prazo final previsto (18 de agosto). Este padrão sugere que, embora tenha havido um início mais lento, a equipe foi capaz de se organizar e acelerar o trabalho de forma eficiente, entregando 100% do escopo planejado.

# 3. Sprint 2

Para a sprint 2, iremos manter os seguintes combinados, de acordo com o andamento da sprint 1:

- Iremos manter o mesmo processo de daily, uma vez que a mesma foi bem sucedida e eficiente.
- Iremos manter o mesmo funcionamento da organização do Trello, dado que o grupo achou que o mesmo foi eficiente e funcional.
- Iremos manter o mesmo processo de estruturação dos cards de tasks, uma vez que há um modelo bem organizado e funcional para o dia a dia.
- Iremos manter o mesmo processo de organização dos épicos, uma vez que o mesmo foi bem sucedido e eficiente.
- Iremos focar em manter métricas bem sucedidas e eficientes, uma vez que a sprint 1 foi bem sucedida e eficiente.

## 3.1 Épicos (features)

Os épicos previstos para a sprint 2 são:

- **Contextualização e Especificação de Requisitos do Projeto - versão 2**: A ideia é que o foco seja consolidar o que definimos na sprint 1, mas com uma abordagem mais detalhada e aprofundada.
- **Modelagem Dimensional do Data Warehouse - versão 2**: A ideia é que o foco seja consolidar o que definimos na sprint 1, mas com uma abordagem mais detalhada e aprofundada.
- **Especificação dos Dashboards em Power BI - versão 2**: A ideia é que o foco seja consolidar o que definimos na sprint 1, mas com uma abordagem mais detalhada e aprofundada.
- **Gestão Evolutiva do Projeto - versão 2**: Consolidar o que deu certo na sprint 2 e focar na sprint 3.

## 3.2 User Stories

As user stories iremos planejar com mais detalhes no **momento da planning**, dado que teremos mais foco e atenção ao que realmente precisa ser feito, uma vez que o nosso foco, neste momento, tem sido finalizar a sprint 1 antes de começar a sprint 2. Entretanto, iremos manter o mesmo processo de escrita das user stories, a qual seguiu o seguinte modelo:

```
Como [persona], eu quero [funcionalidade], para [benefício]
```

## 3.3 Tasks

As tasks iremos planejar com mais detalhes no **momento da planning**, dado que teremos mais foco e atenção ao que realmente precisa ser feito, uma vez que o nosso foco, neste momento, tem sido finalizar a sprint 1 antes de começar a sprint 2. Entretanto, iremos manter o mesmo processo de escrita das tasks/cards, a qual seguiu o seguinte modelo:

- Título do card: A nomenclatura do card contém:
  - Identificador do artefato da adalove por meio da primeira palavra do nome do artefato (exemplo: Aretfato de `Contextualização e Especificação de Requisitos do Projeto - versão 1` identificamos como `[Contextualização]`)
  - Nome do tópico do respectivo artefato
- Descrição do card: A descrição do card contém:
  - Nome completo do artefato
  - Descrição presente no artefato dentro da Adalove, facilitando a visualização do que precisa ser realizado dentro da task
  - User Storie, uma vez que achamos mais fácil e simples num primeiro momento descrevê-la dentro de cada card, contemplando o que precisa ser realizado dentro da task
  - Critérios de avaliação previstos dentro do artefato
  - Informações adicionais, como o nome do arquivo markdown que determinada task precisa estar presente.

> Importante ressaltar que os itens acima já garagem o Definition of Done.

# 4. Conformidade com o Escritório De Projetos

Para manter a conformidade com o Escritório de projetos, realizamos os seguintes itens já na sprint 1:

- Criação do `readme.md` do repositório, contendo integrantes, professores, visão geral do projeto, histórico de lançamento e licença. O mesmo será atualizado a cada sprint.
- Estruturação inicial das pastas presentes no repositório, seguindo sempre o modelo de ter uma pasta específica para documentação, imagens, etc. O mesmo será atualizado a cada sprint.

Itens que serão atualizados no futuro, ao decorrer do projeto:

- Explicação de cada um dos arquivos markdown presentes no repositório, de forma a facilitar a compreensão do parceiro ao receber o projeto.
- Esxplicação da estrutura de pastas quando a parte de programação estiver efetivamente iniciada.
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

Abaixo há uma imagem que evidencia o processo de releases:

![Releases](./images/releases.png)



> Chat Utilizado: [ChatGPT](https://chatgpt.com/)
