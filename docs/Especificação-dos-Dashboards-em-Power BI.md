# Especificação dos Dashboards em Power BI

# Sumário

- [1. Visão Geral](#1-visão-geral)
- [2. Descrição dos Dashboards Criados](#2-descrição-dos-dashboards-criados)
    - [2.1. Dashboard: Produtividade Média](#21-dashboard-produtividade-média)
    - [2.2. Dashboard: Solo](#22-dashboard-solo)
- [3. Tabela de Rastreabilidade RF ↔ Dashboards](#3-tabela-de-rastreabilidade-rf--dashboards)
- [4. Medidas DAX Criadas](#4-medidas-dax-criadas)
    - [4.1. Produtividade Média por Região](#41-produtividade-média-por-região)
    - [4.2. Custo Médio de Produção por Hectare](#42-custo-médio-de-produção-por-hectare)
    - [4.3. Valor Médio de Venda por Safra](#43-valor-médio-de-venda-por-safra)
    - [4.4. Percentual de Adoção de Tecnologias](#44-percentual-de-adoção-de-tecnologias)
    - [4.5. Produtividade Média por Tipo de Solo](#45-produtividade-média-por-tipo-de-solo)
    - [4.6. Percentual de Áreas com Correção de Solo/Gessagem](#46-percentual-de-áreas-com-correção-de-sologessagem)
    - [4.7. Produtividade Média por Safra](#47-produtividade-média-por-safra)
    - [4.8. Custo Médio por Região](#48-custo-médio-por-região)
    - [4.9. Percentual de Auditoria Realizada](#49-percentual-de-auditoria-realizada)
    - [4.10. Percentual de Gessagem por Safra](#410-percentual-de-gessagem-por-safra)
- [5. Filtros e Segmentações](#5-filtros-e-segmentações)
    - [5.1. Ano da Safra](#51-ano-da-safra)
    - [5.2. Região Geográfica](#52-região-geográfica)
    - [5.3. Estado e Município](#53-estado-e-município)
    - [5.4. Consultor Técnico](#54-consultor-técnico)
    - [5.5. Tipo de Solo](#55-tipo-de-solo)
    - [5.6. Classificação e Textura do Solo](#56-classificação-e-textura-do-solo)
    - [5.7. Tecnologia Utilizada](#57-tecnologia-utilizada)
    - [5.8. Produto Aplicado (Adubação/Agroquímico)](#58-produto-aplicado-adubaçãoagroquímico)
    - [5.9. Área Cultivada](#59-área-cultivada)
    - [5.10. Auditoria Realizada](#510-auditoria-realizada)

# 1. Visão Geral

Os dashboards desenvolvidos para o CESB têm como objetivo apoiar decisões estratégicas e técnicas da organização, utilizando exclusivamente os dados tratados e estruturados no Data Warehouse dimensional. As soluções implementadas respeitam os princípios da LGPD, assegurando anonimização de dados sensíveis, e foram projetadas para serem responsivas, navegáveis e segmentáveis por filtros relevantes.

Eles respondem diretamente às perguntas-chave do negócio:

- **Quais práticas de manejo estão associadas às maiores produtividades?**  
  Exploradas no dashboard “Solo” por meio da análise da relação entre atributos do solo, correção/gessagem e custos.
- **Qual a variação da produtividade média por região ou consultor?**  
  Atendida pelo dashboard “Produtividade Média” com comparativos regionais, temporais e detalhamento por propriedade/produtor.
- **Como tem evoluído a adoção de determinadas tecnologias nas lavouras?**  
  Representada nas medidas DAX relacionadas à adoção de práticas e tecnologias, cruzando informações de gessagem e auditoria.

Os dashboards estão alinhados às user stories e aos requisitos funcionais descritos no documento *Contextualização e Especificação de Requisitos*, garantindo clareza, utilidade e rastreabilidade.

# 2. Descrição dos Dashboards Criados

## 2.1. Dashboard: Produtividade Média

**Objetivo**  
Comparar produtividade ao longo do tempo e entre regiões, destacando propriedades/produtores e permitindo análise exploratória por filtros (Região/UF, Safra, Cidade/Propriedade, Área Cultivada). Atende especialmente às perguntas de variação por **região/consultor** e evolução temporal de produtividade.

**Visuais e justificativas**  
- **Cartões/KPIs:** Sc/Ha, Kg/Ha – visão executiva.
- **Tabela:** Nome da Propriedade, Área Cultivada, Produtividade Final (kg/ha e sc/ha) – análise granular.
- **Gráfico de barras:** comparação entre regiões/UF – benchmarking regional.
- **Gráfico de linhas:** evolução da produtividade por safra – análise de tendência.

**Medidas DAX utilizadas**  
- ProdutividadeMediaRegiao
- CustoMedioProducao_ha
- ValorMedioVendaSafra
- ProdutividadeMediaPorSafra

**Filtros aplicados**  
- Região/UF
- Safra
- Cidade/Propriedade
- Área Cultivada (Soja)

*Visualização Preview disponível no arquivo `docs/images/CESB_Dash.pdf`*

---

## 2.2. Dashboard: Solo

**Objetivo**  
Analisar atributos do solo, auditoria realizada, custos médios e percentual de gessagem ao longo das safras, destacando a relação entre condições do solo, práticas de correção e custos.

**Visuais e justificativas**  
- **Cartões/KPIs:** Custo Médio, % Gessagem.
- **Gráfico de linhas:** evolução de custo médio e % gessagem por safra.
- **Contagem:** Auditoria Realizada? (SIM/Não) – controle de qualidade.
- **Lista por produtor:** custo de produção individual.

**Medidas DAX utilizadas**  
- PercentualCorrecaoSolo
- CustoMedioProducao_ha
- CustoMedioPorRegiao
- PercentualAuditoriaRealizada
- PercentualGessagemPorSafra

**Filtros aplicados**  
- Região/UF
- Safra
- Classificação do Solo
- Solo
- Textura do Solo
- Tipo de Solo

*Visualização Preview disponível no arquivo `docs/images/CESB_Dash.pdf`*

# 3. Tabela de Rastreabilidade RF ↔ Dashboards

A tabela de rastreabilidade reforça o alinhamento entre os requisitos funcionais e os dashboards desenvolvidos, garantindo que cada visualização esteja diretamente ligada a um objetivo de negócio e a métricas relevantes. Essa relação assegura que os dashboards não apenas apresentem dados, mas também respondam às perguntas-chave definidas no escopo do projeto, mantendo a coerência com o modelo dimensional e oferecendo valor estratégico aos stakeholders.


| RF   | Nome do Relatório        | Tipo Visual Principal                              | Medidas Utilizadas                                                                 |
|------|--------------------------|----------------------------------------------------|-------------------------------------------------------------------------------------|
| RF01 | Produtividade Média       | KPIs + Tabela + Barras + Linhas                    | ProdutividadeMediaRegiao, CustoMedioProducao_ha                                    |
| RF02 | Solo                      | KPIs + Comparativos                                | CustoMedioPorRegiao, PercentualCorrecaoSolo, PercentualGessagemPorSafra            |
| RF03 | Produtividade Média       | Gráfico de Linhas (Evolução por Safra)             | ProdutividadeMediaPorSafra, CustoMedioProducao_ha                                  |
| RF04 | Produtividade Média       | KPI de Custo Médio (R$/ha)                         | CustoMedioProducao_ha                                                              |
| RF05 | Produtividade Média       | KPI de Produtividade Média (sc/ha)                 | ProdutividadeMediaRegiao                                                           |
| RF06 | Operações/Pulverizadores  | Ranking de Barras                                  | VelocidadeMediaPulverizadores, ContagemRegistros                                   |
| RF07 | Drill-down Produtividade  | Hierarquia interativa (Região → UF → Cidade → Produtor) | Todas as medidas de produtividade e custo                                        |
| RF08 | Exportações               | Botões / Ações de Exportação                       | Exportação de visões filtradas (CSV, XLSX, PDF)                                    |
| RF09 | Qualidade dos Dados       | Cartões + Indicadores                              | DataUltimaCarga, NumeroAmostras                                                    |
| RF10 | Comparativos Regionais    | Barras / Tabelas com diferença absoluta e %        | ProdutividadeMediaRegiao, CustoMedioPorRegiao                                      |
| RF11 | Regras de Cálculo         | Medidas derivadas (consistência)                   | Cálculo ponderado de custo e produtividade                                         |
| RF12 | Bookmarks (Visões Salvas) | Bookmarks do Power BI                              | Todas as visões e filtros aplicáveis                                               |



# 4. Medidas DAX Criadas

No contexto do Power BI e do modelo dimensional que estruturamos para o CESB, medidas DAX (Data Analysis Expressions) são cálculos criados dinamicamente para responder perguntas de negócio utilizando as tabelas de fato e dimensões. Diferente de colunas calculadas, as medidas não armazenam valores fisicamente; elas são computadas sob demanda, levando em consideração o filtro e o contexto aplicados pelo usuário nos dashboards. As medidas DAX foram definidas com base nas análises estratégicas que o CESB precisa realizar, sempre partindo da ideia:

> “Essa métrica consegue responder uma pergunta relevante de negócio, considerando agregações como média, soma ou percentual?”

Abaixo listamos as principais métricas criadas, com suas fórmulas, objetivos e exemplos de perguntas que elas permitem responder.

## 4.1. Produtividade Média por Região
* Nome da Medida: ProdutividadeMediaRegiao  
* Fórmula (DAX):
```
ProdutividadeMediaRegiao =
AVERAGE(Fato_Colheita_Custos_A[Produtividade_Final_sc_ha])
```
* Objetivo: Comparar o desempenho médio de produtividade entre diferentes regiões geográficas.  
* Uso: Dashboards de benchmarking regional e análises de desempenho por consultor/região.  
* Perguntas Estratégicas:
  * Qual a região com maior produtividade média nas últimas 3 safras?
  * A produtividade média no Sul é superior à do Centro-Oeste?

## 4.2. Custo Médio de Produção por Hectare
* Nome da Medida: CustoMedioProducao_ha  
* Fórmula (DAX):
```
CustoMedioProducao_ha =
AVERAGE(Fato_Inscricao[Custo_Producao_Reais_ha])
```
* Objetivo: Avaliar o custo médio de produção por hectare para diferentes produtores, safras e regiões.  
* Uso: Dashboards de análise de eficiência financeira e correlação custo-produto.  
* Perguntas Estratégicas:
  * Qual a diferença de custo médio de produção entre as regiões?
  * Há relação entre custo de produção e produtividade final?

## 4.3. Valor Médio de Venda por Safra
* Nome da Medida: ValorMedioVendaSafra  
* Fórmula (DAX):
```
ValorMedioVendaSafra =
AVERAGE(Fato_Inscricao[Valor_Medio_Venda])
```
* Objetivo: Identificar variações no valor médio de venda entre safras e regiões.  
* Uso: Dashboards de análise de mercado e evolução de preços.  
* Perguntas Estratégicas:
  * Em quais safras o preço médio foi mais alto?
  * Existe variação significativa no valor de venda entre regiões?

## 4.4. Percentual de Adoção de Tecnologias
* Nome da Medida: PercentualAdocaoTecnologia  
* Fórmula (DAX):
```
PercentualAdocaoTecnologia =
DIVIDE(
DISTINCTCOUNT(Fato_Tecnologia[Tecnologia_Utilizada]),
CALCULATE(DISTINCTCOUNT(Fato_Tecnologia[Inscricao]), ALL(Fato_Tecnologia)),
0
)
```
* Objetivo: Medir o percentual de adoção de tecnologias específicas nas lavouras.  
* Uso: Dashboards de inovação e evolução tecnológica.  
* Perguntas Estratégicas:
  * Qual tecnologia teve maior adoção nas últimas safras?
  * A adoção de determinada tecnologia está relacionada à produtividade final?

## 4.5. Produtividade Média por Tipo de Solo
* Nome da Medida: ProdutividadeMediaTipoSolo  
* Fórmula (DAX):
```
ProdutividadeMediaTipoSolo =
AVERAGE(Fato_Historico_Gleba[Produtividade_Final_sc_ha])
```
* Objetivo: Avaliar como diferentes tipos de solo impactam a produtividade média.  
* Uso: Dashboards de manejo e análise agronômica.  
* Perguntas Estratégicas:
  * Quais tipos de solo apresentam as maiores produtividades?
  * Existe relação entre tipo de solo e custo de produção?

## 4.6. Percentual de Áreas com Correção de Solo/Gessagem
* Nome da Medida: PercentualCorrecaoSolo  
* Fórmula (DAX):
```
PercentualCorrecaoSolo =
DIVIDE(
DISTINCTCOUNT(Fato_Correcao_Solo_Gessagem[Inscricao]),
CALCULATE(DISTINCTCOUNT(Fato_Inscricao[Inscricao]), ALL(Fato_Inscricao)),
0
)
```
* Objetivo: Monitorar a adoção de práticas de correção de solo/gessagem.  
* Uso: Dashboards de sustentabilidade e práticas agrícolas.  
* Perguntas Estratégicas:
  * Qual o percentual de áreas corrigidas por safra?
  * Existe aumento na adoção de gessagem nos últimos anos?

## 4.7. Produtividade Média por Safra 
* Nome da Medida: ProdutividadeMediaPorSafra  
* Fórmula (DAX):
```
ProdutividadeMediaPorSafra =
AVERAGE(Fato_Colheita_Custos_A[Produtividade_Final_sc_ha])
```
* Objetivo: Medir a produtividade média (sc/ha) no contexto da safra selecionada.  
* Uso: Dashboard “Produtividade Média” – análise temporal.  
* Perguntas Estratégicas:
  * Como evoluiu a produtividade média ao longo das safras?
  * Quais safras tiveram produtividade acima da média histórica?

## 4.8. Custo Médio por Região 
* Nome da Medida: CustoMedioPorRegiao  
* Fórmula (DAX):
```
CustoMedioPorRegiao =
AVERAGE(Fato_Inscricao[Custo_Producao_Reais_ha])
```
* Objetivo: Comparar custo médio de produção por região/UF.  
* Uso: Dashboards “Solo” e “Produtividade Média” filtrados por região.  
* Perguntas Estratégicas:
  * Qual região apresenta menor custo médio?
  * Existe correlação entre custo e produtividade média?

## 4.9. Percentual de Auditoria Realizada 
* Nome da Medida: PercentualAuditoriaRealizada  
* Fórmula (DAX):
```
PercentualAuditoriaRealizada =
DIVIDE(
DISTINCTCOUNT(Fato_Colheita_Custos_A[Inscricao]),
CALCULATE(DISTINCTCOUNT(Fato_Inscricao[Inscricao]), ALL(Fato_Inscricao)),
0
)
```
* Objetivo: Medir a cobertura de auditoria no contexto filtrado.  
* Uso: Dashboard “Solo” – cartão de Auditoria Realizada.  
* Perguntas Estratégicas:
  * Qual percentual das inscrições foi auditado?
  * Há diferença de cobertura de auditoria entre regiões?

## 4.10. Percentual de Gessagem por Safra 
* Nome da Medida: PercentualGessagemPorSafra  
* Fórmula (DAX):
```
PercentualGessagemPorSafra =
DIVIDE(
DISTINCTCOUNT(Fato_Correcao_Solo_Gessagem[Inscricao]),
CALCULATE(DISTINCTCOUNT(Fato_Inscricao[Inscricao]), ALL(Fato_Inscricao)),
0
)
```
* Objetivo: Medir a proporção de áreas que realizaram gessagem por safra.  
* Uso: Dashboard “Solo” – gráfico de linha temporal.  
* Perguntas Estratégicas:
  * Como evoluiu a prática de gessagem ao longo das safras?
  * Há aumento significativo na adoção de gessagem?

# 5. Filtros e Segmentações

Os filtros e segmentações permitem que o usuário explore os dashboards de forma interativa, alterando o contexto das medidas DAX. Esses elementos são essenciais para análises mais precisas e comparações específicas, garantindo coerência com as dimensões do Data Warehouse e integridade dos cálculos. A utilização correta desses filtros está diretamente relacionada à capacidade de responder às perguntas estratégicas definidas nas user stories e aos RFs documentados.

## 5.1. Ano da Safra
* **Campo:** Safra (dim_inscricao)
* **Objetivo:** Comparar resultados entre anos e acompanhar evolução temporal de produtividade, custos e adoção de práticas.
* **Perguntas Estratégicas:**
  * Como evoluiu a produtividade média ao longo das safras?
  * Em quais anos a adoção de tecnologias ou gessagem foi mais intensa?
  * Há tendência de redução de custos médios nas últimas safras?

## 5.2. Região Geográfica
* **Campo:** Regional (dim_inscricao)
* **Objetivo:** Avaliar variações de produtividade, custos e práticas por região.
* **Perguntas Estratégicas:**
  * Qual a região com menor custo de produção?
  * A região com maior produtividade também apresenta maior rentabilidade?
  * Há diferenças na cobertura de auditoria entre regiões?

## 5.3. Estado e Município
* **Campo:** Estadual, Municipal (dim_inscricao)
* **Objetivo:** Analisar resultados por localização específica.
* **Perguntas Estratégicas:**
  * Quais municípios lideram em produtividade média?
  * Há diferenças significativas entre estados?
  * Municípios com maior produtividade também apresentam maior percentual de gessagem?

## 5.4. Consultor Técnico
* **Campo:** Consultor (dim_produtor ou equivalente)
* **Objetivo:** Medir o impacto de consultorias na produtividade, custos e práticas adotadas.
* **Perguntas Estratégicas:**
  * Quais consultores têm clientes com maior produtividade média?
  * Existe relação entre consultoria e custo de produção?
  * Consultores influenciam na adoção de gessagem ou na cobertura de auditoria?

## 5.5. Tipo de Solo
* **Campo:** Tipo_Solo (dim_gleba ou fato relacionado)
* **Objetivo:** Relacionar produtividade, custos e práticas agrícolas com características do solo.
* **Perguntas Estratégicas:**
  * Quais tipos de solo demandam mais insumos ou apresentam maior custo médio?
  * Há tipos de solo que consistentemente geram produtividades maiores?
  * Tipos de solo influenciam a necessidade de gessagem?

## 5.6. Classificação e Textura do Solo
* **Campos:** Classificação_Solo, Textura_Solo (dim_gleba ou fato relacionado)
* **Objetivo:** Analisar impacto de características físico-químicas do solo na produtividade, custo e práticas de correção.
* **Perguntas Estratégicas:**
  * Quais classificações de solo têm maior percentual de gessagem?
  * Há texturas de solo mais associadas a altas produtividades?
  * Existe relação entre textura do solo e custo de produção?

## 5.7. Tecnologia Utilizada
* **Campo:** Tecnologia_Utilizada (Fato_Tecnologia)
* **Objetivo:** Entender impacto da adoção tecnológica.
* **Perguntas Estratégicas:**
  * Qual tecnologia mais utilizada em cada região?
  * Tecnologias específicas geram ganhos significativos de produtividade?
  * A adoção de determinadas tecnologias reduz custos ou aumenta a cobertura de auditoria?

## 5.8. Produto Aplicado (Adubação/Agroquímico)
* **Campo:** Produto (Fato_Adubacao, Fato_Agroquimicos)
* **Objetivo:** Avaliar correlação entre insumos aplicados e resultados.
* **Perguntas Estratégicas:**
  * Produtos específicos impactam mais a produtividade?
  * Quais insumos são mais comuns nas áreas de maior rentabilidade?
  * Há correlação entre insumo aplicado e necessidade de gessagem?

## 5.9. Área Cultivada
* **Campo:** Area_Cultivada (dim_inscricao ou fato relacionado)
* **Objetivo:** Permitir análise segmentada por porte da propriedade ou talhão.
* **Perguntas Estratégicas:**
  * Propriedades maiores apresentam melhor eficiência de custo por hectare?
  * O tamanho da área influencia a produtividade ou a adoção de práticas como gessagem?

## 5.10. Auditoria Realizada
* **Campo:** Auditoria_Realizada (Fato_Colheita_Custos_A)
* **Objetivo:** Filtrar e analisar dados considerando apenas áreas auditadas ou não auditadas.
* **Perguntas Estratégicas:**
  * Qual a produtividade média em áreas auditadas versus não auditadas?
  * Existe diferença de custo ou adoção de práticas entre áreas auditadas e não auditadas?


> Conteúdo elaborado com auxilio do cursor (não há disponibilidade de link) e também do GPT: https://chatgpt.com/share/689fd849-a5f4-8006-a7a7-87be3c7feae2

