# Contextualização e Especificação de Requisitos do Projeto

# Sumário

- [1. Cenário Organizacional e de Governança](#1-cenário-organizacional-e-de-governança)
  - [1.1 Visão Geral do Parceiro e do Projeto](#11-visão-geral-do-parceiro-e-do-projeto)
  - [1.2 Alinhamento Estratégico](#12-alinhamento-estratégico)
  - [1.3. Governança de Dados do Parceiro](#13-governança-de-dados-do-parceiro)
    - [1.3.1 Estrutura Organizacional da Governança de Dados](#131-estrutura-organizacional-da-governança-de-dados)
    - [1.3.2 Atributos de Qualidade dos Dados](#132-atributos-de-qualidade-dos-dados)
    - [1.3.3 Gestão de Metadados e Catálogo de Dados](#133-gestão-de-metadados-e-catálogo-de-dados)
    - [1.3.4 Classificação de Dados e Proteção](#134-classificação-de-dados-e-proteção)
    - [1.3.5 Segurança e Acesso aos Dados](#135-segurança-e-acesso-aos-dados)
    - [1.3.6 Ciclo de Vida dos Dados](#136-ciclo-de-vida-dos-dados)
    - [1.3.7 Avaliação de Maturidade em Governança](#137-avaliação-de-maturidade-em-governança)
- [2. Requisitos Funcionais (RFs)](#2-requisitos-funcionais-rfs)
- [3. Requisitos Não Funcionais (RNFs)](#3-requisitos-não-funcionais-rnfs)
- [4. Testes de Usuário e Critérios de Aceitação](#4-testes-de-usuário-e-critérios-de-aceitação)
- [5. Tabela de Correlação RF ↔ RNF](#5-tabela-de-correlação-rf--rnf)
  - [5.1 Tabela de Correlação](#51-tabela-de-correlação)
  - [5.2 Justificativa da Correlação](#52-justificativa-da-correlação)
- [6. Referências](#6-referências)


## 1. Cenário Organizacional e de Governança

&emsp;O **Comitê Estratégico Soja Brasil (CESB)** é uma Organização da Sociedade Civil de Interesse Público (OSCIP), sem fins lucrativos, fundada em 2008, fruto do comprometimento de profissionais que buscam aumentar a produtividade da soja por meio de práticas de cultivo inovadoras, sustentáveis e rentáveis. Com atuação nacional, a entidade promove o **Desafio Nacional de Máxima Produtividade da Soja**, reunindo anualmente centenas de produtores e consultores técnicos para avaliar, auditar e premiar as áreas de maior produtividade no país.

&emsp;No contexto global, o Brasil é o maior exportador de soja e um dos maiores produtores mundiais, com produção de aproximadamente **124,8 milhões de toneladas** e produtividade média de **3.379 kg/ha** na safra 2019/2020, segundo dados da **CONAB** e do **USDA**. Os principais estados produtores são Mato Grosso, Paraná e Rio Grande do Sul, e essa relevância econômica reforça a importância de iniciativas voltadas à melhoria contínua das práticas agrícolas.

<p align="center"><strong>Figura X: Gráfico de Produção de Soja no Biênio 2019-2020</strong></p>

![output.png](/docs/images/output.png)
*Fonte: CONAB; USDA – Dados de produção e produtividade da soja no Brasil e principais estados produtores no biênio 2019/2020.*

### 1.1 Visão Geral do Parceiro e do Projeto

&emsp;O CESB atua no setor agrícola, com foco na cadeia produtiva da soja e na difusão de conhecimento técnico para incremento de produtividade. Sua principal ação, o **Desafio Nacional de Máxima Produtividade da Soja**, tem papel central na coleta e análise de dados agronômicos em escala nacional. Na edição 2024/2025, o desafio registrou **4.725 áreas inscritas**, sendo **812 auditadas em campo**, totalizando cerca de **4 milhões de hectares** plantados. A produtividade média foi de **95,69 sc/ha**, contra **58,9 sc/ha** da média nacional. Aproximadamente **67%** dos participantes superaram 90 sc/ha e cerca de **300 produtores** atingiram mais de 100 sc/ha. A média dos **TOP 10** das três últimas edições foi de **105,56 sc/ha**.

&emsp;O projeto proposto busca atender a um problema identificado pelo parceiro: o **alto volume de dados heterogêneos e, por vezes, inconsistentes**, oriundos do sistema de inscrição do desafio. Atualmente, há dificuldades técnicas e de tempo para sanitizar dados discrepantes, padronizar informações de livre digitação (como nomes de produtos) e extrair insights relevantes de forma ágil.

**Objetivos do projeto:**

* Identificar e corrigir dados de entrada errôneos ou inconsistentes.
* Desenvolver dashboards intuitivos que facilitem a análise e a comunicação dos dados.
* Apoiar a tomada de decisão baseada em dados e difundir melhores práticas agrícolas.

**Escopo:**

* Inclusão: Sanitização automatizada de dados, padronização de unidades e nomenclaturas, visualização em dashboards, e geração de relatórios estratégicos.
* Exclusão: Alterações estruturais no sistema de inscrição e coleta em campo; integrações externas que não estejam relacionadas diretamente à análise e visualização de dados.

### 1.2 Alinhamento Estratégico

&emsp;O projeto está inserido no **fluxo de valor do CESB** no ponto em que os dados coletados durante o desafio são tratados, analisados e transformados em conhecimento técnico para parceiros, produtores e consultores. A iniciativa fortalece o papel do CESB como referência na disseminação de práticas agrícolas de alta produtividade.

**Stakeholders principais:**

* **Líder Executivo:** Luiz Antonio da Silva (Diretor Executivo)
* **Ponto Focal Técnico:** Lorena Moura (Coordenadora Técnica)
* **Apoio Técnico e TI:** João Vitor Ganem (Coordenador Técnico) e Ivã Braga (Suporte de TI)
* **Orientação Acadêmica:** Prof. Hermano Peixoto de Oliveira Junior
* **Possível acompanhamento:** Membros fundadores e board do CESB

**Processos organizacionais impactados:**

* Coleta, tratamento e análise de dados agronômicos.
* Elaboração de boletins técnicos, artigos e relatórios para parceiros.
* Comunicação de resultados e práticas agrícolas.

**Metas estratégicas relacionadas:**

* Aumento sustentável da produtividade nacional de soja.
* Maior eficiência na gestão e uso de dados.
* Disseminação ágil e precisa de conhecimento técnico.

A tabela abaixo compõe o mapeamento dessas estratégias:

| Categoria                   | Descrição                                                                                                                                                                               |
| --------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Setor de atuação**        | Agricultura – cadeia produtiva da soja.                                                                                                                                                 |
| **Estratégia de dados**     | Coleta anual desde 2008, com aprimoramentos contínuos no sistema de inscrição para atender demandas de mercado e necessidades técnicas.                                                 |
| **Governança de dados**     | Cumprimento da **LGPD**, anonimização de dados pessoais, acesso restrito a informações sensíveis e uso exclusivo para fins técnicos e institucionais.                                   |
| **Desafios atuais**         | Alto volume de dados heterogêneos; inconsistências de preenchimento; falta de padronização de nomenclaturas e unidades de medida; limitação de recursos humanos para tratamento manual. |
| **Stakeholders Envolvidos** | Luiz Antonio da Silva, Lorena Moura, João Vitor Ganem, Ivã Braga, Prof. Hermano Peixoto de Oliveira Junior, possíveis membros fundadores e board do CESB.                               |

### 1.3. Governança de Dados do Parceiro

Durante o processo de levantamento foi identificado que o parceiro **não possui um documento formal** com diretrizes de governança de dados. A estrutura atual é sustentada principalmente por dois analistas, Lorena e João, responsáveis pela manipulação das informações e pelo compartilhamento filtrado com a diretoria. Esta diretoria, composta por cerca de 20 consultores do CESB, acessa apenas informações consideradas mais sensíveis.

Os **acessos a dados** são controlados manualmente: Lorena e João têm acesso completo, parte da diretoria recebe acesso filtrado e patrocinadores acessam apenas informações relacionadas aos seus projetos. Não há mecanismos estruturados de auditoria, trilhas de acesso ou rastreabilidade.

Em termos de **segurança da informação**, verificou-se que não há uso de criptografia ou medidas preventivas contra vazamentos. O único mecanismo existente é a realização de backups periódicos.

Quanto à **conformidade com a LGPD**, o processo é manual e depende da filtragem feita pela equipe de analistas antes do compartilhamento. Não há coleta formal de consentimento, tratamento estruturado de dados sensíveis ou processos para atendimento aos direitos dos titulares.

No que diz respeito à **política de uso de dados**, não existe documento formal que regulamente como os dados podem ser utilizados para análise ou para o desenvolvimento de modelos.

Por fim, observou-se que **não existem métricas de qualidade de dados** estabelecidas. A equipe relatou dificuldades em implementar práticas mais robustas de monitoramento e correção de inconsistências devido ao tamanho reduzido da equipe responsável.

#### 1.3.1 Estrutura Organizacional da Governança de Dados

Atualmente, a governança de dados do CESB é pouco formalizada, concentrando-se em poucos analistas que acumulam grande responsabilidade operacional. A diretoria atua como instância final de decisão sobre o uso e compartilhamento das informações, mas sem processos documentados ou comitês institucionais. Usuários de negócio (consultores e produtores) têm acesso filtrado, restrito a informações de seus projetos ou áreas de interesse.

Embora existam práticas manuais de controle e filtragem, ainda não há papéis formalizados como Chief Data Officer ou Comitê de Governança, o que gera lacunas importantes: ausência de processos claros de concessão e revisão de acessos, concentração de responsabilidades em poucos indivíduos e fragilidade em auditoria, rastreabilidade e conformidade com a LGPD.  

Para maior clareza, a tabela abaixo apresenta os papéis identificados no cenário atual, complementados por funções recomendadas para uma estrutura mais robusta:

| Papel                      | Responsabilidade Principal                                                                                  | Área/Unidade Recomendada                           |
| -------------------------- | ----------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| **Data Owner (Diretoria)** | Aprovar acessos e tomar decisões estratégicas sobre uso e exposição dos dados. Define regras de compartilhamento. | Diretoria do CESB                                  |
| **Data Steward (Analistas)** | Manipulação, filtragem e validação inicial dos dados. Consolidação de bases, aplicação de validações e comunicação com stakeholders técnicos. | Analistas técnicos responsáveis por dados          |
| **Usuários de Negócio**    | Consumo de relatórios e dashboards. Fornecem feedback sobre dados utilizados em seus projetos.               | Consultores e produtores                           |
| **Data Custodian**         | Responsável pela infraestrutura, segurança, backups e acessos do Data Warehouse.                            | Equipe de Tecnologia da Informação (TI)            |
| **Qualidade de Dados**     | Define métricas de qualidade, monitora inconsistências e propõe correções.                                   | Data Stewards em conjunto com áreas de negócio     |
| **Segurança e Compliance** | Garante conformidade com LGPD, auditoria e gestão de acessos.                                               | Jurídico e TI/Segurança da Informação              |

**Lacunas e Riscos:**
- Ausência de papéis formalizados como Chief Data Officer ou Comitê de Governança.
- Falta de processos documentados para aprovação e revisão de acessos.
- Dependência excessiva de dois analistas, gerando risco operacional.
- Falta de métricas sistemáticas de qualidade de dados.

**Proposta de Evolução Estrutural:**
1. Formalizar os papéis já existentes (Data Owners e Data Stewards) e instituir oficialmente Data Custodians.
2. Criar um Comitê de Governança de Dados com representantes da diretoria, equipe técnica e patrocinadores para aprovar políticas, priorizar iniciativas e monitorar métricas de qualidade.
3. Documentar fluxos de aprovação de acessos, definição de responsabilidades e planos de escalonamento em casos de inconsistência ou falha.  

Com essa estrutura, o CESB poderá aumentar a transparência, reduzir riscos legais e técnicos e consolidar a visão dos dados como ativo estratégico da organização.


#### 1.3.2 Atributos de Qualidade dos Dados

Como descrito no tópico 1.3, o CESB não possui em sua rotina organizacional alguma métrica de averiguação da qualidade dos dados, fazendo com que a governança de dados atual seja bem manual e de difícil mensuração. Dado esse contexto, neste projeto temos como um dos objetivos construir uma governança de dados mais definida e madura, por meio de atributos específicos essa governança estabelece formas de mensuração e cria indicadores de desempenho. Esses atributos não só garantem a confiabilidade das análises, mas também orientam ações corretivas diante de falhas.  

Entre os atributos mais comuns estão a **acurácia, completude, atualidade, consistência e unicidade**. Na prática, cada um deles pode ser avaliado a partir de métricas objetivas: a acurácia pode ser aferida comparando amostras de dados com registros de origem; a completude pode ser medida pelo percentual de campos obrigatórios devidamente preenchidos; a atualidade, pela proporção de registros atualizados dentro do período definido; a consistência, pela ausência de conflitos entre sistemas; e a unicidade, pela detecção de duplicidades.  

Um exemplo de estrutura de acompanhamento pode ser sintetizado na tabela abaixo:  

| Atributo      | Forma de Mensuração                                     | Meta Mínima de Aceitabilidade |
|---------------|--------------------------------------------------------|-------------------------------|
| **Acurácia**  | Comparação amostral com registros de origem oficiais   | ≥ 95% de registros corretos   |
| **Completude**| Percentual de campos obrigatórios preenchidos          | ≥ 95%                         |
| **Atualidade**| Percentual de dados atualizados em até 30 dias         | ≥ 90%                         |
| **Consistência**| Proporção de registros sem conflito entre sistemas   | ≥ 98%                         |
| **Unicidade** | Taxa de duplicidade em entidades principais            | ≤ 3%                          |

A partir dessas medições, podem-se derivar **KPIs de qualidade** como a “Taxa de Duplicidade de Produtores” ou a “Completude de Dados de Safra”, que funcionam como termômetros para a confiabilidade da base de dados.  

Em casos de desvios, as ações corretivas recomendadas incluem rotinas periódicas de *data cleansing*, uso de ferramentas automatizadas de monitoramento e a atribuição de responsáveis (data stewards) por cada domínio de dados. Embora nenhuma dessas práticas esteja presente hoje no parceiro, elas representam o norte esperado para evoluir de um cenário reativo para um modelo de governança mais sólido e sustentável.


#### 1.3.3 Gestão de Metadados e Catálogo de Dados

O parceiro atualmente não possui um catálogo de dados formalizado nem metadados estruturados, o que dificulta a rastreabilidade, a padronização e a reutilização das informações. Idealmente, todos os dados do DW, dashboards e fontes de origem deveriam ser organizados e documentados seguindo boas práticas de governança, garantindo **transparência, consistência e controle sobre o uso das informações**.

A estratégia recomendada inclui a utilização de uma **ferramenta de Data Catalog** ou repositório estruturado (ex.: wiki corporativa, GitHub, SharePoint) para registrar metadados obrigatórios e permitir versionamento. A ausência dessa ferramenta no parceiro é compensada aqui com um modelo conceitual que serviria de referência para formalização futura.

#### Metadados obrigatórios

Para cada tabela de fato, dimensão ou medida, os metadados devem incluir:

* **Nome:** identificador único do objeto de dados.
* **Definição:** descrição clara do significado e propósito.
* **Fonte:** sistema ou repositório de origem dos dados.
* **Periodicidade:** frequência de atualização (diária, semanal, mensal, em tempo real).
* **Sensibilidade:** classificação de confidencialidade (público, interno, restrito, sensível).
* **Responsável:** área ou função encarregada da manutenção e qualidade.
* **Última Atualização:** registro da última modificação do metadado.
* **Versão:** controle histórico das alterações, permitindo rastreabilidade.

#### Procedimentos recomendados para atualização e versionamento

Embora o parceiro **não execute essas práticas**, o modelo ideal sugere:

1. **Atualização contínua** sempre que houver alterações estruturais ou lógicas nas tabelas, dimensões ou medidas.
2. **Fluxo de aprovação**: proposta de alteração → validação pelo Data Steward → atualização no catálogo.
3. **Versionamento incremental**, garantindo histórico completo de mudanças.
4. **Auditorias periódicas** para revisar completude, consistência e conformidade dos metadados.

#### Exemplo de tabela de metadados (modelo de referência)

| Nome da Tabela | Definição                                              | Fonte             | Periodicidade | Sensibilidade | Responsável     | Última Atualização | Versão |
| -------------- | ------------------------------------------------------ | ----------------- | ------------- | ------------- | --------------- | ------------------ | ------ |
| Fato\_Pedidos  | Registro de todos os pedidos, com valor, data e status | Sistema de Vendas | Diário        | Restrito      | Área Comercial  | 15/08/2025         | 1.0    |
| Dim\_Produto   | Catálogo de produtos disponíveis                       | ERP Produtos      | Semanal       | Público       | Área de Produto | 12/08/2025         | 1.0    |
| Med\_Receita   | Soma da receita líquida por período                    | DW Financeiro     | Diário        | Sensível      | Área Financeira | 15/08/2025         | 1.0    |

Este modelo serve como referência para o parceiro, mostrando **como organizar e padronizar metadados** de forma que seja possível rastrear, auditar e reutilizar informações de maneira consistente, mesmo que atualmente tais práticas não estejam implementadas.


#### 1.3.4 Classificação de Dados e Proteção

Como descrito no tópico 1.3, o CESB não possui em sua rotina organizacional alguma diretriz clara e definida de classificação dos dados e a proteção deles, fazendo com que a governança de dados seja manual e com pontos críticos de falha de segurança. Nesse sentido, este projeto tem como objetivo criar um plano estruturado para identificar, classificar e tratar informações conforme seu grau de criticidade. Esse plano é fundamental para garantir conformidade com normas como a **LGPD**, além de assegurar transparência e confiança no uso dos dados. A seguir, apresentamos uma proposta que organiza a classificação das informações, define exemplos de aplicação e descreve os controles técnicos e organizacionais associados.

## Categorias de Dados

Os dados devem ser classificados em quatro categorias principais, cada uma representando um nível de criticidade e de necessidade de proteção:

| Categoria        | Definição                                                                                                | Exemplos                                                                                         |
| ---------------- | -------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| **Público**      | Dados que podem ser livremente divulgados, sem risco à organização.                                      | Resultados agregados de safra, relatórios públicos, materiais institucionais.                    |
| **Interno**      | Informações de uso exclusivo da equipe, sem impacto legal caso divulgadas.                               | Procedimentos internos, atas de reuniões operacionais, relatórios intermediários.                |
| **Confidencial** | Dados cujo acesso é restrito a grupos específicos e que podem gerar impacto estratégico ou financeiro.   | Informações de patrocinadores, contratos, condições comerciais.                                  |
| **Sensível**     | Dados que envolvem informações pessoais identificáveis e que exigem tratamento rigoroso conforme a LGPD. | Nome, CPF, e-mail de produtores, informações de saúde, geolocalização vinculada a pessoa física. |

## Critérios de Classificação

A classificação deve observar três critérios básicos:

1. **Risco de exposição:** Qual o impacto caso o dado seja divulgado?
2. **Obrigação legal:** O dado está sujeito à LGPD ou outra regulamentação?
3. **Valor estratégico:** O dado gera vantagem competitiva ou envolve segredo de negócio?

Por exemplo, um relatório de safra agregado se enquadra como **público**, enquanto um banco com informações de produtores contendo CPF e área de produção deve ser classificado como **sensível**.

## Controles Técnicos e Organizacionais

Cada categoria demanda controles proporcionais ao seu risco. O quadro abaixo ilustra como isso pode ser implementado:

| Categoria        | Controles Técnicos                                                            | Controles Organizacionais                                                           |
| ---------------- | ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| **Público**      | Armazenamento aberto, permissões sem restrição.                               | Aprovação prévia antes da publicação.                                               |
| **Interno**      | Acesso restrito a usuários autenticados.                                      | Perfis de acesso definidos por função.                                              |
| **Confidencial** | Senhas fortes, autenticação multifator, segmentação de rede.                  | Acordos de confidencialidade, registro de quem acessa.                              |
| **Sensível**     | Criptografia em trânsito e repouso, mascaramento de dados, logs de auditoria. | Registro de consentimento, políticas de minimização de uso, treinamentos contínuos. |

## Registro de Consentimento e Rastreabilidade

Para dados classificados como **sensíveis**, é essencial garantir que os titulares tenham dado consentimento explícito e informado. Esse processo deve incluir:

* **Coleta de consentimento digital:** Formulários ou termos de aceite, armazenados em repositório seguro.
* **Rastreabilidade:** Cada operação com dados sensíveis deve gerar um log contendo *quem acessou, quando e para qual finalidade*.
* **Gestão de direitos dos titulares:** Possibilidade de exclusão, atualização ou portabilidade, conforme previsto na LGPD.

Assim, cria-se um ciclo de governança que não apenas protege os dados, mas também fortalece a confiança com os usuários e parceiros.


#### 1.3.5 Segurança e Acesso aos Dados

A definição de políticas de acesso, autenticação e proteção da informação é essencial para garantir que os dados sejam utilizados de forma segura, preservando sua integridade e confidencialidade. Como descrito no tópico 1.3, o CESB não dispõe atualmente de diretrizes claras para classificação e proteção de dados, o que expõe a organização a riscos de falhas de segurança e acessos indevidos. Nesse sentido, este projeto propõe estruturar políticas que estabeleçam quem pode acessar, em quais condições e de que forma, além de assegurar a rastreabilidade das operações realizadas.

Um dos elementos fundamentais é a criação de **perfis de acesso** diferenciados. Em uma boa prática, esses perfis podem ser organizados em níveis como: **Leitura** (acesso somente para consulta), **Gravação** (inserção e atualização de dados), e **Administração** (gestão de permissões, configurações e auditorias). Na prática atual do parceiro, no entanto, os acessos ainda se concentram em duas pessoas principais (Lorena e João), sem granularidade clara de permissões e com compartilhamento manual de informações.

Outro ponto relevante está na **segregação por camadas**, que garante que os dados sejam tratados de forma progressiva, evitando exposição de informações brutas a todos os usuários. O cenário ideal é que os dados passem por ambientes distintos — *staging* (dados brutos), *trusted* (dados validados e consolidados) e *analytics* (dados preparados para análises e relatórios). No parceiro, essa divisão não está formalizada, o que pode gerar riscos de inconsistência e manipulação de dados fora do fluxo adequado.


#### 1.3.6 Ciclo de Vida dos Dados

O ciclo de vida dos dados no projeto contempla todas as etapas, desde a ingestão de informações oriundas das fontes externas até o seu descarte seguro e controlado. Como descrito no tópico 1.3, o CESB não possui em sua rotina organizacional diretrizes claras e definidas de classificação e proteção dos dados, o que torna a governança atual manual e sujeita a pontos críticos de falha de segurança. Nesse sentido, este projeto tem como objetivo criar um plano estruturado para fortalecer esse fluxo, garantindo que os dados sejam tratados de maneira consistente, auditável e em conformidade com boas práticas de governança e com a LGPD.

A jornada inicia-se na **ingestão**, momento em que dados de parceiros, sistemas internos e bases abertas são coletados. Em seguida, os dados passam pela **camada de staging**, onde são armazenados temporariamente e submetidos a rotinas iniciais de padronização. Após validações e tratamentos, são movidos para a camada **trusted**, que concentra dados já verificados e prontos para análises estruturadas. A camada **analytics** reúne dados transformados e enriquecidos, disponibilizados em dashboards, relatórios e modelos preditivos.

O ciclo se completa com as etapas de **retenção, arquivamento e descarte**, que seguem políticas de tempo definidas por categoria de dado. Paralelamente, mecanismos de **auditoria, versionamento e rastreabilidade** garantem a integridade das informações e permitem compreender a origem e o histórico de transformações de cada dado.

A tabela a seguir resume o ciclo e os prazos de retenção:

| Etapa do Ciclo   | Descrição                                                         | Prazos de Retenção                          | Controles de Governança                                 |
| ---------------- | ----------------------------------------------------------------- | ------------------------------------------- | ------------------------------------------------------- |
| **Ingestão**     | Coleta de dados de parceiros, sistemas internos e bases públicas. | Imediato                                    | Registro de origem e consentimento, logs de ingestão.   |
| **Staging**      | Armazenamento temporário para limpeza e padronização inicial.     | Até 30 dias                                 | Exclusão automática após expiração do prazo.            |
| **Trusted**      | Dados validados e consolidados, prontos para consumo.             | Até 5 anos (dados internos e operacionais). | Versionamento, auditoria de alterações.                 |
| **Analytics**    | Dados transformados para análises e relatórios.                   | Até 3 anos (ou conforme necessidade legal). | Rastreabilidade das transformações e cruzamentos.       |
| **Arquivamento** | Dados inativos preservados para fins legais ou históricos.        | Até 10 anos (somente se exigido por lei).   | Criptografia em repouso, acesso restrito.               |
| **Descarte**     | Eliminação definitiva de dados após expiração do prazo.           | Imediato ao fim da retenção.                | Procedimentos de deleção segura e registro da operação. |

Além disso, o reuso dos dados é permitido somente dentro de limites definidos, respeitando a categoria atribuída no plano de classificação (público, interno, confidencial ou sensível). Cada movimentação ou transformação é registrada, garantindo **rastreabilidade entre a fonte original e o Data Warehouse (DW)**.

Com essa abordagem, o projeto assegura não apenas eficiência no uso dos dados, mas também conformidade regulatória, minimização de riscos e suporte à tomada de decisão baseada em informações confiáveis.


#### 1.3.7 Avaliação de Maturidade em Governança

A avaliação da maturidade da governança de dados no parceiro foi conduzida a partir do modelo de referência **DAMA-DMBOK**, que fornece um arcabouço abrangente para práticas de gestão de dados. O diagnóstico considerou três dimensões principais: **critérios técnicos, organizacionais e culturais**, permitindo compreender de forma holística o estágio atual e os caminhos possíveis para evolução.

### Diagnóstico Inicial

No aspecto **técnico**, identificou-se que há iniciativas pontuais de controle de qualidade de dados, mas não existe uma padronização clara para metadados, catalogação ou versionamento. A infraestrutura de armazenamento está consolidada, porém carece de práticas mais avançadas de automação de governança, como políticas de retenção automatizadas ou alertas inteligentes.

Do ponto de vista **organizacional**, há áreas que utilizam dados de forma estratégica, mas a ausência de papéis formais — como *data stewards* e *data owners* — compromete a consistência na tomada de decisão. A governança ocorre de maneira descentralizada e, em muitos casos, depende do esforço individual das equipes.

Já na dimensão **cultural**, observa-se resistência em adotar novos processos de catalogação e classificação. O uso de dados é visto como um recurso operacional, mas ainda não como um ativo estratégico da organização. A educação e conscientização sobre boas práticas de governança são limitadas.

A tabela a seguir sintetiza o diagnóstico:

| Dimensão           | Situação Atual                                                                             | Lacunas / Riscos                                           | Oportunidades                                                                      |
| ------------------ | ------------------------------------------------------------------------------------------ | ---------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| **Técnica**        | Processos de qualidade incipientes, ausência de catalogação robusta, versionamento manual. | Risco de inconsistência e retrabalho; falhas de auditoria. | Implementar catálogo de dados, versionamento automatizado e políticas de retenção. |
| **Organizacional** | Estrutura descentralizada; ausência de papéis formais de governança.                       | Decisões fragmentadas; baixa responsabilidade definida.    | Criar comitê de governança e nomear *data stewards*.                               |
| **Cultural**       | Baixa adesão a práticas de governança; percepção de dados como recurso secundário.         | Resistência a mudanças; baixa valorização estratégica.     | Promover treinamentos e comunicação sobre importância da governança.               |

### Plano de Ação para Evolução da Maturidade

Com base nas lacunas identificadas, o plano de ação foi estruturado em **curto, médio e longo prazo**.

* **Curto Prazo (0–6 meses):**

  * Instituir papéis de governança (ex.: *data stewards* e *data owners*).
  * Definir e publicar uma política mínima de classificação e uso de dados.
  * Iniciar treinamentos de conscientização em LGPD e boas práticas de dados.

* **Médio Prazo (6–12 meses):**

  * Implementar um catálogo de dados com rastreabilidade entre sistemas e fontes.
  * Automatizar controles de versionamento e auditoria.
  * Criar um comitê de governança multidisciplinar para alinhar práticas entre áreas.

* **Longo Prazo (12–24 meses):**

  * Evoluir para um modelo de governança centralizado com métricas de maturidade.
  * Estabelecer indicadores de qualidade de dados e monitoramento contínuo.
  * Consolidar uma cultura organizacional que valorize dados como ativo estratégico.


Atualmente, a maturidade da governança de dados no parceiro pode ser considerada **nível inicial/intermediário**, com práticas fragmentadas e não padronizadas. O plano de evolução proposto visa alinhar aspectos técnicos, organizacionais e culturais, promovendo uma transição gradual até um modelo sustentável de governança. A implementação dessas medidas permitirá reduzir riscos, melhorar a consistência das informações e transformar os dados em um ativo estratégico para a tomada de decisão.

## 2. Requisitos Funcionais (RFs)

&emsp;Requisitos funcionais são especificações que descrevem o que um sistema, produto ou serviço deve fazer para atender às necessidades dos usuários ou objetivos do projeto. Eles definem as funções, comportamentos e serviços que o sistema deve oferecer, geralmente expressos como ações ou respostas a determinadas entradas.

&emsp;Por exemplo, “o sistema deve permitir que o usuário faça login com e-mail e senha” é um requisito funcional.
Eles focam no ***o que*** precisa ser feito, e não no ***como*** será implementado, sendo fundamentais para guiar o desenvolvimento e servir como base para testes e validação.

&emsp;Neste contexto, o conjunto de requisitos funcionais descritos a seguir tem como objetivo estabelecer de forma clara e rastreável, as funcionalidades necessárias para que o projeto cumpra sua finalidade principal: tratar e organizar dados já existentes de produção e manejo agrícola, transformando-os em informações estratégicas.

&emsp;Esses requisitos foram elaborados considerando o contexto e as necessidades reais dos diferentes perfis de usuários do CESB, garantindo que os dados brutos sejam processados, filtrados e estruturados de modo a permitir análises consistentes e visualizações claras em gráficos e painéis.

&emsp;Com isso, busca-se viabilizar a geração de insights relevantes, principalmente relacionado ao tema de ´Tecnologias e Colheita Custo´ destinado à nossa equipe, permitindo ao CESB e seus colaboradores compreender padrões, identificar oportunidades de melhoria e apoiar a tomada de decisão com base em evidências sólidas extraídas dos dados tratados.

### Requisitos Funcionais:

| Código   | Descrição (User Story)                                                                                                                                                             | Teste de Usuário (Critérios de Aceitação)                                                                                 |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| **RF01** | Como usuário do CESB, quero **filtrar dados por safra, estado (UF) e cidade** para analisar custos e produtividade em diferentes recortes.                                         | Aplicar filtros de safra/UF/cidade e verificar se os dados exibidos correspondem apenas ao recorte selecionado.           |
| **RF02** | Como gestor, quero **visualizar o custo médio por região** para identificar quais regiões apresentam maiores e menores custos.                                                     | Conferir se o dashboard apresenta custo médio por região corretamente agregado, permitindo comparação entre regiões.      |
| **RF03** | Como analista, quero **acompanhar a evolução do custo médio de colheita por safra** para identificar tendências e variações ao longo dos anos.                                     | Selecionar múltiplas safras e validar se o gráfico de linha exibe corretamente a evolução histórica de custos.            |
| **RF04** | Como diretoria, quero **acessar o KPI de custo médio (R\$/ha) com filtros aplicados** para obter um número-síntese imediato.                                                       | Aplicar filtros e validar se o KPI apresenta o valor agregado de custo médio condizente com o recorte.                    |
| **RF05** | Como diretoria, quero **acessar o KPI de produtividade média (sc/ha) com filtros aplicados** para aferir resultados médios.                                                        | Aplicar filtros e validar se o KPI de produtividade apresenta o valor correto conforme o recorte selecionado.             |
| **RF06** | Como coordenador técnico, quero **rankear pulverizadores por velocidade média e número de registros** para avaliar práticas operacionais e uso de equipamentos.                    | Executar ranking e confirmar se a ordenação respeita velocidade média e contagem de registros sem inconsistências.        |
| **RF07** | Como usuário, quero **navegar em drill-down de Região → UF → Cidade → Produtor/Gleba** para análises mais granulares.                                                              | Expandir níveis de drill-down e validar se os dados detalhados correspondem ao nível hierárquico escolhido.               |
| **RF08** | Como analista, quero **exportar visões e relatórios filtrados (CSV, XLSX, PDF)** para compartilhar com parceiros.                                                                  | Aplicar filtro, exportar relatório e validar se os dados exportados correspondem exatamente à visualização filtrada.      |
| **RF09** | Como gestor, quero **visualizar indicadores de qualidade dos dados** (data da última carga e número de amostras) para garantir confiança nas análises.                             | Conferir se os metadados de atualização e volume de registros são exibidos corretamente e atualizados em cada carga.      |
| **RF10** | Como coordenador, quero **comparar regiões exibindo diferenças absolutas e percentuais de custos e produtividade** para apoiar priorização de ações.                               | Selecionar duas ou mais regiões e validar se a comparação mostra valores absolutos e percentuais corretamente calculados. |
| **RF11** | Como time técnico, quero **garantir regras de cálculo consistentes** (ex.: custo médio ponderado por área, produtividade ponderada) para manter reprodutibilidade dos indicadores. | Calcular manualmente amostras e validar se os valores apresentados no dashboard correspondem às fórmulas definidas.       |
| **RF12** | Como gestor, quero **salvar e reutilizar visões (bookmarks) com filtros pré-configurados** (ex.: “Sul 2023”) para acelerar análises recorrentes.                                   | Criar, salvar e reabrir bookmark validando se os filtros e visões reaparecem corretamente.                                |

&emsp;Ao priorizar consultas, filtros, cruzamentos e visualizações estratégicas, o sistema resultante não apenas organiza os dados, mas os transforma em informações de alto valor analítico. Dessa forma, possibilita a geração de relatórios consistentes, a identificação de padrões relevantes e o apoio à tomada de decisão fundamentada, garantindo que o CESB e seus colaboradores tenham uma visão clara e confiável para orientar melhorias nas práticas agrícolas.

## 3. Requisitos Não Funcionais (RNFs)

Nesta seção são apresentados os Requisitos Não Funcionais definidos para o projeto, com base nas necessidades identificadas junto ao **Comitê Estratégico Soja Brasil (CESB)**. Nesse contexto, cada requisito foi estruturado no formato *User Story*, mapeado aos atributos de qualidade do modelo **ISO/IEC 25010** e acompanhado de critérios objetivos de teste, de forma a garantir que o sistema atenda não apenas às funcionalidades previstas, mas também a níveis adequados de desempenho, segurança, confiabilidade, usabilidade e precisão.  

| Código | Descrição (User Story) | Atributo ISO 25010 | Teste de Usuário |
|--------|------------------------|--------------------|------------------|
| **RNF01** | Como analista de dados do CESB, eu quero que o processamento de sanitização e carregamento dos dados no Power BI seja concluído em até 60 segundos para bases de até 80 mil registros, para garantir que as análises sejam geradas de forma ágil. | Desempenho / Eficiência | **Pré-condição:** Base de dados com até 100 mil registros disponível no ambiente de teste. **Procedimento:** Executar o ETL e medir o tempo de processamento. **Resultado esperado:** Tempo total ≤ 60 segundos. **Pós-condição:** Dados tratados disponíveis para visualização. |
| **RNF02** | Como coordenador técnico, eu quero que a atualização automática dos dashboards no Power BI ocorra em até 30 segundos após a importação de uma nova planilha para análise, para que as informações estejam imediatamente atualizadas para parceiros e consultores. | Desempenho / Confiabilidade | **Pré-condição:** Planilha atualizada disponível para importação. **Procedimento:** Importar a planilha no sistema e medir o tempo até a atualização completa dos dashboards. **Resultado esperado:** Dashboards atualizados em ≤ 30 segundos após a importação. **Pós-condição:** Dashboards sincronizados e prontos para consulta. |
| **RNF03** | Como responsável pela qualidade dos dados, eu quero que o processo de ETL realize a padronização automática de nomes de colunas, formatos numéricos e unidades de medida durante a importação da planilha, com taxa mínima de acerto de 95%, para garantir consistência na análise dos dados no Power BI. | Confiabilidade / Precisão | **Pré-condição:** Planilha de entrada contendo variações nos nomes de colunas, formatos numéricos e unidades de medida. **Procedimento:** Executar a carga de dados via ETL e comparar o resultado com o padrão definido no dicionário de dados. **Resultado esperado:** ≥ 95% de conformidade com o padrão estabelecido. **Pós-condição:** Dados padronizados e prontos para visualização. |
| **RNF04** | Como usuário final, eu quero que os dashboards do Power BI sejam intuitivos e responsivos para que eu possa acessar as informações com clareza em dispositivos desktop e mobile. | Usabilidade | **Pré-condição:** Dashboard publicado no Power BI Service. **Procedimento:** Acessar o dashboard via desktop e mobile. **Resultado esperado:** Layout adaptado ao dispositivo, elementos legíveis e interação fluida. **Pós-condição:** Usuário consegue navegar sem dificuldades técnicas ou visuais. |
| **RNF05** | Como responsável pela segurança da informação, eu quero que todos os dados pessoais sejam anonimizados antes da visualização, para que se cumpra a LGPD e se evite exposição de informações sensíveis. | Segurança | **Pré-condição:** Base de dados contendo informações pessoais. **Procedimento:** Executar o processo de ETL e verificar se campos sensíveis foram substituídos por identificadores anônimos. **Resultado esperado:** Nenhum dado pessoal legível presente nas visualizações. **Pós-condição:** Dados visíveis em conformidade com a LGPD. |

A consolidação dos RNFs acima permite estabelecer parâmetros mensuráveis para aspectos não funcionais críticos ao sucesso do projeto.  
Com isso, o desenvolvimento e os testes podem ser direcionados para garantir que o sistema entregue **alta performance, confiabilidade, segurança e boa experiência de uso**, assegurando que as soluções técnicas estejam alinhadas aos objetivos estratégicos do CESB.


## 4. Testes de Usuário e Critérios de Aceitação

Nesta seção, cada requisito funcional (RF) e não funcional (RNF) do projeto em parceria com o Comitê Estratégico Soja Brasil (CESB) é vinculado a um teste de usuário estruturado. A abordagem adotada segue boas práticas de engenharia de software e padrões ISO 25010, permitindo validar de forma objetiva e mensurável se os requisitos foram corretamente implementados. Cada teste segue um formato padronizado com pré-condição, procedimento de teste, resultado esperado e pós-condição, assegurando rastreabilidade, reprodutibilidade e clareza na avaliação do sistema.

As tabelas a seguir detalham cada requisito, contextualizando seu objetivo, importância estratégica e impacto esperado. Antes de cada tabela, é apresentada uma explicação do propósito do requisito; após a tabela, há uma síntese do efeito esperado sobre os processos do CESB, usuários e análise de dados.

### Requisitos Não Funcionais (RNFs):

**RNF01 – Desempenho do ETL**
O processamento eficiente dos dados é crítico para que as análises estejam disponíveis em tempo hábil. Este requisito visa garantir que o carregamento e a sanitização de dados ocorra em até 60 segundos para bases de até 80 mil registros, assegurando agilidade na disponibilização das informações.

| Atributo ISO 25010      | Pré-condição                                       | Procedimento de Teste                           | Resultado Esperado        | Pós-condição                                 |
| ----------------------- | -------------------------------------------------- | ----------------------------------------------- | ------------------------- | -------------------------------------------- |
| Desempenho / Eficiência | Base de dados com até 100 mil registros disponível | Executar o ETL e medir o tempo de processamento | Tempo total ≤ 60 segundos | Dados tratados disponíveis para visualização |

A validação deste requisito garante que o sistema possa atender às necessidades de usuários do CESB de forma ágil, permitindo análises quase em tempo real, fundamentais para decisões estratégicas.


**RNF02 – Atualização de Dashboards**
A atualização rápida dos dashboards é essencial para que parceiros e consultores tenham acesso imediato às informações mais recentes. Este requisito assegura que novas planilhas importadas atualizem os dashboards em até 30 segundos.

| Atributo ISO 25010          | Pré-condição                                   | Procedimento de Teste                                       | Resultado Esperado                      | Pós-condição                                     |
| --------------------------- | ---------------------------------------------- | ----------------------------------------------------------- | --------------------------------------- | ------------------------------------------------ |
| Desempenho / Confiabilidade | Planilha atualizada disponível para importação | Importar a planilha e medir o tempo de atualização completa | Dashboards atualizados em ≤ 30 segundos | Dashboards sincronizados e prontos para consulta |

Cumprir este requisito garante que os indicadores estratégicos estejam sempre atualizados, fortalecendo a confiabilidade dos dados para decisões do CESB.


**RNF03 – Padronização de Dados**
Para assegurar consistência nas análises, o processo de ETL deve padronizar nomes de colunas, formatos numéricos e unidades de medida com taxa mínima de acerto de 95%.

| Atributo ISO 25010        | Pré-condição                                                                          | Procedimento de Teste                                                          | Resultado Esperado    | Pós-condição                                   |
| ------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | --------------------- | ---------------------------------------------- |
| Confiabilidade / Precisão | Planilha de entrada com variações nos nomes de colunas, formatos numéricos e unidades | Executar ETL e comparar resultado com o padrão definido no dicionário de dados | ≥ 95% de conformidade | Dados padronizados e prontos para visualização |

A execução correta deste requisito garante que todas as análises subsequentes sejam baseadas em dados consistentes e confiáveis, minimizando erros de interpretação.


**RNF04 – Usabilidade de Dashboards**
A interação intuitiva e responsiva com os dashboards garante que usuários possam acessar informações em diferentes dispositivos, facilitando a tomada de decisão e a difusão de conhecimento técnico.

| Atributo ISO 25010 | Pré-condição                            | Procedimento de Teste                    | Resultado Esperado                                     | Pós-condição                              |
| ------------------ | --------------------------------------- | ---------------------------------------- | ------------------------------------------------------ | ----------------------------------------- |
| Usabilidade        | Dashboard publicado no Power BI Service | Acessar o dashboard via desktop e mobile | Layout adaptado, elementos legíveis e interação fluida | Usuário consegue navegar sem dificuldades |

Este requisito reforça a acessibilidade e eficiência do sistema, ampliando o alcance das análises do CESB a diferentes perfis de usuários.


**RNF05 – Segurança e LGPD**
A proteção de dados pessoais é fundamental para garantir conformidade legal e ética. Este requisito assegura que dados sensíveis sejam anonimizados antes da visualização.

| Atributo ISO 25010 | Pré-condição                                | Procedimento de Teste                                                                        | Resultado Esperado                   | Pós-condição                              |
| ------------------ | ------------------------------------------- | -------------------------------------------------------------------------------------------- | ------------------------------------ | ----------------------------------------- |
| Segurança          | Base de dados contendo informações pessoais | Executar ETL e verificar se campos sensíveis foram substituídos por identificadores anônimos | Nenhum dado pessoal legível presente | Dados visíveis em conformidade com a LGPD |

O cumprimento deste requisito protege a privacidade dos participantes do desafio e mantém a integridade institucional do CESB.


### Requisitos Funcionais (RFs)

Cada requisito funcional reflete uma capacidade essencial do sistema, garantindo que dados de produção e manejo agrícola sejam estruturados, tratados e visualizados de forma a gerar insights estratégicos para o CESB.

**RF01 – Registro e Organização de Dados de Produtores**

| Pré-condição                                      | Procedimento de Teste                                              | Resultado Esperado                       | Pós-condição                      |
| ------------------------------------------------- | ------------------------------------------------------------------ | ---------------------------------------- | --------------------------------- |
| Dados de produtores disponíveis no banco de dados | Selecionar registros brutos e estruturá-los no formato padronizado | Dados organizados e prontos para análise | Base de dados limpa e estruturada |

A correta execução deste requisito permite análises confiáveis sobre a produtividade de diferentes áreas e produtores, servindo como base para relatórios estratégicos.


**RF02 – Tratamento de Dados de Aplicações de Defensivos**

| Pré-condição                                    | Procedimento de Teste                              | Resultado Esperado                              | Pós-condição                                                    |
| ----------------------------------------------- | -------------------------------------------------- | ----------------------------------------------- | --------------------------------------------------------------- |
| Dados de aplicações de agroquímicos armazenados | Processar e filtrar registros por região e período | Relatório consolidado de uso por área e período | Dados tratados e prontos para cruzamento com outros indicadores |

Este requisito possibilita identificar padrões de uso e conformidade com boas práticas agrícolas, apoiando auditorias e recomendações técnicas.


**RF03 – Visualização de Produtos de Tratamento de Sementes**
A análise de produtos utilizados no tratamento de sementes é fundamental para avaliar práticas de manejo pré-plantio. Este requisito garante que os registros de sementes sejam filtrados e organizados de forma a fornecer informações precisas sobre tipos de produto, doses e datas de aplicação, possibilitando análises detalhadas para auditores e consultores.

| Pré-condição                                    | Procedimento de Teste                              | Resultado Esperado                   | Pós-condição                                   |
| ----------------------------------------------- | -------------------------------------------------- | ------------------------------------ | ---------------------------------------------- |
| Registros de tratamento de sementes disponíveis | Filtrar registros por tipo de produto, dose e data | Tabela consolidada com uso por gleba | Informações organizadas para análise de manejo |

A execução correta deste requisito permite que os usuários do CESB visualizem padrões de aplicação de produtos de sementes, apoiando decisões sobre práticas agrícolas e recomendações técnicas.


**RF04 – Consulta e Cruzamento de Histórico de Produção**
O cruzamento de dados históricos de produção é essencial para identificar variações de desempenho em diferentes glebas. Este requisito assegura que o sistema permita filtrar e organizar informações por safra e área, facilitando comparações e análises estratégicas.

| Pré-condição                     | Procedimento de Teste                   | Resultado Esperado                       | Pós-condição                           |
| -------------------------------- | --------------------------------------- | ---------------------------------------- | -------------------------------------- |
| Histórico de produção disponível | Filtrar por gleba e organizar por safra | Linha do tempo com práticas e resultados | Dados prontos para análise comparativa |

Ao cumprir este requisito, os gestores e técnicos do CESB podem monitorar tendências e identificar oportunidades de melhoria nas práticas agrícolas, fortalecendo a tomada de decisão baseada em dados históricos.


**RF07 – Análise de Adubação Pré-Semeadura**
A correlação entre adubação pré-semeadura e produtividade é um fator determinante para otimização das práticas agrícolas. Este requisito garante que os dados de adubação sejam tratados e consolidados, permitindo análises detalhadas que relacionem tipos de adubo, quantidades aplicadas e produtividade alcançada.

| Pré-condição                      | Procedimento de Teste                                    | Resultado Esperado                                 | Pós-condição                                              |
| --------------------------------- | -------------------------------------------------------- | -------------------------------------------------- | --------------------------------------------------------- |
| Registros de adubação disponíveis | Tratar dados para identificar tipos, quantidades e datas | Relatório correlacionando adubação e produtividade | Dados consolidados para cruzamento com outros indicadores |

A implementação deste requisito possibilita análises precisas sobre o efeito da adubação na produtividade, oferecendo informações valiosas para produtores, consultores e o CESB na formulação de recomendações técnicas.


A aplicação de testes de usuário estruturados em todos os requisitos do projeto assegura que a implementação atenda aos objetivos estratégicos do CESB e às expectativas dos parceiros acadêmicos. A metodologia adotada fornece uma avaliação rigorosa da qualidade, confiabilidade e eficiência do sistema, permitindo identificar inconsistências ou falhas de forma antecipada.

O uso de pré-condição, procedimento, resultado esperado e pós-condição cria um arcabouço robusto para a validação do sistema, garantindo que todos os dados tratados sejam consistentes, os dashboards sejam responsivos e os relatórios forneçam insights confiáveis. Além disso, esta abordagem fortalece a tomada de decisão baseada em evidências, apoia a difusão de melhores práticas agrícolas e assegura conformidade legal, especialmente no que se refere à LGPD.

Em suma, a combinação de critérios acadêmicos e metodológicos estabelece um padrão de qualidade que conecta teoria e prática, promovendo tanto a validação técnica do sistema quanto a geração de valor para os usuários e para o CESB.


## 5. Tabela de Correlação RF ↔ RNF

&emsp;A seguir, apresentamos a correlação entre Requisitos Funcionais (RF) e Requisitos Não Funcionais (RNF) apresentados nas seções acima. Esta, é fundamental para garantir que as funcionalidades desenvolvidas não apenas atendam ao objetivo principal do sistema, mas também sejam entregues com o nível adequado de desempenho, segurança, confiabilidade, precisão e usabilidade.

&emsp;Essa análise permite identificar quais atributos de qualidade afetam diretamente cada funcionalidade, orientando esforços de implementação e teste para assegurar que os resultados finais sejam consistentes, seguros e eficientes.
Além disso, a rastreabilidade entre RFs e RNFs auxilia no gerenciamento de requisitos, na priorização de melhorias e na validação de que todos os aspectos críticos do projeto estão devidamente contemplados.

&emsp;A tabela abaixo tem como propósito demonstrar, de forma objetiva, como cada requisito funcional está relacionado aos requisitos não funcionais previamente definidos:

### 5.1 Tabela de Correlação

| Requisito Funcional                                                                     | RNF01 (Desempenho ETL) | RNF02 (Atualização Dashboards) | RNF03 (Padronização Dados) | RNF04 (Usabilidade) | RNF05 (Segurança) |
| --------------------------------------------------------------------------------------- | ---------------------- | ------------------------------ | -------------------------- | ------------------- | ----------------- |
| **RF01** Filtrar dados por safra, UF e cidade                                           | X                      | X                              | X                          | X                   |                   |
| **RF02** Visualizar custo médio por região                                              |                        | X                              | X                          | X                   |                   |
| **RF03** Acompanhar evolução do custo médio de colheita por safra                       | X                      | X                              | X                          | X                   |                   |
| **RF04** Acessar KPI de custo médio (R\$/ha)                                            |                        | X                              | X                          | X                   |                   |
| **RF05** Acessar KPI de produtividade média (sc/ha)                                     |                        | X                              | X                          | X                   |                   |
| **RF06** Rankear pulverizadores por velocidade média e número de registros              | X                      | X                              | X                          | X                   |                   |
| **RF07** Drill-down de Região → UF → Cidade → Produtor/Gleba                            |                        | X                              | X                          | X                   |                   |
| **RF08** Exportar visões e relatórios (CSV/XLSX/PDF)                                    |                        | X                              | X                          | X                   | X                  |
| **RF09** Visualizar indicadores de qualidade e frescor dos dados                        | X                      | X                              | X                          | X                   |                   |
| **RF10** Comparar regiões (diferença absoluta e percentual de custos e produtividade)   | X                      | X                              | X                          | X                   |                   |
| **RF11** Garantir regras de cálculo consistentes (ponderações de custo e produtividade) | X                      | X                              | X                          |                     | X                  |
| **RF12** Salvar e reutilizar visões (bookmarks)                                         |                        | X                              |                            | X                   | X                  |


### 5.2 Justificativa da Correlação

&emsp;Embora a tabela de correlação anterior apresente uma visão resumida, é fundamental compreender em detalhe as razões pelas quais cada requisito funcional se relaciona com determinados atributos de qualidade. A seguir, apresentamos as justificativas que explicam o vínculo entre cada RF e os RNFs correspondentes:

#### RF01 – Registro e organização de produtores

* **RNF01 (Desempenho/Eficiência)** – O processo de organizar dados de produtores deve ser rápido para não comprometer a análise, atendendo ao tempo máximo de processamento definido.
* **RNF03 (Confiabilidade/Precisão)** – A padronização automática de colunas, formatos e unidades é essencial para garantir consistência e comparabilidade nas análises.
* **RNF05 (Segurança)** – Por envolver dados pessoais de produtores, é obrigatório anonimizar as informações para cumprir a LGPD.

#### RF02 – Tratamento de registros de defensivos agrícolas

* **RNF01 (Desempenho/Eficiência)** – A filtragem e processamento dos registros precisam ocorrer de forma ágil para permitir análises rápidas por safra e região.
* **RNF03 (Confiabilidade/Precisão)** – A padronização dos dados garante que a identificação de padrões de uso seja confiável, evitando erros de interpretação.

#### RF03 – Visualização de produtos de tratamento de sementes

* **RNF03 (Confiabilidade/Precisão)** – A exatidão nos dados é fundamental para que a visualização represente fielmente as práticas de manejo pré-plantio.
* **RNF04 (Usabilidade)** – A apresentação dos dados deve ser clara e responsiva, permitindo que técnicos acessem as informações facilmente em qualquer dispositivo.

#### RF04 – Consulta e cruzamento do histórico por gleba

* **RNF02 (Desempenho/Confiabilidade)** – As informações devem ser atualizadas rapidamente após a importação de novos dados para garantir consultas sempre atuais.
* **RNF03 (Confiabilidade/Precisão)** – É necessário que os dados históricos sejam padronizados para que a comparação entre safras seja confiável.
* **RNF04 (Usabilidade)** – O layout da visualização deve permitir a navegação intuitiva, facilitando a análise por diferentes filtros.

#### RF05 – Geração de relatórios consolidados de produtividade

* **RNF01 (Desempenho/Eficiência)** – O processamento de grandes volumes de dados para gerar relatórios precisa ser rápido.
* **RNF02 (Desempenho/Confiabilidade)** – Relatórios devem refletir dados atualizados imediatamente após novas importações.
* **RNF03 (Confiabilidade/Precisão)** – Padronização garante que métricas-chave sejam calculadas corretamente.
* **RNF04 (Usabilidade)** – Relatórios precisam ser claros e de fácil leitura, independentemente do dispositivo.

#### RF06 – Acesso a visualizações estratégicas

* **RNF02 (Desempenho/Confiabilidade)** – Painéis devem refletir mudanças nos dados em tempo hábil para apoiar decisões estratégicas.
* **RNF03 (Confiabilidade/Precisão)** – As métricas exibidas precisam estar corretas e padronizadas.
* **RNF04 (Usabilidade)** – Interface deve ser responsiva e intuitiva, favorecendo a análise interativa.

#### RF07 – Análise de adubação pré-semeadura

* **RNF01 (Desempenho/Eficiência)** – Tratamento dos dados de adubação deve ocorrer em tempo adequado para não atrasar correlações com produtividade.
* **RNF03 (Confiabilidade/Precisão)** – Padronização dos registros é essencial para garantir comparabilidade e confiabilidade das conclusões.

&emsp;Essas justificativas reforçam que a integração entre requisitos funcionais e não funcionais não é apenas uma boa prática de engenharia de software, mas um fator determinante para o sucesso do projeto. Elas orientam o desenvolvimento para que cada entrega atenda não apenas ao que o sistema faz, mas também à forma como ele deve se comportar, garantindo resultados consistentes e alinhados aos objetivos estratégicos.

## 6. Referências

COMPANHIA NACIONAL DE ABASTECIMENTO. Dados de produção, área plantada e produtividade da soja no Brasil e nos estados. Disponível em: https://www.conab.gov.br/. Acesso em: 13 ago. 2025.

CROPLIFE BRASIL. CESB revela as melhores práticas e consagra os campeões. Disponível em: https://croplifebrasil.org/cesb-revela-as-melhores-praticas-e-consagra-os-campeoes/. Acesso em: 13 ago. 2025.

CESB – Comitê Estratégico Soja Brasil. Informações institucionais e sobre o Desafio Nacional de Máxima Produtividade da Soja. Disponível em: https://www.cesbrasil.org.br/. Acesso em: 13 ago. 2025.

REVISTA CULTIVAR. CESB anuncia vencedores do Desafio da Soja 2025. Disponível em: https://revistacultivar.com.br/noticias/cesb-anuncia-vencedores-do-desafio-da-soja-2025. Acesso em: 13 ago. 2025.

UNITED STATES DEPARTMENT OF AGRICULTURE. Dados globais de produção de soja. Disponível em: https://www.usda.gov/. Acesso em: 13 ago. 2025.

WIKIPÉDIA. Produção de soja no Brasil. Disponível em: https://pt.wikipedia.org/wiki/Produ%C3%A7%C3%A3o_de_soja_no_Brasil. Acesso em: 13 ago. 2025.

> Chat Utilizado: [ChatGPT](https://chatgpt.com/share/689fd7ac-6a0c-8005-b5c4-94db924e0c4e)
> Chat Utilizado 2: [ChatGPT](https://chatgpt.com/share/689fd727-6ff0-8005-a07d-512add6253fa)
