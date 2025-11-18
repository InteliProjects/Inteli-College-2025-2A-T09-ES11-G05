# Sumário 

# Sumário

- [1. Tabelas de Fato](#1-tabelas-de-fato)
    - [1.1. Metodologia para Definição de Fato](#11-metodologia-para-definição-de-fato)
    - [1.2. Visão Geral das Tabelas de Fato](#12-visão-geral-das-tabelas-de-fato)
    - [1.3. Entendimento da Tabela Fato: fato_auditoria](#13-entendimento-da-tabela-fato-fato_auditoria)
        - [1.3.1. Granularidade](#131-granularidade)
        - [1.3.2. Medidas (Fatos Numéricos)](#132-medidas-fatos-numéricos)
        - [1.3.3. Importância Analítica](#133-importância-analítica)
        - [1.3.4. Exemplos de Perguntas Analíticas](#134-exemplos-de-perguntas-analíticas)
    - [1.4. Entendimento da Tabela Fato: fato_inscricao](#14-entendimento-da-tabela-fato-fato_inscricao)
        - [1.4.1. Granularidade](#141-granularidade)
        - [1.4.2. Medidas (Fatos Numéricos)](#142-medidas-fatos-numéricos)
        - [1.4.3. Importância Analítica](#143-importância-analítica)
        - [1.4.4. Exemplos de Perguntas Analíticas](#144-exemplos-de-perguntas-analíticas)
    - [1.5. Entendimento da Tabela Fato: fato_correcao_solo_gessagem](#15-entendimento-da-tabela-fato-fato_correcao_solo_gessagem)
        - [1.5.1. Granularidade](#151-granularidade)
        - [1.5.2. Medidas (Fatos Numéricos)](#152-medidas-fatos-numéricos)
        - [1.5.3. Importância Analítica](#153-importância-analítica)
        - [1.5.4. Exemplos de Perguntas Analíticas](#154-exemplos-de-perguntas-analíticas)
    - [1.6. Entendimento da Tabela Fato: fato_implantacao_agricola](#16-entendimento-da-tabela-fato-fato_implantacao_agricola)
        - [1.6.1. Granularidade](#161-granularidade)
        - [1.6.2. Medidas (Fatos Numéricos)](#162-medidas-fatos-numéricos)
        - [1.6.3. Importância Analítica](#163-importância-analítica)
        - [1.6.4. Exemplos de Perguntas Analíticas](#164-exemplos-de-perguntas-analíticas)
    - [1.7. Entendimento da Tabela Fato: fato_tratamento_semente](#17-entendimento-da-tabela-fato-fato_tratamento_semente)
        - [1.7.1. Granularidade](#171-granularidade)
        - [1.7.2. Medidas (Fatos Numéricos)](#172-medidas-fatos-numéricos)
        - [1.7.3. Importância Analítica](#173-importância-analítica)
        - [1.7.4. Exemplos de Perguntas Analíticas](#174-exemplos-de-perguntas-analíticas)
    - [1.8. Entendimento da Tabela Fato: fato_adubacao](#18-entendimento-da-tabela-fato-fato_adubacao)
        - [1.8.1. Granularidade](#181-granularidade)
        - [1.8.2. Medidas (Fatos Numéricos)](#182-medidas-fatos-numéricos)
        - [1.8.3. Importância Analítica](#183-importância-analítica)
        - [1.8.4. Exemplos de Perguntas Analíticas](#184-exemplos-de-perguntas-analíticas)
    - [1.9. Entendimento da Tabela Fato: fato_agroquimicos](#19-entendimento-da-tabela-fato-fato_agroquimicos)
        - [1.9.1. Granularidade](#191-granularidade)
        - [1.9.2. Medidas (Fatos Numéricos)](#192-medidas-fatos-numéricos)
        - [1.9.3. Importância Analítica](#193-importância-analítica)
        - [1.9.4. Exemplos de Perguntas Analíticas](#194-exemplos-de-perguntas-analíticas)
    - [1.10. Entendimento da Tabela Fato: fato_plantadeira](#110-entendimento-da-tabela-fato-fato_plantadeira)
        - [1.10.1. Granularidade](#1101-granularidade)
        - [1.10.2. Medidas (Fatos Numéricos)](#1102-medidas-fatos-numéricos)
        - [1.10.3. Importância Analítica](#1103-importância-analítica)
        - [1.10.4. Exemplos de Perguntas Analíticas](#1104-exemplos-de-perguntas-analíticas)
    - [1.11. Entendimento da Tabela Fato: fato_pulverizador](#111-entendimento-da-tabela-fato-fato_pulverizador)
        - [1.11.1. Granularidade](#1111-granularidade)
        - [1.11.2. Medidas (Fatos Numéricos)](#1112-medidas-fatos-numéricos)
        - [1.11.3. Importância Analítica](#1113-importância-analítica)
        - [1.11.4. Exemplos de Perguntas Analíticas](#1114-exemplos-de-perguntas-analíticas)
    - [1.12. Entendimento da Tabela Fato: fato_colhedora](#112-entendimento-da-tabela-fato-fato_colhedora)
        - [1.12.1. Granularidade](#1121-granularidade)
        - [1.12.2. Medidas (Fatos Numéricos)](#1122-medidas-fatos-numéricos)
        - [1.12.3. Importância Analítica](#1123-importância-analítica)
        - [1.12.4. Exemplos de Perguntas Analíticas](#1124-exemplos-de-perguntas-analíticas)
    - [1.13. Entendimento da Tabela Fato: fato_historico_produtividade](#113-entendimento-da-tabela-fato-fato_historico_produtividade)
        - [1.13.1. Granularidade](#1131-granularidade)
        - [1.13.2. Medidas (Fatos Numéricos)](#1132-medidas-fatos-numéricos)
        - [1.13.3. Importância Analítica](#1133-importância-analítica)
        - [1.13.4. Exemplos de Perguntas Analíticas](#1134-exemplos-de-perguntas-analíticas)
    - [1.14. Entendimento da Tabela Fato: fato_medicao](#114-entendimento-da-tabela-fato-fato_medicao)
        - [1.14.1. Granularidade](#1141-granularidade)
        - [1.14.2. Medidas (Fatos Numéricos)](#1142-medidas-fatos-numéricos)
        - [1.14.3. Importância Analítica](#1143-importância-analítica)
        - [1.14.4. Exemplos de Perguntas Analíticas](#1144-exemplos-de-perguntas-analíticas)
    - [1.15. Entendimento da Tabela Fato: fato_sementes](#115-entendimento-da-tabela-fato-fato_sementes)
        - [1.15.1. Granularidade](#1151-granularidade)
        - [1.15.2. Medidas (Fatos Numéricos)](#1152-medidas-fatos-numéricos)
        - [1.15.3. Importância Analítica](#1153-importância-analítica)
        - [1.15.4. Exemplos de Perguntas Analíticas](#1154-exemplos-de-perguntas-analíticas)
    - [1.16. Entendimento da Tabela Fato: fato_pesagem](#116-entendimento-da-tabela-fato-fato_pesagem)
        - [1.16.1. Granularidade](#1161-granularidade)
        - [1.16.2. Medidas (Fatos Numéricos)](#1162-medidas-fatos-numéricos)
        - [1.16.3. Importância Analítica](#1163-importância-analítica)
        - [1.16.4. Exemplos de Perguntas Analíticas](#1164-exemplos-de-perguntas-analíticas)
    - [1.17. Entendimento da Tabela Fato: fato_custos](#117-entendimento-da-tabela-fato-fato_custos)
        - [1.17.1. Granularidade](#1171-granularidade)
        - [1.17.2. Medidas (Fatos Numéricos)](#1172-medidas-fatos-numéricos)
        - [1.17.3. Importância Analítica](#1173-importância-analítica)
        - [1.17.4. Exemplos de Perguntas Analíticas](#1174-exemplos-de-perguntas-analíticas)
- [2. Tabelas de Dimensão](#2-tabelas-de-dimensão)
    - [2.1. Metodologia para Definição de Dimensão](#21-metodologia-para-definição-de-dimensão)
    - [2.2 Visão Geral das Tabelas de Dimensão](#22-visão-geral-das-tabelas-de-dimensão)
    - [2.3. Entendimento da Tabela Dimensão: dim_inscricao](#23-entendimento-da-tabela-dimensão-dim_inscricao)
        - [2.3.1. Granularidade](#231-granularidade)
        - [2.3.2. Atributos da Dimensão](#232-atributos-da-dimensão)
        - [2.3.3. Relações com Fatos](#233-relações-com-fatos)
    - [2.4. Entendimento da Tabela Dimensão: dim_produtor](#24-entendimento-da-tabela-dimensão-dim_produtor)
        - [2.4.1. Granularidade](#241-granularidade)
        - [2.4.2. Atributos da Dimensão](#242-atributos-da-dimensão)
        - [2.4.3. Relações com Fatos](#243-relações-com-fatos)
    - [2.5. Entendimento da Tabela Dimensão: dim_consultor](#25-entendimento-da-tabela-dimensão-dim_consultor)
        - [2.5.1. Granularidade](#251-granularidade)
        - [2.5.2. Atributos da Dimensão](#252-atributos-da-dimensão)
        - [2.5.3. Relações com Fatos](#253-relações-com-fatos)
    - [2.6. Entendimento da Tabela Dimensão: dim_propriedade](#26-entendimento-da-tabela-dimensão-dim_propriedade)
        - [2.6.1. Granularidade](#261-granularidade)
        - [2.6.2. Atributos da Dimensão](#262-atributos-da-dimensão)
        - [2.6.3. Relações com Fatos](#263-relações-com-fatos)
    - [2.7. Entendimento da Tabela Dimensão: dim_area_inscrita](#27-entendimento-da-tabela-dimensão-dim_area_inscrita)
        - [2.7.1. Granularidade](#271-granularidade)
        - [2.7.2. Atributos da Dimensão](#272-atributos-da-dimensão)
        - [2.7.3. Relações com Fatos](#273-relações-com-fatos)
    - [2.8. Entendimento da Tabela Dimensão: dim_auditoria](#28-entendimento-da-tabela-dimensão-dim_auditoria)
        - [2.8.1. Granularidade](#281-granularidade)
        - [2.8.2. Atributos da Dimensão](#282-atributos-da-dimensão)
        - [2.8.3. Relações com Fatos](#283-relações-com-fatos)
    - [2.9. Entendimento da Tabela Dimensão: dim_gleba](#29-entendimento-da-tabela-dimensão-dim_gleba)
        - [2.9.1. Granularidade](#291-granularidade)
        - [2.9.2. Atributos da Dimensão](#292-atributos-da-dimensão)
        - [2.9.3. Relações com Fatos](#293-relações-com-fatos)
    - [2.10. Entendimento da Tabela Dimensão: dim_doencas](#210-entendimento-da-tabela-dimensão-dim_doencas)
        - [2.10.1. Granularidade](#2101-granularidade)
        - [2.10.2. Atributos da Dimensão](#2102-atributos-da-dimensão)
        - [2.10.3. Relações com Fatos](#2103-relações-com-fatos)
    - [2.11. Entendimento da Tabela Dimensão: dim_correcao_solo_gessagem](#211-entendimento-da-tabela-dimensão-dim_correcao_solo_gessagem)
        - [2.11.1. Granularidade](#2111-granularidade)
        - [2.11.2. Atributos da Dimensão](#2112-atributos-da-dimensão)
        - [2.11.3. Relações com Fatos](#2113-relações-com-fatos)
    - [2.12. Entendimento da Tabela Dimensão: dim_implantacao_agricola](#212-entendimento-da-tabela-dimensão-dim_implantacao_agricola)
        - [2.12.1. Granularidade](#2121-granularidade)
        - [2.12.2. Atributos da Dimensão](#2122-atributos-da-dimensão)
        - [2.12.3. Relações com Fatos](#2123-relações-com-fatos)
    - [2.13. Entendimento da Tabela Dimensão: dim_tratamento_semente](#213-entendimento-da-tabela-dimensão-dim_tratamento_semente)
        - [2.13.1. Granularidade](#2131-granularidade)
        - [2.13.2. Atributos da Dimensão](#2132-atributos-da-dimensão)
        - [2.13.3. Relações com Fatos](#2133-relações-com-fatos)
    - [2.14. Entendimento da Tabela Dimensão: dim_adubacao](#214-entendimento-da-tabela-dimensão-dim_adubacao)
        - [2.14.1. Granularidade](#2141-granularidade)
        - [2.14.2. Atributos da Dimensão](#2142-atributos-da-dimensão)
        - [2.14.3. Relações com Fatos](#2143-relações-com-fatos)
    - [2.15. Entendimento da Tabela Dimensão: dim_agroquimicos](#215-entendimento-da-tabela-dimensão-dim_agroquimicos)
        - [2.15.1. Granularidade](#2151-granularidade)
        - [2.15.2. Atributos da Dimensão](#2152-atributos-da-dimensão)
        - [2.15.3. Relações com Fatos](#2153-relações-com-fatos)
    - [2.16. Entendimento da Tabela Dimensão: dim_tecnologia](#216-entendimento-da-tabela-dimensão-dim_tecnologia)
        - [2.16.1. Granularidade](#2161-granularidade)
        - [2.16.2. Atributos da Dimensão](#2162-atributos-da-dimensão)
        - [2.16.3. Relações com Fatos](#2163-relações-com-fatos)
    - [2.17. Entendimento da Tabela Dimensão: dim_plantadeira](#217-entendimento-da-tabela-dimensão-dim_plantadeira)
        - [2.17.1. Granularidade](#2171-granularidade)
        - [2.17.2. Atributos da Dimensão](#2172-atributos-da-dimensão)
        - [2.17.3. Relações com Fatos](#2173-relações-com-fatos)
    - [2.18. Entendimento da Tabela Dimensão: dim_pulverizador](#218-entendimento-da-tabela-dimensão-dim_pulverizador)
        - [2.18.1. Granularidade](#2181-granularidade)
        - [2.18.2. Atributos da Dimensão](#2182-atributos-da-dimensão)
        - [2.18.3. Relações com Fatos](#2183-relações-com-fatos)
    - [2.19. Entendimento da Tabela Dimensão: dim_colhedora](#219-entendimento-da-tabela-dimensão-dim_colhedora)
        - [2.19.1. Granularidade](#2191-granularidade)
        - [2.19.2. Atributos da Dimensão](#2192-atributos-da-dimensão)
        - [2.19.3. Relações com Fatos](#2193-relações-com-fatos)
    - [2.20. Entendimento da Tabela Dimensão: dim_historico_produtividade](#220-entendimento-da-tabela-dimensão-dim_historico_produtividade)
        - [2.20.1. Granularidade](#2201-granularidade)
        - [2.20.2. Atributos da Dimensão](#2202-atributos-da-dimensão)
        - [2.20.3. Relações com Fatos](#2203-relações-com-fatos)
    - [2.21. Entendimento da Tabela Dimensão: dim_sementes](#221-entendimento-da-tabela-dimensão-dim_sementes)
        - [2.21.1. Granularidade](#2211-granularidade)
        - [2.21.2. Atributos da Dimensão](#2212-atributos-da-dimensão)
        - [2.21.3. Relações com Fatos](#2213-relações-com-fatos)
    - [2.22. Entendimento da Tabela Dimensão: dim_pesagem](#222-entendimento-da-tabela-dimensão-dim_pesagem)
        - [2.22.1. Granularidade](#2221-granularidade)
        - [2.22.2. Atributos da Dimensão](#2222-atributos-da-dimensão)
        - [2.22.3. Relações com Fatos](#2223-relações-com-fatos)
- [3. Data Mapping](#3-data-mapping)
    - [3.1. Mapping da Tabela Origem: 01-Inscricao_Cadastro](#31-mapping-da-tabela-origem-01-inscricao_cadastro)
    - [3.2. Mapping da Tabela Origem: 02-Historico_Gleba](#32-mapping-da-tabela-origem-02-historico_gleba)
    - [3.3. Mapping da Tabela Origem: 03-Correcao_Solo_Gessagem](#33-mapping-da-tabela-origem-03-correcao_solo_gessagem)
    - [3.4. Mapping da Tabela Origem: 04-Implantacao_Agricola](#34-mapping-da-tabela-origem-04-implantacao_agricola)
    - [3.5. Mapping da Tabela Origem: 05-TS](#35-mapping-da-tabela-origem-05-ts)
    - [3.6. Mapping da Tabela Origem: 06-Adubacao](#36-mapping-da-tabela-origem-06-adubacao)
    - [3.7. Mapping da Tabela Origem: 07-Agroquimicos](#37-mapping-da-tabela-origem-07-agroquimicos)
    - [3.8. Mapping da Tabela Origem: 08-Tecnologia](#38-mapping-da-tabela-origem-08-tecnologia)
    - [3.9. Mapping da Tabela Origem: 09a-Colheita_Custos_2016-2024](#39-mapping-da-tabela-origem-09a-colheita_custos_2016-2024)
    - [3.10. Mapping da Tabela Origem: 09b-Colheita_Custos_2016-2024](#310-mapping-da-tabela-origem-09b-colheita_custos_2016-2024)
- [4. Transformações ETL](#4-transformações-etl)
    - [4.1. Aplicação do mapping nas colunas.](#41-aplicação-do-mapping-nas-colunas)
    - [4.2. Limpeza e Padronização](#42-limpeza-e-padronização)
    - [4.3. Tratamento de Valores Numéricos](#43-tratamento-de-valores-numéricos)
    - [4.4. Normalização Geográfica](#44-normalização-geográfica)
    - [4.5. Transformações Condicionais](#45-transformações-condicionais)
    - [4.6. Modelagem de Views](#46-modelagem-de-views)
    - [4.7. Integração e Pós-Modelagem de Views](#47-integração-e-pós-modelagem-de-views)
    - [4.7. Resultado Final](#47-resultado-final)
- [5. Diagrama de tabelas dimensão e fato - V1](#5-diagrama-de-tabelas-dimensão-e-fato---v1)
- [6. Diagrama de tabelas dimensão e fato - V2](#6-diagrama-de-tabelas-dimensão-e-fato---v2)

# 1. Tabelas de Fato

## 1.1. Metodologia para Definição de Fato

No contexto de um Data Warehouse, utilizamos o processo de `drill down` para navegar entre diferentes níveis de granularidade dos dados, partindo de um nível mais agregado até chegar ao nível mais detalhado possível. Essa abordagem é importante para identificar quais métricas realmente representam eventos mensuráveis, contínuos e relevantes para análise, ou seja, quais serão modeladas como fatos.

Dessa forma, para definirmos se uma coluna deveria ser classificada como fato, seguimos esse processo de drill down a partir da visão geral da participação no Desafio CESB, descendo até o registro unitário e específico de cada evento de manejo, operação ou resultado:

1. **Nível agregado – visão geral das fontes:** Começamos acessando todas as planilhas fornecidas pelo parceiro. Nesse momento, o foco foi entender a função geral de cada planilha dentro do conjunto de dados.

2. **Nível intermediário – relação com os módulos de inscrição:** Para contextualizar cada planilha, relacionamos seu conteúdo com os módulos do fluxo de inscrição do CESB (por exemplo, módulo 1 de inscrição, etc). Isso ajudou a entender o propósito de cada conjunto de dados.

3. **Nível de análise – entendimento das colunas:** Entramos em cada planilha individualmente para interpretar o significado e o papel de cada coluna, observando também seu tipo de dado (numérico, textual, categórico).

4. **Nível de agrupamento – organização por grupos temáticos:** Dentro de cada planilha, agrupamos as colunas em grandes blocos lógicos, como “Identificação da inscrição”, “Propriedade/Área”, “Custos”, “Medições agronômicas” ou “Classificação”. Isso facilitou a visualização do conjunto de informações e sua relação com o processo de negócio.

5. **Nível detalhado – classificação como fato ou dimensão:** A partir dos grupos, aplicamos o critério de que um fato deve representar uma medida quantitativa diretamente associada a um evento ou resultado mensurável, enquanto uma dimensão fornece o contexto descritivo para interpretar esse fato.

6. **Validação contextual – alinhamento com as necessidades do CESB** Por fim, validamos se as medidas identificadas como fatos atendiam a objetivos analíticos do CESB, como avaliar produtividade, comparar custos, entender áreas cultivadas ou monitorar desempenho por região e safra.

Realizando todo esse processo, garantimos que cada medida de fato seja mensurável, comparável e associada a um processo de negócio, mantendo coerência com as necessidades analíticas do parceiro.

## 1.2. Visão Geral das Tabelas de Fato

| Planilha Original do Parceiro       | Tabela de Fato Criada        | Granularidade Resumida                                                                                                               |
| ----------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| 09a-Colheita_Custos_2016a2024       | fato_auditoria               | 1 registro por auditoria realizada em uma gleba                                                                                      |
| 01-Inscricao_Cadastro_2016a2024     | fato_inscricao               | 1 registro por inscrição (produtor/área/safra)                                                                                       |
| 03-Correcao_Solo_Gessagem_2016a2024 | fato_correcao_solo_gessagem  | 1 registro por prática de correção de solo/gessagem em uma gleba                                                                     |
| 04-Implantacao_Agricola_2016a2024   | fato_implantacao_agricola    | 1 registro por cada prática de implantação agrícola realizada em uma gleba vinculada a uma inscrição específica em determinada safra |
| 10-TS_2016a2024                     | fato_tratamento_semente      | 1 registro por tratamento de sementes em uma gleba                                                                                   |
| 06-Adubacao_2016a2024               | fato_adubacao                | 1 registro por prática de adubação em uma gleba                                                                                      |
| 07-Agroquimicos_2016a2024           | fato_agroquimicos            | 1 registro por aplicação de agroquímico em uma gleba                                                                                 |
| 08-Tecnologia_2016a2024             | fato_plantadeira             | 1 registro por uso de plantadeira em uma gleba                                                                                       |
| 08-Tecnologia_2016a2024             | fato_pulverizador            | 1 registro por uso de pulverizador em uma gleba                                                                                      |
| 08-Tecnologia_2016a2024             | fato_colhedora               | 1 registro por uso de colhedora em uma gleba                                                                                         |
| 09a-Colheita_Custos_2016a2024       | fato_historico_produtividade | 1 registro por gleba                                                                                                                 |
| 09a-Colheita_Custos_2016a2024       | fato_medicao                 | 1 registro por medida agronômica realizada em uma gleba                                                                              |
| 09a-Colheita_Custos_2016a2024       | fato_sementes                | 1 registro por colheita com auditoria, incluindo medições e custos                                                                   |
| 09a-Colheita_Custos_2016a2024       | fato_pesagem                 | 1 registro por pesagem realizada em uma gleba                                                                                        |
| 09a-Colheita_Custos_2016a2024       | fato_custos                  | 1 registro por custo realizado em uma gleba                                                                                          |

## 1.3. Entendimento da Tabela Fato: `fato_auditoria`

**Origem dos dados:** A tabela `fato_auditoria` é derivada da planilha original **09a-Colheita_Custos_2016a2024** fornecida pelo parceiro CESB. Dessa forma, esta tabela `fato_auditoria` representa o ponto de entrada no Desafio CESB, capturando as características fundamentais de cada participação. Portanto, é a base para todas as análises subsequentes de desempenho e comparação entre produtores, servindo como referência para as demais tabelas de fato que detalham práticas específicas de manejo agrícola.

### 1.3.1. Granularidade

**1 registro por auditoria realizada em uma gleba**

Cada registro representa uma auditoria realizada em uma gleba, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 1.3.2. Medidas (Fatos Numéricos)

A tabela `fato_auditoria` contém as seguintes medidas quantitativas:

- **`media_medicao_area_auditada_ha`** (ha): Representa e média da área auditada em hectares. Esta coluna foi classificada como fato por representar uma medida quantitativa da área depois que a auditoria foi realizada, garantindo que a área auditada seja mensurável e comparável de forma precisa e confiável.

- **`materia_seca_kg_ha`** (kg/ha): Representa a quantidade de matéria seca produzida por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa da produção de matéria seca, garantindo que a produção de matéria seca seja mensurável e comparável de forma precisa e confiável.

- **`perda_colheita_sc_ha`** (sc/ha): Representa a quantidade de perda de colheita por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa da perda de colheita, garantindo que a perda de colheita seja mensurável e comparável de forma precisa e confiável.

### 1.3.3. Importância Analítica

Esta tabela de fato é fundamental para responder questões estratégicas do CESB, permitindo análises como:

- **Análise de auditoria:** Avaliação da eficiência da auditoria, sendo possível comparar a área auditada com a área total da gleba.
- **Análise de perda de colheita:** Avaliação da perda de colheita, sendo possível comparar a perda de colheita com a área auditada.
- **Análise de matéria seca:** Avaliação da matéria seca, sendo possível comparar a matéria seca com a área auditada.

### 1.3.4. Exemplos de Perguntas Analíticas

A tabela `fato_auditoria` permite responder questões estratégicas do parceiro, como:

**Pergunta 1:** "Qual é a relação entre a área auditada e a área total da gleba?"

- **Resposta através das colunas:** `fato_auditoria.materia_seca_kg_ha` + `fato_auditoria.media_medicao_area_auditada_ha`

**Pergunta 2:** "Qual é a relação entre a matéria seca e a área auditada?"

- **Resposta através das colunas:** `fato_auditoria.materia_seca_kg_ha` + `fato_auditoria.media_medicao_area_auditada_ha`

**Pergunta 3:** "Qual é a relação entre a perda de colheita e a área auditada?"

- **Resposta através das colunas:** `fato_auditoria.perda_colheita_sc_ha` + `fato_auditoria.media_medicao_area_auditada_ha`

Essas análises permitem ao CESB identificar padrões de produção, avaliar eficiência econômica e territorial, e fornecer insights estratégicos para o desenvolvimento do setor agrícola.

## 1.4. Entendimento da Tabela Fato: `fato_inscricao`

**Origem dos dados:** A tabela `fato_inscricao` é derivada da planilha original **01-Inscricao_Cadastro_2016a2024** fornecida pelo parceiro CESB. Dessa forma, esta tabela `fato_inscricao` representa o ponto de entrada no Desafio CESB, capturando as características fundamentais de cada participação. Portanto, é a base para todas as análises subsequentes de desempenho e comparação entre produtores, servindo como referência para as demais tabelas de fato que detalham práticas específicas de manejo agrícola.

### 1.4.1. Granularidade

**1 registro por inscrição (por produtor/área/safra)**

Cada registro representa uma inscrição única no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 1.4.2. Medidas (Fatos Numéricos)

A tabela `fato_inscricao` contém as seguintes medidas quantitativas:

- **`produtividade_final_sc_ha`** (sc/ha): Representa a produtividade final obtida por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa da produtividade final, garantindo que a produtividade final seja mensurável e comparável de forma precisa e confiável.

- **`custo_producao_reais_ha`** (R$/ha): Representa o custo de produção por hectare. Esta coluna foi classificada como fato por representar um valor monetário mensurável diretamente associado ao evento de produção na gleba específica. Permite análises comparativas de eficiência econômica entre diferentes glebas e práticas de manejo.

- **`valor_medio_venda`** (R$/sc ou unidade informada): Representa o valor médio de venda da produção da área inscrita. Esta coluna foi classificada como fato por representar uma medida quantitativa da venda da produção da área inscrita. É essencial para análises de rentabilidade e competitividade de mercado, possibilitando comparações entre regiões, safras e estratégias comerciais.

- **`total_area_cultivada_soja_propriedade`** (ha): Representa a área total da propriedade destinada ao cultivo de soja. Esta coluna foi classificada como fato por representar uma medida quantitativa da área total da propriedade destinada ao cultivo de soja. É essencial para análises de escala e segmentação por porte.

- **`area_agricultavel_propriedade`** (ha): Representa a área total da propriedade que pode ser utilizada para agricultura. Esta coluna foi classificada como fato por representar uma medida quantitativa da área total da propriedade que pode ser utilizada para agricultura. É essencial para análises de escala e segmentação por porte.

- **`area_cultivada_soja_propriedade`** (ha): Representa a área efetivamente cultivada com soja na propriedade. Esta coluna foi classificada como fato por representar uma medida quantitativa da área efetivamente cultivada com soja na propriedade. É essencial para análises de escala e segmentação por porte.

### 1.4.3. Importância Analítica

Esta tabela de fato é fundamental para responder questões estratégicas do CESB, permitindo análises como:

- **Análise de produtividade:** Comparar a produtividade final entre diferentes produtores, regiões e safras.
- **Avaliação de custos:** Identificar produtores e regiões mais eficientes em termos de custo de produção por hectare.
- **Análise de rentabilidade:** Avaliar a rentabilidade combinando produtividade, custo de produção e valor médio de venda.
- **Segmentação por porte:** Classificar propriedades por área cultivada/área agricultável para entender diferenças de desempenho entre pequenos, médios e grandes produtores.
- **Tendência temporal:** Monitorar evolução da produtividade, custos e rentabilidade ao longo das safras.

### 1.4.4. Exemplos de Perguntas Analíticas

A tabela `fato_inscricao`, em conjunto com dimensões de produtor, safra e região, permite responder perguntas como:

**Pergunta 1:** “Qual a produtividade média por hectare dos produtores entre 2016 e 2024?”

- **Resposta através das colunas:** `fato_inscricao.produtividade_final_sc_ha` + `dim_safra.ano` + `dim_produtor`

**Pergunta 2:** “Qual é o custo médio de produção por hectare em diferentes regiões?”

- **Resposta através das colunas:** `fato_inscricao.custo_producao_reais_ha` + `dim_regiao`

**Pergunta 3:** “Como varia a rentabilidade (valor médio de venda vs custo de produção) entre produtores?”

- **Resposta através das colunas:** `fato_inscricao.valor_medio_venda` + `fato_inscricao.custo_producao_reais_ha` + `dim_produtor`

Essas análises permitem ao CESB identificar tendências de manejo, correlacionar práticas com resultados e fornecer recomendações baseadas em dados para otimização da produção agrícola.

## 1.5. Entendimento da Tabela Fato: `fato_correcao_solo_gessagem`

**Origem dos dados:** A tabela `fato_correcao_solo_gessagem` é derivada da planilha original **03-Correcao_Solo_Gessagem_2016a2024** fornecida pelo parceiro CESB. Esta tabela representa as práticas específicas de correção de solo e aplicação de gesso realizadas pelos participantes, fornecendo informações detalhadas sobre as técnicas de condicionamento do solo empregadas em cada gleba.

### 1.5.1. Granularidade

**Cada registro representa as práticas de correção de solo e/ou aplicação de gesso realizadas em uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e as práticas podem variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações de manejo, produtividade e custos fiquem corretamente associadas à área específica de cada participante.

### 1.5.2. Medidas (Fatos Numéricos)

A tabela `Fato_Correcao_Solo_Gessagem` contém as seguintes medidas quantitativas:

- **`dose_calc_ton_ha`** (t/ha): Representa a dose de calcário aplicada por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa específica da prática de correção do solo. É fundamental para análises de correlação entre dosagem de calcário e produtividade, permitindo identificar práticas ótimas de correção do pH do solo.

- **`dose_gesso_ton_ha`** (t/ha): Representa a dose de gesso aplicada por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa específica da prática de correção do solo. É fundamental para análises de correlação entre dosagem de gesso e produtividade, permitindo identificar práticas ótimas de correção do pH do solo.

- **`profundidade_incorporacao_calcario_cm`** (cm): Representa a profundidade de incorporação do calcário no solo. Esta coluna foi classificada como fato por ser uma medida técnica específica que influencia diretamente a eficácia da correção do solo. Permite análises sobre a relação entre profundidade de incorporação e resultados produtivos.

- **`profundidade_incorporacao_gesso_cm`** (cm): Representa a profundidade de incorporação do gesso no solo. Esta coluna foi classificada como fato por ser uma medida técnica que afeta a eficácia da aplicação do gesso. Permite análises sobre práticas ótimas de incorporação.

### 1.5.3. Importância Analítica

Esta tabela de fato é fundamental para responder questões estratégicas do CESB, permitindo análises como:

- **Análise de eficácia da correção:** Identificar a relação entre doses de calcário/gesso e produtividade final.
- **Otimização de práticas:** Avaliar como diferentes profundidades de incorporação influenciam os resultados agronômicos.
- **Análise de tendências:** Acompanhar a evolução da adoção de calcário e gesso ao longo das safras.
- **Análise econômica:** Correlacionar custos de produção com práticas de correção do solo, possibilitando calcular retorno sobre investimento.
- **Benchmarking técnico:** Comparar estratégias de correção entre produtores, regiões e portes de propriedade.

### 1.5.4. Exemplos de Perguntas Analíticas

A tabela `Fato_Correcao_Solo_Gessagem` permite responder questões específicas do parceiro, como:

**Pergunta 1:** “Qual a quantidade média de gesso aplicada ao longo dos anos?”

- **Resposta através das colunas:** `fato_correcao_solo_gessagem.dose_gesso_ton_ha` + `dim_safra.ano`

**Pergunta 2:** “Qual a produtividade média em função da quantidade de gesso aplicada?”

- **Resposta através das colunas:** `fato_correcao_solo_gessagem.dose_gesso_ton_ha` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 3:** “Existe correlação entre a profundidade de incorporação do calcário e a produtividade final?”

- **Resposta através das colunas:** `fato_correcao_solo_gessagem.profundidade_incorporacao_calcario_cm` + `fato_inscricao.produtividade_final_sc_ha`

Essas análises permitem ao CESB identificar as melhores práticas de correção do solo, avaliar tendências de adoção de tecnologias e fornecer recomendações técnicas baseadas em dados para otimização da produção agrícola.

## 1.6. Entendimento da Tabela Fato: `fato_implantacao_agricola`

**Origem dos dados:** A tabela `fato_implantacao_agricola` é derivada da planilha original **04-Implantacao_Agricola_2016a2024** fornecida pelo parceiro CESB. Esta tabela representa as práticas específicas de implantação agrícola realizadas pelos participantes, fornecendo informações detalhadas sobre as técnicas de plantio e estabelecimento da cultura empregadas em cada gleba.

### 1.6.1. Granularidade

**Cada registro representa as práticas de implantação agrícola realizadas em uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e a implantação pode variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações de manejo, produtividade e custos fiquem corretamente associadas à área específica de cada participante.

### 1.6.2. Medidas (Fatos Numéricos)

A tabela `Fato_Implantacao_Agricola` contém as seguintes medidas quantitativas:

- **`populacao_almejadas_plantas_ha`** (plantas/ha): Representa a população de plantas almejada por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa específica do planejamento de plantio. É fundamental para análises de correlação entre densidade de plantio e produtividade, permitindo identificar populações ótimas para diferentes condições.

- **`quantidade_sementes_kg_ha`** (kg/ha): Representa a quantidade de sementes utilizadas por hectare. Esta coluna foi classificada como fato por quantificar o insumo semente aplicado na implantação. É essencial para análises de eficiência no uso de sementes e correlação com estabelecimento da cultura.

- **`espacamento_entre_linhas_cm`** (cm): Representa o espaçamento entre as linhas de plantio. Esta coluna foi classificada como fato por ser uma medida técnica específica que influencia diretamente o arranjo espacial das plantas e, consequentemente, a produtividade.

- **`profundidade_semeadura`** (cm): Representa a profundidade de semeadura das sementes. Esta coluna foi classificada como fato por ser uma medida crítica para o estabelecimento adequado da cultura, influenciando diretamente a germinação e desenvolvimento inicial das plantas.

- **`abertura_de_sulco`** (categoria específica): Representa a abertura do sulco para plantio. Esta coluna foi classificada como fato por representar uma especificação técnica mensurável que afeta o posicionamento das sementes no solo.

- **`profundidade_fertilizante`** (cm): Representa a profundidade de aplicação do fertilizante durante o plantio. Esta coluna foi classificada como fato por ser uma medida técnica que influencia a disponibilidade de nutrientes para as plantas e, consequentemente, a produtividade.

- **`velocidade_semeadura_km_ha`** (km/h): Representa a velocidade de operação durante a semeadura. Esta coluna foi classificada como fato por ser uma medida operacional que pode afetar a qualidade do plantio e a uniformidade de distribuição das sementes.

### 1.6.3. Importância Analítica

Esta tabela de fato é fundamental para responder questões estratégicas do CESB, permitindo análises como:

- **Análise de densidade ótima:** Avaliar a relação entre população de plantas (ou sementes aplicadas) e produtividade final.
- **Otimização de práticas de plantio:** Identificar as profundidades de semeadura, fertilizante e espaçamento entre linhas mais eficazes para diferentes condições.
- **Análise de eficiência operacional:** Medir o efeito da velocidade de semeadura e da abertura de sulco sobre a uniformidade e qualidade do plantio.
- **Análise econômica:** Correlacionar insumos de plantio (sementes, profundidade de fertilizante) com custos de produção e retorno.
- **Benchmarking técnico:** Comparar práticas de implantação agrícola entre produtores, regiões e safras para identificar padrões vencedores.

### 1.6.4. Exemplos de Perguntas Analíticas

A tabela `Fato_Implantacao_Agricola` permite responder questões específicas do parceiro, como:

**Pergunta 1:** “Qual a média de produtividade em função da profundidade de aplicação de fertilizantes ao longo das safras?”

- **Resposta através das colunas:** `fato_implantacao_agricola.profundidade_fertilizante` + `fato_inscricao.produtividade_final_sc_ha` + `dim_safra.ano`

**Pergunta 2:** “Existe correlação entre a população de plantas almejada e a produtividade final obtida?”

- **Resposta através das colunas:** `fato_implantacao_agricola.populacao_almejadas_plantas_ha` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 3:** “Como o espaçamento entre linhas influencia a produtividade em diferentes regiões?”

- **Resposta através das colunas:** `fato_implantacao_agricola.espacamento_entre_linhas_cm` + `fato_inscricao.produtividade_final_sc_ha` + `dim_regiao`

Essas análises permitem ao CESB identificar as melhores práticas de implantação agrícola, otimizar técnicas de plantio e fornecer recomendações técnicas baseadas em dados para maximização da produtividade e eficiência econômica.

## 1.7. Entendimento da Tabela Fato: `fato_tratamento_semente`

**Origem dos dados:** A tabela `fato_tratamento_semente` é derivada da planilha original **05-TS_2016a2024** fornecida pelo parceiro CESB.
Esta tabela representa as informações relacionadas às práticas de Tratamento de Sementes (TS) realizadas nas glebas inscritas no Desafio CESB, incluindo detalhes de produtos, dosagens, custos e resultados finais em produtividade.
Ela permite analisar o impacto dessa prática na performance final das lavouras, assim como identificar padrões e oportunidades de melhoria.

### 1.7.1. Granularidade

**Cada registro representa a realização de tratamento de sementes em uma gleba inscrita, por um produtor específico, em uma safra determinada.**

Um participante pode ter mais de uma gleba inscrita, e cada gleba pode ter registros distintos para tratamento de sementes. Essa granularidade possibilita análises detalhadas de cada evento de tratamento de sementes, permitindo correlações diretas com custos e produtividade.

### 1.7.2. Medidas (Fatos Numéricos)

A tabela `fato_tratamento_semente` contém as seguintes medidas quantitativas:

- **`dose`** (a unidade de medida depende de `dim_tratamento_semente.unidade`): Representa a dose de produto aplicada por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa específica da prática de correção do solo. É fundamental para análises de correlação entre doses de produto e produtividade, permitindo identificar doses ótimas de produto para diferentes condições.

### 1.7.3. Importância Analítica

Esta tabela de fato é fundamental para responder questões estratégicas do CESB, permitindo análises como:

- **Análise de eficiência técnica:** Correlacionar diferentes produtos e doses aplicadas com a produtividade final.
- **Otimização de doses:** Identificar quantidades ótimas de tratamento de sementes para diferentes condições de solo, clima e safra.
- **Análise de custos:** Avaliar o impacto econômico das estratégias de tratamento de sementes no custo de produção por hectare.
- **Adoção de práticas:** Monitorar a evolução do uso de TS ao longo dos anos e por região.
- **Benchmarking técnico:** Comparar práticas de tratamento de sementes entre produtores, regiões e safras.

### 1.7.4. Exemplos de Perguntas Analíticas

A tabela `fato_tratamento_semente`, em conjunto com `fato_inscricao` (produtividade, custo) e dimensões (`dim_produto_tratamento`, `dim_regiao`, `dim_safra`), permite responder questões como:

**Pergunta 1:** “Qual a média de produtividade final em função dos diferentes produtos de tratamento de sementes utilizados?”

- **Resposta através das colunas:** `fato_tratamento_semente.dose` + `dim_tratamento_semente.produto` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 2:** “Como a dose de tratamento de sementes aplicada influencia a produtividade final?”

- **Resposta através das colunas:** `fato_tratamento_semente.dose` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 3:** “Existe relação entre o tipo de tratamento (inseticida, fungicida, biológico, combinado) e a produtividade final?”

- **Resposta através das colunas:** `dim_tratamento_semente.tipo` + `fato_inscricao.produtividade_final_sc_ha`

Essas análises permitem ao CESB identificar as melhores práticas de tratamento de sementes, otimizar programas de proteção de plantas e fornecer recomendações técnicas baseadas em dados para maximização da produtividade e eficiência econômica.

## 1.8. Entendimento da Tabela Fato: `fato_adubacao`

**Origem dos dados:** A tabela `fato_adubacao` é derivada da planilha original **06-Adubacao_2016a2024** fornecida pelo parceiro CESB. Esta tabela representa as práticas específicas de adubação realizadas pelos participantes, fornecendo informações detalhadas sobre a aplicação de nutrientes e fertilizantes empregadas em cada gleba.

### 1.8.1. Granularidade

**Cada registro representa uma aplicação de adubação realizada em uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e as práticas de adubação podem variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações de nutrientes aplicados, produtividade e custos fiquem corretamente associadas à área específica de cada participante.

### 1.8.2. Medidas (Fatos Numéricos)

A tabela `fato_adubacao` contém as seguintes medidas quantitativas:

- **`nitrogenio`** (kg/ha): Representa a quantidade de nitrogênio aplicada por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa específica da aplicação de nitrogênio. É fundamental para análises de correlação entre aplicação de nitrogênio e produtividade, permitindo identificar doses ótimas de nitrogênio para diferentes condições.

- **`fosforo`** (kg/ha): Representa a quantidade de fósforo aplicada por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa específica da aplicação de fósforo. É fundamental para análises de correlação entre aplicação de fósforo e produtividade, permitindo identificar doses ótimas de fósforo para diferentes condições.

- **`potassio`** (kg/ha): Representa a quantidade de potássio aplicada por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa específica da aplicação de potássio. É fundamental para análises de correlação entre aplicação de potássio e produtividade, permitindo identificar doses ótimas de potássio para diferentes condições.

- **`outros_nutrientes`** (kg/ha): Representa a quantidade de outros nutrientes aplicada por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa específica da aplicação de outros nutrientes. É fundamental para análises de correlação entre aplicação de outros nutrientes e produtividade, permitindo identificar doses ótimas de outros nutrientes para diferentes condições.

- **`dose`** (a unidade de medida depende de `dim_adubacao.unidade`): Representa a dose de produto aplicada por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa específica da aplicação de produto. É fundamental para análises de correlação entre aplicação de produto e produtividade, permitindo identificar doses ótimas de produto para diferentes condições.

- **`dias_antes_semeadura`** (dias): Representa o número de dias antes da semeadura em que a adubação foi realizada. Esta coluna foi classificada como fato por ser uma medida temporal que influencia a disponibilidade de nutrientes para as plantas no momento adequado.

- **`dias_apos_semeadura`** (dias): Representa o número de dias após a semeadura em que a adubação foi realizada. Esta coluna foi classificada como fato por ser uma medida temporal que influencia a disponibilidade de nutrientes para as plantas no momento adequado.

### 1.8.3. Importância Analítica

Esta tabela de fato é fundamental para responder questões estratégicas do CESB, permitindo análises como:

- **Análise de eficiência nutricional:** Correlação entre aplicação de nutrientes específicos e produtividade final
- **Otimização de doses:** Identificação das quantidades ótimas de NPK para diferentes condições
- **Análise de timing:** Avaliação do impacto do momento de aplicação na eficácia dos fertilizantes
- **Análise econômica:** Avaliação do retorno sobre investimento em diferentes estratégias de adubação
- **Benchmarking nutricional:** Comparação de diferentes programas de adubação entre produtores

### 1.8.4. Exemplos de Perguntas Analíticas

A tabela `fato_adubacao`, em conjunto com `fato_inscricao` (produtividade, custos) e dimensões de região e safra, permite responder questões como:

**Pergunta 1:** “Qual a produtividade média em função das doses aplicadas de nitrogênio, fósforo e potássio?”

- **Resposta através das colunas:** `fato_adubacao.nitrogenio` + `fato_adubacao.fosforo` + `fato_adubacao.potassio` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 2:** “Como o momento de aplicação (dias antes ou após a semeadura) influencia a produtividade final?”

- **Resposta através das colunas:** `fato_adubacao.dias_antes_semeadura` + `fato_adubacao.dias_apos_semeadura` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 3:** “Existe relação entre os custos de produção e as diferentes doses totais de fertilizantes aplicadas?”

- **Resposta através das colunas:** `fato_adubacao.dose` + `fato_inscricao.custo_producao_reais_ha`

Essas análises permitem ao CESB identificar as melhores práticas de adubação, otimizar programas nutricionais e fornecer recomendações técnicas baseadas em dados para maximização da eficiência nutricional e econômica da produção agrícola.

## 1.9. Entendimento da Tabela Fato: `fato_agroquimicos`

**Origem dos dados:** A tabela `fato_agroquimicos` é derivada da planilha original **07-Agroquimicos_2016a2024** fornecida pelo parceiro CESB. Esta tabela representa as práticas específicas de aplicação de agroquímicos realizadas pelos participantes, fornecendo informações detalhadas sobre o uso de defensivos agrícolas e suas características de aplicação em cada gleba.

### 1.9.1. Granularidade

**Cada registro representa uma aplicação de agroquímico realizada em uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e a quantidade, tipo e modo de aplicação de agroquímicos podem variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações de aplicação, produtividade e custos fiquem corretamente associadas à área específica de cada participante.

### 1.9.2. Medidas (Fatos Numéricos)

A tabela `fato_agroquimicos` contém as seguintes medidas quantitativas:

- **`nr_aplicacao`** (número total de aplicações): Representa o número total de aplicações de agroquímicos realizadas na gleba. Esta coluna foi classificada como fato por representar uma medida quantitativa específica da intensidade de uso de defensivos. É fundamental para análises de correlação entre frequência de aplicação e produtividade, permitindo identificar estratégias ótimas de manejo fitossanitário.

- **`ph_calda`** (pH da calda): Representa o pH da calda de aplicação dos agroquímicos. Esta coluna foi classificada como fato por ser uma medida técnica quantitativa que influencia diretamente a eficácia dos produtos aplicados. É essencial para análises de qualidade de aplicação e correlação com eficiência dos tratamentos.

- **`volume_calda_l_ha`** (litros/ha): Representa o volume de calda aplicado por hectare. Esta coluna foi classificada como fato por quantificar o volume de aplicação, sendo uma medida crítica para a eficácia dos tratamentos fitossanitários e para análises de eficiência operacional.

- **`dose`** (a unidade de medida depende de `dim_agroquimico.unidade`): Representa a dose de produto aplicada por hectare. Esta coluna foi classificada como fato por representar uma medida quantitativa específica da aplicação de produto. É fundamental para análises de correlação entre aplicação de produto e produtividade, permitindo identificar doses ótimas de produto para diferentes condições.

### 1.9.3. Importância Analítica

Esta tabela de fato é fundamental para responder questões estratégicas do CESB, permitindo análises como:

- **Análise de eficácia fitossanitária:** Correlacionar o número de aplicações e doses de agroquímicos com a produtividade final.
- **Otimização de doses:** Identificar quantidades ótimas de defensivos para diferentes regiões, culturas e condições de cultivo.
- **Análise de qualidade de aplicação:** Avaliar o impacto do pH da calda e do volume aplicado na eficiência do tratamento.
- **Análise econômica:** Relacionar custos de produção com intensidade e características das aplicações.
- **Benchmarking fitossanitário:** Comparar diferentes estratégias de uso de agroquímicos entre produtores, regiões e safras.

### 1.9.4. Exemplos de Perguntas Analíticas

A tabela `fato_agroquimicos` permite responder questões específicas do parceiro, como:

**Pergunta 1:** “Existe correlação entre o número de aplicações de agroquímicos e a produtividade final?”

- **Resposta através das colunas:** `fato_agroquimicos.nr_aplicacao` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 2:** “Como o pH da calda influencia a produtividade em diferentes classes de agroquímicos?”

- **Resposta através das colunas:** `fato_agroquimicos.ph_calda` + `dim_agroquimico.classe` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 3:** “Qual é a relação entre volume de calda aplicado e custo de produção por região?”

- **Resposta através das colunas:** `fato_agroquimicos.volume_calda_l_ha` + `fato_inscricao.custo_producao_reais_ha` + `dim_regiao`

Essas análises permitem ao CESB identificar as melhores práticas de proteção fitossanitária, otimizar programas de aplicação de defensivos e fornecer recomendações técnicas baseadas em dados para maximização da eficiência no controle de pragas, doenças e plantas daninhas, sempre considerando aspectos econômicos e ambientais.

## 1.10. Entendimento da Tabela Fato: `fato_plantadeira`

**Origem dos dados:** A tabela `fato_plantadeira` é derivada da planilha original **08-Tecnologia_2016a2024** fornecida pelo parceiro CESB. Esta tabela representa as práticas específicas de plantio realizadas pelos participantes, fornecendo informações detalhadas sobre as especificações técnicas dos equipamentos de plantio empregados em cada gleba.

### 1.10.1. Granularidade

**Cada registro representa as especificações técnicas de um equipamento de plantio utilizado em uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e o conjunto de equipamentos e tecnologias aplicados pode variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações sobre tecnologia, produtividade e custos fiquem corretamente associadas à área específica de cada participante.

### 1.10.2. Medidas (Fatos Numéricos)

A tabela `fato_plantadeira` contém as seguintes medidas quantitativas:

- **`numero_linhas`** (linhas): Representa o número de linhas da plantadeira utilizada. Esta coluna foi classificada como fato por representar uma medida quantitativa específica da capacidade operacional do equipamento de plantio. É fundamental para análises de correlação entre capacidade de plantio e produtividade, permitindo identificar configurações ótimas de equipamentos.

- **`abertura_de_sulco`** (categoria específica): Representa a abertura do sulco para plantio. Esta coluna foi classificada como fato por representar uma especificação técnica mensurável que afeta o posicionamento das sementes no solo.

- **`velocidade_plantadeira_km_h`** (km/h): Representa a velocidade operacional da plantadeira. Esta coluna foi classificada como fato por ser uma especificação técnica mensurável que influencia diretamente a qualidade do plantio e a capacidade de trabalho do equipamento. É fundamental para análises de correlação entre velocidade da plantadeira e produtividade, permitindo identificar configurações ótimas de plantadeiras.

- **`potencia_trator_cv`** (CV): Representa a potência do trator utilizado com a plantadeira. Esta coluna foi classificada como fato por quantificar a capacidade de tração disponível, sendo essencial para análises de adequação de equipamentos e eficiência operacional.

### 1.10.3. Importância Analítica

A tabela `fato_plantadeira` é fundamental para compreender como as características técnicas dos equipamentos de plantio influenciam a produtividade e a eficiência operacional no Desafio CESB. Ela permite:

- **Análise de capacidade operacional:** Avaliar como o número de linhas da plantadeira impacta a velocidade de trabalho e a eficiência do plantio.
- **Qualidade do plantio:** Correlacionar abertura de sulco e velocidade da plantadeira com uniformidade de estabelecimento da cultura e produtividade final.
- **Adequação de equipamentos:** Analisar a relação entre a potência do trator e o desempenho operacional da plantadeira em diferentes condições de gleba.
- **Benchmarking tecnológico:** Comparar diferentes configurações de equipamentos utilizados por produtores e regiões.
- **Análise econômica:** Relacionar configurações de máquinas com custos operacionais e retorno produtivo.

### 1.10.4. Exemplos de Perguntas Analíticas

A tabela `fato_plantadeira` permite responder questões específicas do parceiro, como:

**Pergunta 1:** “Existe correlação entre o número de linhas da plantadeira e a produtividade final?”

- **Resposta através das colunas:** `fato_plantadeira.numero_linhas` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 2:** “Como a velocidade da plantadeira influencia a produtividade em diferentes regiões?”

- **Resposta através das colunas:** `fato_plantadeira.velocidade_plantadeira_km_h` + `fato_inscricao.produtividade_final_sc_ha` + `dim_regiao`

**Pergunta 3:** “Qual a relação entre a potência do trator e os custos de produção por hectare?”

- **Resposta através das colunas:** `fato_plantadeira.potencia_trator_cv` + `fato_inscricao.custo_producao_reais_ha`

Essas análises permitem ao CESB identificar as melhores práticas de plantio, otimizar configurações de equipamentos e fornecer recomendações técnicas baseadas em dados para maximização da produtividade e eficiência operacional.

## 1.11. Entendimento da Tabela Fato: `fato_pulverizador`

**Origem dos dados:** A tabela `fato_pulverizador` é derivada da planilha original **09-Tecnologia_2016a2024** fornecida pelo parceiro CESB. Esta tabela representa as práticas específicas de aplicação de agroquímicos realizadas pelos participantes, fornecendo informações detalhadas sobre as especificações técnicas dos equipamentos de pulverização empregados em cada gleba.

### 1.11.1. Granularidade

**Cada registro representa as especificações técnicas de um equipamento de pulverização utilizado em uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e o conjunto de equipamentos e tecnologias aplicados pode variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações sobre tecnologia, produtividade e custos fiquem corretamente associadas à área específica de cada participante.

### 1.11.2. Medidas (Fatos Numéricos)

A tabela `fato_pulverizador` contém as seguintes medidas quantitativas:

- **`pulverizador_comprimento_barra_m`** (m): Representa o comprimento da barra do pulverizador utilizada. Esta coluna foi classificada como fato por representar uma medida quantitativa da capacidade operacional do equipamento de aplicação, influenciando diretamente a eficiência das operações de pulverização.

- **`pulverizador_velocidade_km_h`** (km/h): Representa a velocidade operacional do pulverizador utilizada. Esta coluna foi classificada como fato por ser uma medida operacional crítica que afeta a qualidade da aplicação de defensivos e a capacidade de trabalho.

- **`pulverizador_volume_tanque_l`** (litros): Representa o volume do tanque do pulverizador utilizado. Esta coluna foi classificada como fato por quantificar a capacidade de armazenamento de calda, sendo importante para análises de autonomia operacional e planejamento logístico.

### 1.11.3. Importância Analítica

A tabela `fato_pulverizador` é fundamental para compreender como as características técnicas dos equipamentos de pulverização influenciam a eficiência operacional, a qualidade da aplicação de defensivos e os resultados econômicos. Ela permite:

- **Análise de capacidade operacional:** Avaliar como o comprimento da barra e o volume do tanque impactam a eficiência e a autonomia de pulverização.
- **Qualidade da aplicação:** Correlacionar a velocidade de pulverização com a eficácia de controle de pragas/doenças e a produtividade final.
- **Eficiência logística:** Medir a relação entre capacidade do tanque e necessidade de reabastecimento, otimizando o tempo de operação.
- **Benchmarking tecnológico:** Comparar diferentes configurações de pulverizadores utilizados por produtores, regiões e safras.
- **Análise econômica:** Relacionar especificações de pulverizadores com custos de produção e retorno econômico.

### 1.11.4. Exemplos de Perguntas Analíticas

A tabela `fato_pulverizador` permite responder questões específicas do parceiro, como:

**Pergunta 1:** “Existe correlação entre o comprimento da barra do pulverizador e a produtividade final?”

- **Resposta através das colunas:** `fato_pulverizador.pulverizador_comprimento_barra_m` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 2:** “Como a velocidade de pulverização influencia a produtividade em diferentes regiões?”

- **Resposta através das colunas:** `fato_pulverizador.pulverizador_velocidade_km_h` + `fato_inscricao.produtividade_final_sc_ha` + `dim_regiao`

**Pergunta 3:** “Qual a relação entre o volume do tanque do pulverizador e os custos operacionais por hectare?”

- **Resposta através das colunas:** `fato_pulverizador.pulverizador_volume_tanque_l` + `fato_inscricao.custo_producao_reais_ha`

Essas análises permitem ao CESB identificar as melhores práticas de aplicação de agroquímicos, otimizar configurações de equipamentos e fornecer recomendações técnicas baseadas em dados para maximização da eficiência e produtividade.

## 1.12. Entendimento da Tabela Fato: `fato_colhedora`

**Origem dos dados:** A tabela `fato_colhedora` é derivada da planilha original **10-Tecnologia_2016a2024** fornecida pelo parceiro CESB. Esta tabela representa as práticas específicas de colheita realizadas pelos participantes, fornecendo informações detalhadas sobre as especificações técnicas dos equipamentos de colheita empregados em cada gleba.

### 1.12.1. Granularidade

**Cada registro representa as especificações técnicas de um equipamento de colheita utilizado em uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e o conjunto de equipamentos e tecnologias aplicados pode variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações sobre tecnologia, produtividade e custos fiquem corretamente associadas à área específica de cada participante.

### 1.12.2. Medidas (Fatos Numéricos)

A tabela `fato_colhedora` contém as seguintes medidas quantitativas:

- **`volume_tanque_graneleiro_l`** (litros): Representa o volume do tanque graneleiro da colhedora utilizado. Esta coluna foi classificada como fato por quantificar a capacidade de armazenamento de grãos, influenciando a eficiência operacional da colheita.

- **`largura_plataforma_pes`** (pés): Representa a largura da plataforma de corte da colhedora utilizada. Esta coluna foi classificada como fato por quantificar a capacidade de trabalho do equipamento de colheita, sendo fundamental para análises de eficiência operacional.

- **`velocidade_colhedora_km_h`** (km/h): Representa a velocidade operacional da colhedora utilizada. Esta coluna foi classificada como fato por ser uma medida operacional que afeta diretamente a qualidade da colheita e a capacidade de trabalho do equipamento.

### 1.12.3. Importância Analítica

A tabela `fato_colhedora` é fundamental para compreender como as características técnicas dos equipamentos de colheita influenciam a eficiência operacional, a qualidade da colheita e os resultados econômicos. Ela permite:

- **Análise de capacidade operacional:** Avaliar como o volume do tanque graneleiro e a largura da plataforma impactam a autonomia e a velocidade da colheita.
- **Qualidade da colheita:** Correlacionar a velocidade da colhedora com perdas de colheita e produtividade efetiva.
- **Eficiência logística:** Entender como a capacidade de armazenamento reduz o tempo de paradas para descarga e melhora a eficiência da operação.
- **Benchmarking tecnológico:** Comparar diferentes configurações de colhedoras utilizadas por produtores e regiões.
- **Análise econômica:** Relacionar configurações de colhedoras com custos de colheita e retorno produtivo.

### 1.12.4. Exemplos de Perguntas Analíticas

A tabela `fato_colhedora` permite responder questões específicas do parceiro, como:

**Pergunta 1:** “Existe correlação entre a largura da plataforma da colhedora e a produtividade final?”

- **Resposta através das colunas:** `fato_colhedora.largura_plataforma_pes` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 2:** “Como a velocidade operacional da colhedora influencia as perdas de colheita?”

- **Resposta através das colunas:** `fato_colhedora.velocidade_colhedora_km_h` + `fato_auditoria.perda_colheita_sc_ha`

**Pergunta 3:** “Qual a relação entre o volume do tanque graneleiro e os custos de colheita por hectare?”

- **Resposta através das colunas:** `fato_colhedora.volume_tanque_graneleiro_l` + `fato_inscricao.custo_producao_reais_ha`

Essas análises permitem ao CESB identificar as melhores práticas de colheita, otimizar configurações de equipamentos e fornecer recomendações técnicas baseadas em dados para maximização da eficiência e produtividade.

## 1.13. Entendimento da Tabela Fato: `fato_historico_produtividade`

**Origem dos dados:** A tabela `fato_historico_produtividade` é derivada da planilha original **09a-Colheita_Custos_2016a2024** fornecida pelo parceiro CESB. Esta tabela representa o histórico de produtividade de cada gleba, fornecendo informações detalhadas sobre as produtividades obtidas em cada safra.

### 1.13.1. Granularidade

**Cada registro representa as produtividades obtidas em uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e o conjunto de produtividades obtidas pode variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações sobre produtividade fiquem corretamente associadas à área específica de cada participante.

### 1.13.2. Medidas (Fatos Numéricos)

A tabela `fato_historico_produtividade` contém as seguintes medidas quantitativas:

- **`produtividade_media_retrasada_kg_ha`** (kg/ha): Representa a produtividade média obtida em uma gleba em determinada safra, considerando a data de colheita. Esta coluna foi classificada como fato por representar uma medida quantitativa da produtividade final, sendo fundamental para análises de produtividade e eficiência operacional.

- **`produtividade_media_passada_kg_ha`** (kg/ha): Representa a produtividade média obtida em uma gleba em determinada safra, considerando a data de colheita. Esta coluna foi classificada como fato por representar uma medida quantitativa da produtividade final, sendo fundamental para análises de produtividade e eficiência operacional.

- **`produtividade_media_atual_kg_ha`** (kg/ha): Representa a produtividade média obtida em uma gleba em determinada safra, considerando a data de colheita. Esta coluna foi classificada como fato por representar uma medida quantitativa da produtividade final, sendo fundamental para análises de produtividade e eficiência operacional.

### 1.13.3. Importância Analítica

A tabela `fato_historico_produtividade` é fundamental para compreender como as produtividades obtidas em diferentes safras influenciam a produtividade final e os resultados econômicos. Ela permite:

- **Análise temporal:** Acompanhar a evolução da produtividade das glebas em diferentes safras, comparando resultados passados, retrasados e atuais.
- **Identificação de tendências:** Detectar padrões de crescimento, estabilidade ou queda de produtividade em propriedades e regiões.
- **Benchmarking histórico:** Comparar o histórico de produtividade entre produtores, regiões e portes de propriedade.
- **Análise de consistência:** Avaliar a estabilidade da produtividade ao longo dos anos como indicador de resiliência e eficiência do manejo.
- **Correlação com práticas:** Relacionar ganhos ou perdas de produtividade com mudanças em práticas de manejo registradas em outros fatos (ex.: adubação, correção de solo, plantio).

### 1.13.4. Exemplos de Perguntas Analíticas

A tabela `fato_historico_produtividade` permite responder questões específicas do parceiro, como:

**Pergunta 1:** “Como evoluiu a produtividade média das glebas nos últimos três ciclos (retrasado, passado e atual)?”

- **Resposta através das colunas:** `fato_historico_produtividade.produtividade_media_retrasada_kg_ha` + `fato_historico_produtividade.produtividade_media_passada_kg_ha` + `fato_historico_produtividade.produtividade_media_atual_kg_ha`

**Pergunta 2:** “Quais produtores apresentaram maior crescimento de produtividade entre as últimas duas safras?”

- **Resposta através das colunas:** `fato_historico_produtividade.produtividade_media_passada_kg_ha` + `fato_historico_produtividade.produtividade_media_atual_kg_ha` + `dim_produtor`

**Pergunta 3:** “Quais regiões mantêm maior estabilidade de produtividade ao longo do tempo?”

- **Resposta através das colunas:** `fato_historico_produtividade.produtividade_media_retrasada_kg_ha` + `fato_historico_produtividade.produtividade_media_passada_kg_ha` + `fato_historico_produtividade.produtividade_media_atual_kg_ha` + `dim_regiao`

Essas análises permitem ao CESB identificar as melhores práticas de colheita, otimizar configurações de equipamentos e fornecer recomendações técnicas baseadas em dados para maximização da eficiência e produtividade.

## 1.14. Entendimento da Tabela Fato: `fato_medicao`

**Origem dos dados:** A tabela `fato_medicao` é derivada da planilha original **ADICIONAR** fornecida pelo parceiro CESB. Esta tabela representa as medições agronômicas realizadas em cada gleba, fornecendo informações detalhadas sobre as características da cultura e do solo.

### 1.14.1. Granularidade

**Cada registro representa as medições agronômicas realizadas em uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e o conjunto de medições agronômicas aplicadas pode variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações sobre medições agronômicas fiquem corretamente associadas à área específica de cada participante.

### 1.14.2. Medidas (Fatos Numéricos)

A tabela `fato_medicao` contém as seguintes medidas quantitativas:

- **`populacao_plantas_calculada_ha`** (plantas/ha): Representa a população de plantas calculada por hectare. Esta coluna foi classificada como fato por quantificar o estabelecimento efetivo da cultura, sendo essencial para análises de correlação entre stand de plantas e produtividade.

- **`media_vagens_planta`** (vagens/planta): Representa a média de vagens por planta. Esta coluna foi classificada como fato por representar um componente produtivo mensurável que influencia diretamente a produtividade final.

- **`graos_por_vagem_01, graos_por_vagem_02, graos_por_vagem_03`** (grãos/vagem): Representam o número de grãos por vagem em uma medição específica. Esta coluna foi classificada como fato por quantificar um componente produtivo específico que influencia diretamente a produtividade final.

- **`media_stand_plantas`** (plantas/ha): Representa a média de plantas por hectare. Esta coluna foi classificada como fato por representar um componente produtivo mensurável que influencia diretamente a produtividade final.

- **`media_altura_plantas`** (cm): Representa a média de altura das plantas. Esta coluna foi classificada como fato por representar um componente produtivo mensurável que influencia diretamente a produtividade final.

- **`media_insercao_primeira_vagem`** (cm): Representa a média de inserção da primeira vagem. Esta coluna foi classificada como fato por representar um componente produtivo mensurável que influencia diretamente a produtividade final.

### 1.14.3. Importância Analítica

A tabela `fato_medicao` é fundamental para compreender como as medições agronômicas realizadas em cada gleba influenciam a produtividade final e os resultados econômicos. Ela permite:

- **Análise de stand de plantas:** Correlacionar a população de plantas calculada/efetiva com os resultados de produtividade.
- **Componentes de rendimento:** Avaliar como variáveis como número de vagens por planta, grãos por vagem e altura das plantas impactam diretamente a produtividade.
- **Eficiência de implantação:** Medir a diferença entre população planejada (implantação) e população efetiva (medição) para identificar falhas de estabelecimento.
- **Benchmarking fisiológico:** Comparar indicadores agronômicos entre regiões, safras e práticas de manejo.
- **Correlação com práticas de manejo:** Relacionar os componentes de rendimento com decisões registradas em outros fatos (ex.: adubação, tratamento de sementes, espaçamento de plantio).

### 1.14.4. Exemplos de Perguntas Analíticas

A tabela `fato_medicao` permite responder questões específicas do parceiro, como:

**Pergunta 1:** “Qual a relação entre a população efetiva de plantas e a produtividade final?”

- **Resposta através das colunas:** `fato_medicao.populacao_plantas_calculada_ha` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 2:** “Como a média de vagens por planta e o número de grãos por vagem influenciam a produtividade?”

- **Resposta através das colunas:** `fato_medicao.media_vagens_planta` + `fato_medicao.graos_por_vagem_01/02/03` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 3:** “Existe correlação entre a altura das plantas e a inserção da primeira vagem com a produtividade final?”

- **Resposta através das colunas:** `fato_medicao.media_altura_plantas` + `fato_medicao.media_insercao_primeira_vagem` + `fato_inscricao.produtividade_final_sc_ha`

Essas análises permitem ao CESB identificar as melhores práticas de colheita, otimizar configurações de equipamentos e fornecer recomendações técnicas baseadas em dados para maximização da eficiência e produtividade.

## 1.15. Entendimento da Tabela Fato: `fato_sementes`

**Origem dos dados:** A tabela `fato_sementes` é derivada da planilha original **09a-Colheita_Custos_2016a2024** fornecida pelo parceiro CESB. Esta tabela representa as sementes utilizadas em cada gleba, fornecendo informações detalhadas sobre as características das sementes utilizadas.

### 1.15.1. Granularidade

**Cada registro representa as sementes utilizadas em uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e o conjunto de sementes utilizadas pode variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações sobre sementes fiquem corretamente associadas à área específica de cada participante.

### 1.15.2. Medidas (Fatos Numéricos)

A tabela `fato_sementes` contém as seguintes medidas quantitativas:

- **`peso_fator_01, peso_fator_02, peso_fator_03`** (kg): Representam o peso de cada fator de semente utilizado em uma gleba em determinada safra. Esta coluna foi classificada como fato por representar uma medida quantitativa da quantidade de sementes utilizadas, sendo fundamental para análises de correlação entre quantidade de sementes utilizadas e produtividade.

### 1.15.3. Importância Analítica

A tabela `fato_sementes` é fundamental para compreender como as sementes utilizadas em cada gleba influenciam a produtividade final e os resultados econômicos. Ela permite:

- **Análise de eficiência de uso de sementes:** Correlacionar o peso total de sementes aplicadas com a produtividade final obtida.
- **Comparação de práticas de semeadura:** Entender variações no uso de sementes entre produtores, regiões e safras.
- **Otimização de insumos:** Identificar se há excesso ou insuficiência no uso de sementes em relação ao stand efetivo de plantas (cruzando com fato_medicao).
- **Benchmarking agronômico:** Comparar estratégias de semeadura (densidade, fatores de semente) entre produtores de diferentes portes.
- **Análise econômica:** Relacionar o volume de sementes utilizado com os custos de produção e rentabilidade.

### 1.15.4. Exemplos de Perguntas Analíticas

A tabela `fato_sementes` permite responder questões específicas do parceiro, como:

**Pergunta 1:** “Qual a relação entre a quantidade de sementes utilizadas e a produtividade final?”

- **Resposta através das colunas:** `fato_sementes.peso_fator_01/02/03` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 2:** “Como variam os custos de produção em função do volume de sementes aplicadas?”

- **Resposta através das colunas:** `fato_sementes.peso_fator_01/02/03` + `fato_inscricao.custo_producao_reais_ha`

**Pergunta 3:** “Existe diferença no uso de sementes entre regiões e safras?”

- **Resposta através das colunas:** `fato_sementes.peso_fator_01/02/03` + `dim_regiao` + `dim_safra`

Essas análises permitem ao CESB identificar as melhores práticas de uso de sementes, otimizar configurações de equipamentos e fornecer recomendações técnicas baseadas em dados para maximização da eficiência e produtividade.

## 1.16. Entendimento da Tabela Fato: `fato_pesagem`

**Origem dos dados:** A tabela `fato_pesagem` é derivada da planilha original **09a-Colheita_Custos_2016a2024** fornecida pelo parceiro CESB. Esta tabela representa as pesagens realizadas em cada gleba, fornecendo informações detalhadas sobre as características das pesagens realizadas.

### 1.16.1. Granularidade

**Cada registro representa as pesagens realizadas em uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e o conjunto de pesagens realizadas pode variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações sobre pesagens fiquem corretamente associadas à área específica de cada participante.

### 1.16.2. Medidas (Fatos Numéricos)

A tabela `fato_pesagem` contém as seguintes medidas quantitativas:

- **`peso_mil_graos_afericao_media_kg`** (kg): Representa o peso médio de 1000 grãos em uma gleba em determinada safra. Esta coluna foi classificada como fato por representar uma medida quantitativa da quantidade de grãos pesados, sendo fundamental para análises de correlação entre peso de grãos e produtividade.

### 1.16.3. Importância Analítica

A tabela `fato_pesagem` é fundamental para compreender como as pesagens realizadas em cada gleba influenciam a produtividade final e os resultados econômicos. Ela permite:

- **Análise de qualidade dos grãos:** Correlacionar o peso de mil grãos com a produtividade final e o potencial de comercialização.
- **Benchmarking produtivo:** Comparar diferenças no peso médio de mil grãos entre produtores, regiões e safras.
- **Correlação com práticas de manejo:** Relacionar variações no peso de grãos com técnicas de adubação, tratamento de sementes e práticas de manejo.
- **Indicador de eficiência:** Avaliar o peso de grãos como proxy de eficiência fisiológica da cultura (enchimento de grãos).
- **Análise temporal:** Acompanhar a evolução do peso médio de mil grãos ao longo das safras.

### 1.16.4. Exemplos de Perguntas Analíticas

A tabela `fato_pesagem` permite responder questões específicas do parceiro, como:

**Pergunta 1:** “Qual a relação entre o peso médio de mil grãos e a produtividade final?”

- **Resposta através das colunas:** `fato_pesagem.peso_mil_graos_afericao_media_kg` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 2:** “Como variam os custos de produção em função do peso médio de mil grãos obtido?”

- **Resposta através das colunas:** `fato_pesagem.peso_mil_graos_afericao_media_kg` + `fato_inscricao.custo_producao_reais_ha`

**Pergunta 3:** “Quais regiões apresentam maior peso médio de mil grãos ao longo das últimas safras?”

- **Resposta através das colunas:** `fato_pesagem.peso_mil_graos_afericao_media_kg` + `dim_regiao` + `dim_safra`

Essas análises permitem ao CESB identificar as melhores práticas de pesagem, otimizar configurações de equipamentos e fornecer recomendações técnicas baseadas em dados para maximização da eficiência e produtividade.

## 1.17. Entendimento da Tabela Fato: `fato_custos`

**Origem dos dados:** A tabela `fato_custos` é derivada da planilha original **09a-Colheita_Custos_2016a2024** fornecida pelo parceiro CESB. Esta tabela representa os custos de produção de cada gleba, fornecendo informações detalhadas sobre os custos de produção de cada gleba.

### 1.17.1. Granularidade

**Cada registro representa os custos de produção de uma gleba vinculada a uma inscrição específica em determinada safra.**

Um mesmo participante pode inscrever mais de uma gleba no desafio, e o conjunto de custos de produção pode variar entre elas. Por isso, para identificar de forma precisa cada registro e evitar duplicidades, é recomendada a combinação do código da inscrição com o identificador da gleba inscrita. Essa combinação garante que as informações sobre custos de produção fiquem corretamente associadas à área específica de cada participante.

### 1.17.2. Medidas (Fatos Numéricos)

A tabela `fato_custos` contém as seguintes medidas quantitativas:

- **`custos_area_audit`** (R$): Representa o custo total da área auditada em uma gleba em determinada safra. Esta coluna foi classificada como fato por representar uma medida quantitativa do custo total da área auditada, sendo fundamental para análises de correlação entre custos e produtividade.

- **`custo_mao_de_obra`** (R$): Representa o custo total da mão de obra em uma gleba em determinada safra. Esta coluna foi classificada como fato por representar uma medida quantitativa do custo total da mão de obra, sendo fundamental para análises de correlação entre custos e produtividade.

- **`custo_mecanizacao`** (R$): Representa o custo total da mecanização em uma gleba em determinada safra. Esta coluna foi classificada como fato por representar uma medida quantitativa do custo total da mecanização, sendo fundamental para análises de correlação entre custos e produtividade.

- **`custo_adubacao_corretivos`** (R$): Representa o custo total da adubação e corretivos em uma gleba em determinada safra. Esta coluna foi classificada como fato por representar uma medida quantitativa do custo total da adubação e corretivos, sendo fundamental para análises de correlação entre custos e produtividade.

- **`custo_defensivos`** (R$): Representa o custo total dos defensivos em uma gleba em determinada safra. Esta coluna foi classificada como fato por representar uma medida quantitativa do custo total dos defensivos, sendo fundamental para análises de correlação entre custos e produtividade.

- **`custo_beneficiamentos`** (R$): Representa o custo total dos beneficiamentos em uma gleba em determinada safra. Esta coluna foi classificada como fato por representar uma medida quantitativa do custo total dos beneficiamentos, sendo fundamental para análises de correlação entre custos e produtividade.

- **`custo_semente`** (R$): Representa o custo total das sementes em uma gleba em determinada safra. Esta coluna foi classificada como fato por representar uma medida quantitativa do custo total das sementes, sendo fundamental para análises de correlação entre custos e produtividade.

- **`custo_total_ha`** (R$): Representa o custo total por hectare em uma gleba em determinada safra. Esta coluna foi classificada como fato por representar uma medida quantitativa do custo total por hectare, sendo fundamental para análises de correlação entre custos e produtividade.

- **`custo_total_sc`** (R$): Representa o custo total por hectare em uma gleba em determinada safra. Esta coluna foi classificada como fato por representar uma medida quantitativa do custo total por hectare, sendo fundamental para análises de correlação entre custos e produtividade.

### 1.17.3. Importância Analítica

A tabela `fato_custos` é fundamental para compreender como os custos de produção de cada gleba influenciam a produtividade final e os resultados econômicos. Ela permite:

- **Análise de eficiência econômica:** Correlacionar custos de produção com produtividade final e receita obtida.
- **Identificação de drivers de custo:** Entender quais componentes (mão de obra, mecanização, sementes, defensivos, adubação) têm maior peso no custo total.
- **Benchmarking de custos:** Comparar a estrutura de custos entre produtores, regiões e safras.
- **Avaliação de rentabilidade:** Relacionar custos totais com valor médio de venda e produtividade para calcular margens.
- **Análise de otimização:** Identificar oportunidades de redução de custos sem comprometer produtividade.

### 1.17.4. Exemplos de Perguntas Analíticas

A tabela `fato_custos` permite responder questões específicas do parceiro, como:

**Pergunta 1:** “Quais são os principais componentes de custo por hectare e como variam entre regiões?”

- **Resposta através das colunas:** `fato_custos.custo_mao_de_obra` + `fato_custos.custo_mecanizacao` + `fato_custos.custo_adubacao_corretivos` + `fato_custos.custo_defensivos` + `dim_regiao`

**Pergunta 2:** “Qual a relação entre custo total por hectare e a produtividade final?”

- **Resposta através das colunas:** `fato_custos.custo_total_ha` + `fato_inscricao.produtividade_final_sc_ha`

**Pergunta 3:** “Qual a margem de rentabilidade média considerando custo total por saca e valor de venda?”

- **Resposta através das colunas:** `fato_custos.custo_total_sc` + `fato_inscricao.valor_medio_venda` + `fato_inscricao.produtividade_final_sc_ha`

# 2. Tabelas de Dimensão

## 2.1. Metodologia para Definição de Dimensão

Aplicamos o mesmo raciocínio de drill down que usamos para fatos, porém com foco no contexto descritivo:

1. **Visão agregada (planilha → módulo CESB):** entendemos o papel de cada planilha dentro do fluxo de inscrição/manejo/auditoria do CESB.
2. **Nível intermediário (grupos temáticos):** agrupamos colunas em blocos lógicos (ex.: Identificação, Propriedade/Área, Auditoria, Produto, Equipamentos), para visualizar o contexto do processo.
3. **Nível detalhado (atributo descritivo):** distinguimos o que é atributo estável/categórico/textual (dimensão) do que é medida quantitativa agregável (fato).
4. **Conformidade e reuso:** quando o mesmo contexto aparece em várias planilhas/fatos (ex.: Inscricao, Safra, UF, Gleba), consolidamos numa dimensão conformada para permitir cortes consistentes em todos os relatórios.
5. **Hierarquias:** explicitamos hierarquias úteis (ex.: Município → UF → Região; Safra → Ano; Equipamento → Fabricante → Modelo), facilitando drill down nas análises.

Como resultado, obtivemos dimensões estáveis, reutilizáveis e padronizadas, que dão significado às medidas dos fatos.

## 2.2 Visão Geral das Tabelas de Dimensão

| Planilha Original do Parceiro                                  | Tabela de Dimensão Criada   | Granularidade Resumida                                           |
| -------------------------------------------------------------- | --------------------------- | ---------------------------------------------------------------- |
| 01-Inscricao_Cadastro_2016a2024                                | dim_inscricao               | 1 registro por inscrição (produtor/área/safra)                   |
| 01-Inscricao_Cadastro_2016a2024                                | dim_produtor                | 1 registro de produtor por inscrição                             |
| 01-Inscricao_Cadastro_2016a2024                                | dim_consultor               | 1 registro de consultor por inscrição                            |
| 01-Inscricao_Cadastro_2016a2024                                | dim_propriedade             | 1 registro de propriedade por inscrição                          |
| 01-Inscricao_Cadastro_2016a2024                                | dim_area_inscrita           | 1 registro de propriedade por inscrição                          |
| 01-Inscricao_Cadastro_2016a2024, 09a-Colheita_Custos_2016a2024 | dim_auditoria               | 1 registro por inscrição/resultado                               |
| 02-Historico_Gleba_2016a2024                                   | dim_gleba                   | 1 registro por gleba inscrita                                    |
| 02-Historico_Gleba_2016a2024                                   | dim_doencas                 | 1 registro por doenças em uma gleba inscrita                     |
| 03-Correcao_Solo_Gessagem_2016a2024                            | dim_correcao_solo_gessagem  | 1 registro por prática de correção de solo/gessagem em uma gleba |
| 04-Implantacao_Agricola_2016a2024                              | dim_implantacao_agricola    | 1 registro por implantação agrícola em uma gleba                 |
| 05-TS_2016a2024                                                | dim_tratamento_semente      | 1 registro por tratamento de sementes em uma gleba               |
| 06-Adubacao_2016a2024                                          | dim_adubacao                | 1 registro por adubação em uma gleba                             |
| 07-Agroquimicos_2016a2024                                      | dim_agroquimicos            | 1 registro por agroquímico em uma gleba                          |
| 08-Tecnologia_2016a2024                                        | dim_tecnologia              | 1 registro por tecnologia em uma gleba                           |
| 08-Tecnologia_2016a2024                                        | dim_plantadeira             | 1 registro por plantadeira em uma gleba                          |
| 08-Tecnologia_2016a2024                                        | dim_pulverizador            | 1 registro por pulverizador em uma gleba                         |
| 08-Tecnologia_2016a2024                                        | dim_colhedora               | 1 registro por colhedora em uma gleba                            |
| 09a-Colheita_Custos_2016a2024                                  | dim_historico_produtividade | 1 registro por histórico de produtividade em uma gleba           |
| 09a-Colheita_Custos_2016a2024                                  | dim_sementes                | 1 registro por semente em uma gleba                              |
| 09a-Colheita_Custos_2016a2024                                  | dim_pesagem                 | 1 registro por pesagem em uma gleba                              |

## 2.3. Entendimento da Tabela Dimensão: `dim_inscricao`

**Origem dos dados:** A tabela `dim_inscricao` é derivada da planilha original **01-Inscricao_Cadastro_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_inscricao` é identificar e contextualizar cada participação no Desafio CESB, funcionando como o elo central entre todas as tabelas de fato. Assim, ela descreve informações cadastrais e classificatórias de cada inscrição, como dados de origem, ano/safra, categoria e status de classificação, além de situar geograficamente a inscrição por município, estado e região.

### 2.3.1. Granularidade

**1 registro por inscrição (produtor/área/safra)**

Cada registro representa uma inscrição realizada no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.3.2. Atributos da Dimensão

A tabela `dim_inscricao` contém os seguintes atributos:

- **`inscricao`** (PK): Identificador único da inscrição.
- **`bd_origem`** (texto): Origem dos dados da inscrição.
- **`data_ultima_edicao`** (Data): Data da última edição da inscrição.
- **`safra`** (número): Ano/safra da inscrição.
- **`categoria`** (enum): Categoria da inscrição.
- **`nacional`** (número): Posição no ranking nacional.
- **`regional`** (número): Posição no ranking regional.
- **`estadual`** (número): Posição no ranking estadual.
- **`titulo`** (texto): Qual categoria que o produtor ganhou no desafio.
- **`patrocinador`** (texto): Qual patrocinador do produtor.
- **`situacao_inscricao`** (enum): Situação da inscrição.
- **`area_media_auditada`** (text): Intervalo da área média auditada da inscrição.

Como FKs (foreign keys), a tabela `dim_inscricao` possui as seguintes relações:

- **`area_inscrita_id`** (FK): Realiza a ligação com a tabela `dim_area_inscrita`, por meio da PK `dim_area_inscrita.id`.
- **`propriedade_id`** (FK): Realiza a ligação com a tabela `dim_propriedade`, por meio da PK `dim_propriedade.id`.
- **`produtor_id`** (FK): Realiza a ligação com a tabela `dim_produtor`, por meio da PK `dim_produtor.id`.
- **`consultor_id`** (FK): Realiza a ligação com a tabela `dim_consultor`, por meio da PK `dim_consultor.id`.
- **`auditoria_id`** (FK): Realiza a ligação com a tabela `dim_auditoria`, por meio da PK `dim_auditoria.id`.
- **`implantacao_agricola_id`** (FK): Realiza a ligação com a tabela `dim_implantacao_agricola`, por meio da PK `dim_implantacao_agricola.id`.
- **`tecnologias_id`** (FK): Realiza a ligação com a tabela `dim_tecnologias`, por meio da PK `dim_tecnologias.id`.
- **`plantadeira_id`** (FK): Realiza a ligação com a tabela `dim_plantadeira`, por meio da PK `dim_plantadeira.id`.
- **`pulverizador_id`** (FK): Realiza a ligação com a tabela `dim_pulverizador`, por meio da PK `dim_pulverizador.id`.
- **`colhedora_id`** (FK): Realiza a ligação com a tabela `dim_colhedora`, por meio da PK `dim_colhedora.id`.
- **`historico_produtividade_id`** (FK): Realiza a ligação com a tabela `dim_historico_produtividade`, por meio da PK `dim_historico_produtividade.id`.
- **`medicao_id`** (FK): Realiza a ligação com a tabela `dim_medicao`, por meio da PK `dim_medicao.id`.
- **`sementes_id`** (FK): Realiza a ligação com a tabela `dim_sementes`, por meio da PK `dim_sementes.id`.
- **`pesagem_id`** (FK): Realiza a ligação com a tabela `dim_pesagem`, por meio da PK `dim_pesagem.id`.

### 2.3.3. Relações com Fatos

A tabela `dim_inscricao` possui as seguintes relações com as tabelas de fatos:

- **`fato_inscricao`**: Esta tabela de fato possui a `fato_inscricao.inscricao_id` que referencia a tabela `dim_inscricao.id`.
- **`fato_custos`**: Esta tabela de fato possui a `fato_custos.inscricao_id` que referencia a tabela `dim_inscricao.id`.

## 2.4. Entendimento da Tabela Dimensão: `dim_produtor`

**Origem dos dados:** A tabela `dim_produtor` é derivada da planilha original **01-Inscricao_Cadastro_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_produtor` é registrar e descrever as informações do produtor inscrito, incluindo dados de identificação e contato, garantindo a possibilidade de cruzar resultados com perfis de produtores. Assim, ela fornece o contexto humano por trás de cada inscrição, permitindo segmentar análises por tipo de produtor, localizar padrões regionais e cruzar práticas agrícolas com características de produtores.

### 2.4.1. Granularidade

**1 registro de produtor por inscrição**

Cada registro representa um produtor que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.4.2. Atributos da Dimensão

A tabela `dim_produtor` contém os seguintes atributos:

- **`id`** (PK): Identificador único do produtor.
- **`nome_produtor`** (texto): Nome do produtor inscrito.
- **`data_nascimento_produtor`** (Data): Data de nascimento do produtor inscrito.
- **`genero_produtor`** (Enum): Gênero do produtor inscrito.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.produtor_id`.

### 2.4.3. Relações com Fatos

Esta tabela não possui relações com tabelas de fato, uma vez que não há informações numéricas relacionadas aos produtores.

## 2.5. Entendimento da Tabela Dimensão: `dim_consultor`

**Origem dos dados:** A tabela `dim_consultor` é derivada da planilha original **01-Inscricao_Cadastro_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_consultor` é registrar e descrever as informações do consultor técnico envolvido nas inscrições, fornecendo contexto a cada atleta do CESB.

### 2.5.1. Granularidade

**1 registro de consultor por inscrição**

Cada registro representa um consultor técnico que atendeu a inscrição de uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.
A

### 2.5.2. Atributos da Dimensão

A tabela `dim_consultor` contém os seguintes atributos:

- **`id`** (PK): Identificador único do consultor.
- **`nome_consultor`** (texto): Nome do consultor técnico envolvido nas inscrições.
- **`data_nascimento_consultor`** (Data): Data de nascimento do consultor técnico envolvido nas inscrições.
- **`genero_consultor`** (Enum): Gênero do consultor técnico envolvido nas inscrições.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.consultor_id`.

### 2.5.3. Relações com Fatos

Esta tabela, igual à tabela de produtores, não possui relações com tabelas de fato, uma vez que não há informações numéricas relacionadas aos consultores.

## 2.6 Entendimento da Tabela Dimensão: `dim_propriedade`

**Origem dos dados:** A tabela `dim_propriedade` é derivada da planilha original **01-Inscricao_Cadastro_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_propriedade` é registrar e descrever as informações da propriedade agrícola inscrita no Desafio CESB, permitindo análises detalhadas por área, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.6.1. Granularidade

**1 registro de propriedade por inscrição**

Cada registro representa uma propriedade agrícola inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.6.2. Atributos da Dimensão

A tabela `dim_propriedade` contém os seguintes atributos:

- **`id`** (PK): Identificador único da propriedade.
- **`registro_car_propriedade`** (texto): Registro CAR da propriedade.
- **`nome_propriedade`** (texto): Nome da propriedade.
- **`cidade_propriedade`** (texto): Cidade da propriedade.
- **`uf_propriedade`** (texto): UF da propriedade.
- **`regiao_propriedade`** (texto): Região da propriedade.
- **`tamanho_propriedade`** (texto): Tamanho da propriedade.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.propriedade_id`.

### 2.6.3. Relações com Fatos

Esta tabela `dim_propriedade` não possui relação direta com nenhuma tabela de fatos do modelo. A sua conexão com as métricas ocorre de forma indireta, por meio da tabela `dim_inscricao`, que funciona como elo entre a propriedade e os fatos.

## 2.7 Entendimento da Tabela Dimensão: `dim_area_inscrita`

**Origem dos dados:** A tabela `dim_area_inscrita` é derivada da planilha original **01-Inscricao_Cadastro_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_area_inscrita` é registrar e descrever as informações da área inscrita no Desafio CESB, permitindo análises detalhadas por área, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.7.1. Granularidade

**1 registro de área inscrita por inscrição**

Cada registro representa uma área inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.7.2. Atributos da Dimensão

A tabela `dim_area_inscrita` contém os seguintes atributos:

- **`id`** (PK): Identificador único da área inscrita.
- **`tipo_irrigacao_area_inscrita`** (texto): Tipo de irrigação da área inscrita.
- **`turno_rega_area_inscrita`** (texto): Turno de rega da área inscrita.
- **`sistema_plantio_area_inscrita`** (texto): Sistema de plantio da área inscrita.
- **`tempo_exploracao_agricola_area_inscrita`** (texto): Tempo de exploração agrícola da área inscrita.
- **`modelo_producao_area_inscrita`** (texto): Modelo de produção da área inscrita.
- **`utiliza_pratica_conservacao_area_inscrita`** (texto): Utilização da prática de conservação da área inscrita.
- **`pratica_conservacao_area_inscrita`** (texto): Prática de conservação da área inscrita.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.area_inscrita_id`.

### 2.7.3. Relações com Fatos

Esta tabela `dim_area_inscrita` não possui relação direta com nenhuma tabela de fatos do modelo. A sua conexão com as métricas ocorre de forma indireta, através da tabela `dim_inscricao`, que vincula cada área inscrita às inscrições cadastradas no desafio.

## 2.8 Entendimento da Tabela Dimensão: `dim_auditoria`

**Origem dos dados:** A tabela `dim_auditoria` é derivada da planilha original **01-Inscricao_Cadastro_2016a2024** e **09a-Colheita_Custos_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_auditoria` é registrar e descrever as informações da auditoria realizada no Desafio CESB, permitindo análises detalhadas por área, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.8.1. Granularidade

**1 registro de auditoria por inscrição/resultado**

Cada registro representa uma auditoria realizada no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.8.2. Atributos da Dimensão

- **`id`** (PK): Identificador único da auditoria.
- **`auditoria_realizada`** (text): Se a auditoria foi realizada ou não.
- **`classificado`** (text): Se o produtor foi classificado ou não.
- **`status_classificacao`** (text): Status de classificação do produtor.
- **`codigo_auditoria`** (text): Código da auditoria.
- **`latitude`** (text): Latitude da auditoria.
- **`longitude`** (text): Longitude da auditoria.
- **`altitude`** (text): Altitude da auditoria.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.auditoria_id`.

### 2.8.3. Relações com Fatos

A tabela `dim_auditoria` possui relação direta com a tabela de fatos `fato_auditoria`, responsável por armazenar medições e resultados associados ao processo de auditoria. Além disso, a `dim_auditoria` também se conecta indiretamente a outros fatos por meio da `dim_inscricao`, permitindo relacionar auditorias às métricas de produtividade e custos.

## 2.9 Entendimento da Tabela Dimensão: `dim_gleba`

**Origem dos dados:** A tabela `dim_gleba` é derivada da planilha original **02-Historico_Gleba_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_gleba` é registrar e descrever as informações da gleba inscrita no Desafio CESB, permitindo análises detalhadas por gleba, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.9.1. Granularidade

**1 registro de gleba por inscrição**

Cada registro representa uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.9.2. Atributos da Dimensão

A tabela `dim_gleba` contém os seguintes atributos:

- **`id`** (PK): Identificador único da gleba.
- **`inscricao_id`** (FK): Realiza a ligação com a tabela `dim_inscricao`, por meio da PK `dim_inscricao.inscricao`.
- **`ano_semeadura_safrinha`** (text): Ano de semeadura da safrinha.
- **`safrinha`** (text): Se corresponde à primeira, segunda ou terceira safrinha.
- **`cultura_safrinha`** (text): Tipo de cultura da safrinha.
- **`revolvimento_solo_gleba`** (text): Revolvimento do solo da gleba em questão.
- **`implemento_utilizado`** (text): Implemento utilizado na gleba em questão.
- **`houve_nematoide`** (text): Se houve ou não nematoide na gleba em questão.
- **`tipo_de_nematoide`** (text): Tipo de nematoide encontrado na gleba em questão.
- **`manejos_utilizados`** (text): Manejos utilizados na gleba em questão.
- **`profundidade_atingida`** (text): Profundidade atingida na gleba em questão.

Importante ressaltar que a tabela `dim_gleba` está relacionada com a tabela `dim_inscricao` por meio da coluna `inscricao_id` (FK), que referencia a PK `dim_inscricao.inscricao`.

### 2.9.3. Relações com Fatos

A tabela `dim_gleba` não possui relação direta com nenhuma tabela de fatos. A sua conexão com as métricas se dá de forma indireta, por meio da tabela `dim_inscricao`, que vincula cada gleba às inscrições registradas.

## 2.10 Entendimento da Tabela Dimensão: `dim_doencas`

**Origem dos dados:** A tabela `dim_doencas` é derivada da planilha original **02-Historico_Gleba_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_doencas` é registrar e descrever as informações das doenças encontradas na gleba inscrita no Desafio CESB, permitindo análises detalhadas por doença, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.10.1. Granularidade

**1 registro de doença por inscrição**

Cada registro representa uma doença encontrada na gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.10.2. Atributos da Dimensão

A tabela `dim_doencas` contém os seguintes atributos:

- **`id`** (PK): Identificador único da doença.
- **`inscricao_id`** (FK): Realiza a ligação com a tabela `dim_inscricao`, por meio da PK `dim_inscricao.inscricao`.
- **`principais_doencas`** (text): Nome das principais doenças encontradas na gleba em questão.
- **`tipos_de_controle_principais_doencas`** (text): Tipos de controle das principais doenças encontradas na gleba em questão.
- **`principais_plantas_daninhas`** (text): Nome das principais plantas daninhas encontradas na gleba em questão.
- **`tipos_de_controle_principais_plantas_daninhas`** (text): Tipos de controle das principais plantas daninhas encontradas na gleba em questão.
- **`principais_pragas`** (text): Nome das principais pragas encontradas na gleba em questão.
- **`tipos_de_controle_principais_pragas`** (text): Tipos de controle das principais pragas encontradas na gleba em questão.

Importante ressaltar que a tabela `dim_doencas` está relacionada com a tabela `dim_inscricao` por meio da coluna `inscricao_id` (FK), que referencia a PK `dim_inscricao.inscricao`.

### 2.10.3. Relações com Fatos

A tabela `dim_doencas` não possui relação direta com nenhuma tabela de fatos. A sua conexão com as métricas se dá de forma indireta, por meio da tabela `dim_inscricao`, que relaciona as informações de doenças, pragas e plantas daninhas às inscrições cadastradas.

## 2.11 Entendimento da Tabela Dimensão: `dim_correcao_solo_gessagem`

**Origem dos dados:** A tabela `dim_correcao_solo_gessagem` é derivada da planilha original **03-Correcao_Solo_Gessagem_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_correcao_solo_gessagem` é registrar e descrever as informações da prática de correção de solo/gessagem em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por prática, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.11.1. Granularidade

**1 registro de prática de correção de solo/gessagem por gleba inscrita**

Cada registro representa uma prática de correção de solo/gessagem em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.11.2. Atributos da Dimensão

A tabela `dim_correcao_solo_gessagem` contém os seguintes atributos:

- **`id`** (PK): Identificador único da prática de correção de solo/gessagem.
- **`inscricao_id`** (FK): Realiza a ligação com a tabela `dim_inscricao`, por meio da PK `dim_inscricao.inscricao`.
- **`textura_solo`** (text): Textura do solo.
- **`classificacao_solo`** (text): Classificação do solo em questão.
- **`periodo_correcao`** (text): Período de correção do solo.
- **`ano_correcao`** (text): Ano de correção do solo.
- **`calcario`** (text): Calcário utilizado na correção do solo.
- **`modo_aplicacao`** (text): Modo de aplicação do calcário.
- **`periodo_realizacao_gessagem`** (text): Período de realização da gessagem.
- **`ano_gessagem`** (text): Ano de realização da gessagem.
- **`modo_aplic_gesso`** (text): Modo de aplicação do gesso.

Importante ressaltar que a tabela `dim_correcao_solo_gessagem` está relacionada com a tabela `dim_inscricao` por meio da coluna `inscricao_id` (FK), que referencia a PK `dim_inscricao.inscricao`.

### 2.11.3. Relações com Fatos

A tabela `dim_correcao_solo_gessagem` possui relação direta com a tabela de fatos `fato_correcao_solo_gessagem`, que registra informações detalhadas sobre doses de calcário, gesso e profundidade de incorporação. Além disso, a `dim_correcao_solo_gessagem` também se conecta indiretamente a outros fatos por meio da `dim_inscricao`, possibilitando relacionar dados de correção de solo com indicadores de produtividade e custos.

## 2.12 Entendimento da Tabela Dimensão: `dim_implantacao_agricola`

**Origem dos dados:** A tabela `dim_implantacao_agricola` é derivada da planilha original **04-Implantacao_Agricola_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_implantacao_agricola` é registrar e descrever as informações da implantação agrícola em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por implantação, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.12.1. Granularidade

**1 registro de implantação agrícola por gleba inscrita**

Cada registro representa uma implantação agrícola em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.12.2. Atributos da Dimensão

A tabela `dim_implantacao_agricola` contém os seguintes atributos:

- **`id`** (PK): Identificador único da implantação agrícola.
- **`data_semeadura`** (text): Data de realização da semeadura.
- **`fabricante_cultivar`** (text): Fabricante da cultivar utilizada.
- **`tamanho_semente`** (text): Tamanho da semente.
- **`vigor_semente`** (text): Vigor da semente.
- **`germinacao_semente`** (text): Germinação da semente utilizada.
- **`arranjo_espacial`** (text): Arranjo espacial das sementes utilizadas.
- **`sistema_distribuicao`** (text): Sistema de distribuição das sementes utilizadas.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.implantacao_agricola_id`.

### 2.12.3. Relações com Fatos

A tabela `dim_implantacao_agricola` possui relação direta com a tabela de fatos `fato_implantacao_agricola`, que armazena informações de densidade populacional, quantidade de sementes utilizadas, espaçamento entre linhas e parâmetros técnicos do processo de semeadura. Além disso, a `dim_implantacao_agricola` também se conecta indiretamente via `dim_inscricao`, possibilitando relacionar os dados de implantação agrícola com métricas de produtividade e custos das inscrições.

## 2.13 Entendimento da Tabela Dimensão: `dim_tratamento_semente`

**Origem dos dados:** A tabela `dim_tratamento_semente` é derivada da planilha original **05-TS_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_tratamento_semente` é registrar e descrever as informações do tratamento de sementes em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por tratamento, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.13.1. Granularidade

**1 registro de tratamento de sementes por gleba inscrita**

Cada registro representa um tratamento de sementes em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.13.2. Atributos da Dimensão

A tabela `dim_tratamento_semente` contém os seguintes atributos:

- **`id`** (PK): Identificador único do tratamento de sementes.
- **`inscricao_id`** (FK): Realiza a ligação com a tabela `dim_inscricao`, por meio da PK `dim_inscricao.inscricao`.
- **`realizou_ts`** (text): Se realizou ou não tratamento de sementes.
- **`onde_realizou_ts`** (text): Onde realizou o tratamento de sementes.
- **`como_foi_realizado`** (text): Como foi realizado o tratamento de sementes.
- **`classe_produto`** (text): Classe do produto utilizado no tratamento de sementes.
- **`fabricante_produto`** (text): Fabricante do produto utilizado no tratamento de sementes.
- **`produto`** (text): Produto utilizado no tratamento de sementes.
- **`unidade`** (text): Unidade do produto utilizado no tratamento de sementes.

Importante ressaltar que a tabela `dim_tratamento_semente` está relacionada com a tabela `dim_inscricao` por meio da coluna `inscricao_id` (FK), que referencia a PK `dim_inscricao.inscricao`.

### 2.13.3. Relações com Fatos

A tabela `dim_tratamento_semente` possui relação direta com a tabela de fatos `fato_tratamento_semente`, que registra informações sobre as doses aplicadas no tratamento de sementes. Além disso, a `dim_tratamento_semente` também se conecta indiretamente via `dim_inscricao`, permitindo relacionar práticas de tratamento de sementes com métricas de produtividade e custos.

## 2.14 Entendimento da Tabela Dimensão: `dim_adubacao`

**Origem dos dados:** A tabela `dim_adubacao` é derivada da planilha original **06-Adubacao_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_adubacao` é registrar e descrever as informações da adubação em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por adubação, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.14.1. Granularidade

**1 registro de adubação por gleba inscrita**

Cada registro representa uma adubação em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.14.2. Atributos da Dimensão

A tabela `dim_adubacao` contém os seguintes atributos:

- **`id`** (PK): Identificador único da adubação.
- **`inscricao_id`** (FK): Realiza a ligação com a tabela `dim_inscricao`, por meio da PK `dim_inscricao.inscricao`.
- **`tipo_adubacao`** (text): Tipo de adubação.
- **`fabricante`** (text): Fabricante do produto utilizado na adubação.
- **`nome_comercial`** (text): Nome comercial do produto utilizado na adubação.
- **`unidade`** (text): Unidade do produto utilizado na adubação.
- **`modo_aplicacao`** (text): Modo de aplicação do produto utilizado na adubação.
- **`estadio_fenologico`** (text): Estádio fenológico da adubação.
- **`origem`** (text): Origem do produto utilizado na adubação.
- **`momento_aplicacao`** (text): Momento de aplicação do produto utilizado na adubação.

Importante ressaltar que a tabela `dim_adubacao` está relacionada com a tabela `dim_inscricao` por meio da coluna `inscricao_id` (FK), que referencia a PK `dim_inscricao.inscricao`.

### 2.14.3. Relações com Fatos

A tabela `dim_adubacao` possui relação direta com a tabela de fatos `fato_adubacao`, que armazena informações sobre nutrientes aplicados, doses, modos e momentos de aplicação. Além disso, a `dim_adubacao` também se conecta indiretamente via `dim_inscricao`, possibilitando relacionar os dados de adubação com indicadores de produtividade e custos.

## 2.15 Entendimento da Tabela Dimensão: `dim_agroquimicos`

**Origem dos dados:** A tabela `dim_agroquimicos` é derivada da planilha original **07-Agroquimicos_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_agroquimicos` é registrar e descrever as informações dos agroquímicos utilizados em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por agroquímico, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.15.1. Granularidade

**1 registro de agroquímico por gleba inscrita**

Cada registro representa um agroquímico utilizado em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.15.2. Atributos da Dimensão

A tabela `dim_agroquimicos` contém os seguintes atributos:

- **`id`** (PK): Identificador único do agroquímico.
- **`inscricao_id`** (FK): Realiza a ligação com a tabela `dim_inscricao`, por meio da PK `dim_inscricao.inscricao`.
- **`tipo_aplicacao`** (text): Tipo de aplicação do agroquímico.
- **`forma_aplicacao`** (text): Forma de aplicação do agroquímico.
- **`estadio_fenologico`** (text): Estádio fenológico da aplicação do agroquímico.
- **`fabricante_agroquimico`** (text): Fabricante do agroquímico.
- **`classe_agroquimico`** (text): Classe do agroquímico utilizado.
- **`nome_agroquimico`** (text): Nome do agroquímico utilizado.
- **`unidade`** (text): Unidade do agroquímico utilizado.

Importante ressaltar que a tabela `dim_agroquimicos` está relacionada com a tabela `dim_inscricao` por meio da coluna `inscricao_id` (FK), que referencia a PK `dim_inscricao.inscricao`.

### 2.15.3. Relações com Fatos

A tabela `dim_agroquimicos` possui relação direta com a tabela de fatos `fato_agroquimicos`, que registra informações sobre número de aplicações, pH e volume da calda, além das doses aplicadas. Além disso, a `dim_agroquimicos` também se conecta indiretamente via `dim_inscricao`, permitindo relacionar as aplicações de agroquímicos com métricas de produtividade e custos.

## 2.16 Entendimento da Tabela Dimensão: `dim_tecnologia`

**Origem dos dados:** A tabela `dim_tecnologia` é derivada da planilha original **08-Tecnologia_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_tecnologia` é registrar e descrever as informações da tecnologia utilizada em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por tecnologia, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.16.1. Granularidade

**1 registro de tecnologia por gleba inscrita**

Cada registro representa uma tecnologia utilizada em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.16.2. Atributos da Dimensão

A tabela `dim_tecnologia` contém os seguintes atributos:

- **`id`** (PK): Identificador único da tecnologia.
- **`usa_agricultura_precisao`** (text): Se utiliza ou não a agricultura precisa.
- **`nivel_utilizacao`** (text): Nível de utilização da tecnologia.
- **`tecnologia_agricultura_de_precisao`** (text): Tecnologia de agricultura de precisão utilizada.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.tecnologia_id`.

### 2.16.3. Relações com Fatos

A tabela `dim_tecnologia` não possui relação direta com nenhuma tabela de fatos. A sua conexão com as métricas ocorre de forma indireta, por meio da tabela `dim_inscricao`, que vincula as tecnologias utilizadas às inscrições cadastradas.

## 2.17 Entendimento da Tabela Dimensão: `dim_plantadeira`

**Origem dos dados:** A tabela `dim_plantadeira` é derivada da planilha original **08-Tecnologia_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_plantadeira` é registrar e descrever as informações da plantadeira utilizada em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por plantadeira, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.17.1. Granularidade

**1 registro de plantadeira por gleba inscrita**

Cada registro representa uma plantadeira utilizada em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.17.2. Atributos da Dimensão

A tabela `dim_plantadeira` contém os seguintes atributos:

- **`id`** (PK): Identificador único da plantadeira.
- **`plantadeira_fabricante`** (text): Fabricante da plantadeira utilizada.
- **`plantadeira_modelo`** (text): Modelo da plantadeira utilizada.
- **`plantadeira_ano`** (text): Ano da plantadeira utilizada.
- **`distribuicao_semente`** (text): Distribuição de semente utilizada.
- **`tem_caixa_adubo`** (text): Se tem ou não caixa de adubo.
- **`utilizou_caixa_adubo`** (text): Se utilizou ou não caixa de adubo.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.plantadeira_id`.

### 2.17.3. Relações com Fatos

A tabela `dim_plantadeira` possui relação direta com a tabela de fatos `fato_plantadeira`, que registra informações operacionais do maquinário, como número de linhas, abertura do sulco, velocidade e potência do trator. Além disso, a `dim_plantadeira` também se conecta indiretamente via `dim_inscricao`, possibilitando relacionar os dados de plantio com métricas de produtividade e custos.

## 2.18 Entendimento da Tabela Dimensão: `dim_pulverizador`

**Origem dos dados:** A tabela `dim_pulverizador` é derivada da planilha original **08-Tecnologia_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_pulverizador` é registrar e descrever as informações do pulverizador utilizado em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por pulverizador, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.18.1. Granularidade

**1 registro de pulverizador por gleba inscrita**

Cada registro representa um pulverizador utilizado em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.18.2. Atributos da Dimensão

A tabela `dim_pulverizador` contém os seguintes atributos:

- **`id`** (PK): Identificador único do pulverizador.
- **`pulverizador_fabricante`** (text): Fabricante do pulverizador utilizado.
- **`pulverizador_modelo`** (text): Modelo do pulverizador utilizado.
- **`pulverizador_ano`** (text): Ano do pulverizador utilizado.
- **`pulverizador_bicos`** (text): Número de bicos do pulverizador utilizado.
- **`bico_pulv_1, bico_pulv_2, bico_pulv_3`** (text): Bico do pulverizador utilizado.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.pulverizador_id`.

### 2.18.3. Relações com Fatos

A tabela `dim_pulverizador` possui relação direta com a tabela de fatos `fato_pulverizador`, que armazena informações técnicas sobre pulverização, como comprimento da barra, velocidade operacional e volume do tanque. Além disso, a `dim_pulverizador` também se conecta indiretamente via `dim_inscricao`, permitindo relacionar os dados de pulverização com métricas de produtividade e custos.

## 2.19 Entendimento da Tabela Dimensão: `dim_colhedora`

**Origem dos dados:** A tabela `dim_colhedora` é derivada da planilha original **08-Tecnologia_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_colhedora` é registrar e descrever as informações da colhedora utilizada em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por colhedora, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.19.1. Granularidade

**1 registro de colhedora por gleba inscrita**

Cada registro representa uma colhedora utilizada em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.19.2. Atributos da Dimensão

A tabela `dim_colhedora` contém os seguintes atributos:

- **`id`** (PK): Identificador único da colhedora.
- **`colhedora_fabricante`** (text): Fabricante da colhedora utilizada.
- **`colhedora_modelo`** (text): Modelo da colhedora utilizada.
- **`colhedora_ano`** (text): Ano da colhedora utilizada.
- **`colhedora_tipo_plataforma`** (text): Tipo de plataforma da colhedora utilizada.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.colhedora_id`.

### 2.19.3. Relações com Fatos

A tabela `dim_colhedora` possui relação direta com a tabela de fatos `fato_colhedora`, que registra informações operacionais de colheita, como volume do tanque graneleiro, largura da plataforma e velocidade de trabalho. Além disso, a `dim_colhedora` também se conecta indiretamente via `dim_inscricao`, possibilitando relacionar dados de colheita com métricas de produtividade e custos.

## 2.20 Entendimento da Tabela Dimensão: `dim_historico_produtividade`

**Origem dos dados:** A tabela `dim_historico_produtividade` é derivada da planilha original **09a-Colheita_Custos_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_historico_produtividade` é registrar e descrever as informações do histórico de produtividade em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por histórico de produtividade, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.20.1. Granularidade

**1 registro de histórico de produtividade por gleba inscrita**

Cada registro representa um histórico de produtividade em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.20.2. Atributos da Dimensão

A tabela `dim_historico_produtividade` contém os seguintes atributos:

- **`id`** (PK): Identificador único do histórico de produtividade.
- **`ciclo_maturacao_cultivar`** (text): Ciclo de maturação do cultivar.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.historico_produtividade_id`.

### 2.20.3. Relações com Fatos

A tabela `dim_historico_produtividade` possui relação direta com a tabela de fatos `fato_historico_produtividade`, que armazena os valores de produtividade média em diferentes safras (retrasada, passada e atual). Além disso, a `dim_historico_produtividade` também se conecta indiretamente via `dim_inscricao`, possibilitando relacionar o histórico de produtividade de cada cultivar com métricas de custos e produtividade finais das inscrições.

## 2.21 Entendimento da Tabela Dimensão: `dim_sementes`

**Origem dos dados:** A tabela `dim_sementes` é derivada da planilha original **09a-Colheita_Custos_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_sementes` é registrar e descrever as informações das sementes utilizadas em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por semente, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.21.1. Granularidade

**1 registro de semente por gleba inscrita**

Cada registro representa uma semente utilizada em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.21.2. Atributos da Dimensão

A tabela `dim_sementes` contém os seguintes atributos:

- **`id`** (PK): Identificador único da semente.
- **`procedencia_semente`** (text): Procedência da semente.
- **`fatores_importancia_na_escolha_do_cultivar`** (text): Fatores de importância na escolha do cultivar.
- **`fator_01, fator_02, fator_03`** (text): Fatores de importância na escolha do cultivar.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.sementes_id`.

### 2.21.3. Relações com Fatos

A tabela `dim_sementes` possui relação direta com a tabela de fatos `fato_sementes`, que registra os pesos atribuídos aos fatores de escolha do cultivar. Além disso, a `dim_sementes` também se conecta indiretamente via `dim_inscricao`, permitindo relacionar as características e procedência das sementes com métricas de produtividade e custos.

## 2.22 Entendimento da Tabela Dimensão: `dim_pesagem`

**Origem dos dados:** A tabela `dim_pesagem` é derivada da planilha original **09a-Colheita_Custos_2016a2024** fornecida pelo parceiro CESB. Dessa forma, o objetivo da `dim_pesagem` é registrar e descrever as informações da pesagem realizada em uma gleba inscrita no Desafio CESB, permitindo análises detalhadas por pesagem, garantindo contextos físicos e estruturais que suportam práticas agrícolas.

### 2.22.1. Granularidade

**1 registro de pesagem por gleba inscrita**

Cada registro representa uma pesagem realizada em uma gleba inscrita no Desafio CESB, identificando um produtor específico que inscreveu uma determinada área em uma safra específica. Esta granularidade permite análises detalhadas por participante, propriedade e período temporal.

### 2.22.2. Atributos da Dimensão

A tabela `dim_pesagem` contém os seguintes atributos:

- **`id`** (PK): Identificador único da pesagem.
- **`realizou_dessecacao`** (text): Se realizou ou não dessecagem.
- **`estadio_dessecacao`** (text): Estádio de dessecagem.
- **`produto_utilizado_dessecacao`** (text): Produto utilizado na dessecagem.

Importante ressaltar que esta tabela está relacionada com a tabela `dim_inscricao` através da FK `dim_inscricao.pesagem_id`.

### 2.22.3. Relações com Fatos

A tabela `dim_pesagem` possui relação direta com a tabela de fatos `fato_pesagem`, que registra o peso médio de mil grãos aferidos. Além disso, a `dim_pesagem` também se conecta indiretamente via `dim_inscricao`, possibilitando relacionar dados de dessecação e pesagem com métricas de produtividade e custos.

# 3. Data Mapping

O mapeamento abaixo descreve a relação entre os campos originais das planilhas fornecidas pelo parceiro CESB e os campos padronizados no Data Warehouse, indicando a tabela de destino (fato ou dimensão) e o tipo de transformação aplicada quando necessário.

## 3.1. Mapping da Tabela Origem: `01-Inscricao_Cadastro`

| Campo Fonte                               | Tabela Origem         | Campo DW                                  | Tabela DW         | Transformação / Agregação              |
| ----------------------------------------- | --------------------- | ----------------------------------------- | ----------------- | -------------------------------------- |
| Inscricao                                 | 01-Inscricao_Cadastro | inscricao                                 | dim_inscricao     | Nenhuma                                |
| BD_Origem                                 | 01-Inscricao_Cadastro | bd_origem                                 | dim_inscricao     | Padronização de maiúsculas             |
| Data_Inscricao                            | 01-Inscricao_Cadastro | data_inscricao                            | dim_inscricao     | Conversão para formato `YYYY-MM-DD`    |
| Data_Ultima_Edicao                        | 01-Inscricao_Cadastro | data_ultima_edicao                        | dim_inscricao     | Conversão para formato `YYYY-MM-DD`    |
| Safra                                     | 01-Inscricao_Cadastro | safra                                     | dim_inscricao     | Padronização numérica (ex.: 2020/2021) |
| Categoria                                 | 01-Inscricao_Cadastro | categoria                                 | dim_inscricao     | Padronização de texto                  |
| Nacional                                  | 01-Inscricao_Cadastro | nacional                                  | dim_inscricao     | Padronização binária (Sim/Não)         |
| Regional                                  | 01-Inscricao_Cadastro | regional                                  | dim_inscricao     | Padronização de texto                  |
| Estadual                                  | 01-Inscricao_Cadastro | estadual                                  | dim_inscricao     | Padronização de UF                     |
| Municipal                                 | 01-Inscricao_Cadastro | municipal                                 | dim_inscricao     | Padronização de acentos e casing       |
| Titulo                                    | 01-Inscricao_Cadastro | titulo                                    | dim_inscricao     | Nenhuma                                |
| Patrocinador                              | 01-Inscricao_Cadastro | patrocinador                              | dim_inscricao     | Nenhuma                                |
| Situacao_Inscricao                        | 01-Inscricao_Cadastro | situacao_inscricao                        | dim_inscricao     | Padronização de categorias             |
| Auditoria_Realizada                       | 01-Inscricao_Cadastro | auditoria_realizada                       | dim_inscricao     | Padronização binária (Sim/Não)         |
| Classificado                              | 01-Inscricao_Cadastro | classificado                              | dim_inscricao     | Padronização binária (Sim/Não)         |
| Status_Classificacao                      | 01-Inscricao_Cadastro | status_classificacao                      | dim_inscricao     | Padronização de texto                  |
| Area_Media_Auditada                       | 01-Inscricao_Cadastro | area_media_auditada                       | dim_inscricao     | Padronização de texto                  |
| Nome_Produtor                             | 01-Inscricao_Cadastro | nome_produtor                             | dim_produtor      | Remoção de espaços extras e acentos    |
| Data_Nascimento_Produtor                  | 01-Inscricao_Cadastro | data_nascimento_produtor                  | dim_produtor      | Conversão para formato `YYYY-MM-DD`    |
| Genero_Produtor                           | 01-Inscricao_Cadastro | genero_produtor                           | dim_produtor      | Padronização de categorias             |
| Nome_Consultor                            | 01-Inscricao_Cadastro | nome_consultor                            | dim_consultor     | Remoção de espaços extras e acentos    |
| Data_Nascimento_Consultor                 | 01-Inscricao_Cadastro | data_nascimento_consultor                 | dim_consultor     | Conversão para formato `YYYY-MM-DD`    |
| Genero_Consultor                          | 01-Inscricao_Cadastro | genero_consultor                          | dim_consultor     | Padronização de categorias             |
| Registro_CAR_Propriedade                  | 01-Inscricao_Cadastro | registro_car_propriedade                  | dim_propriedade   | Nenhuma                                |
| Nome_Propriedade                          | 01-Inscricao_Cadastro | nome_propriedade                          | dim_propriedade   | Remoção de espaços extras e acentos    |
| Cidade_Propriedade                        | 01-Inscricao_Cadastro | cidade_propriedade                        | dim_propriedade   | Padronização de acentos e casing       |
| UF_Propriedade                            | 01-Inscricao_Cadastro | uf_propriedade                            | dim_propriedade   | Padronização de UF                     |
| Regiao_Propriedade                        | 01-Inscricao_Cadastro | regiao_propriedade                        | dim_propriedade   | Padronização de texto                  |
| Tamanho_Propriedade                       | 01-Inscricao_Cadastro | tamanho_propriedade                       | dim_propriedade   | Padronização de texto                  |
| Tipo_Irrigacao_Area_Inscrita              | 01-Inscricao_Cadastro | tipo_irrigacao_area_inscrita              | dim_area_inscrita | Padronização de texto                  |
| Turno_Rega_Area_Inscrita                  | 01-Inscricao_Cadastro | turno_rega_area_inscrita                  | dim_area_inscrita | Padronização de texto                  |
| Sistema_Plantio_Area_Inscrita             | 01-Inscricao_Cadastro | sistema_plantio_area_inscrita             | dim_area_inscrita | Padronização de texto                  |
| Tempo_Exploracao_Agricola_Area_Inscrita   | 01-Inscricao_Cadastro | tempo_exploracao_agricola_area_inscrita   | dim_area_inscrita | Padronização de texto                  |
| Modelo_Producao_Area_Inscrita             | 01-Inscricao_Cadastro | modelo_producao_area_inscrita             | dim_area_inscrita | Padronização de texto                  |
| Utiliza_Pratica_Conservacao_Area_Inscrita | 01-Inscricao_Cadastro | utiliza_pratica_conservacao_area_inscrita | dim_area_inscrita | Padronização de texto                  |
| Pratica_Conservacao_Area_Inscrita         | 01-Inscricao_Cadastro | pratica_conservacao_area_inscrita         | dim_area_inscrita | Padronização de texto                  |
| Codigo_Auditoria                          | 01-Inscricao_Cadastro | codigo_auditoria                          | dim_auditoria     | Nenhuma                                |
| Latitude                                  | 01-Inscricao_Cadastro | latitude                                  | dim_auditoria     | Conversão para decimal                 |
| Longitude                                 | 01-Inscricao_Cadastro | longitude                                 | dim_auditoria     | Conversão para decimal                 |
| Altitude                                  | 01-Inscricao_Cadastro | altitude                                  | dim_auditoria     | Conversão para decimal                 |
| Produtividade_Final_sc_ha                 | 01-Inscricao_Cadastro | produtividade_final_sc_ha                 | fato_inscricao    | Conversão para decimal                 |
| Custo_Producao_Reais_ha                   | 01-Inscricao_Cadastro | custo_producao_reais_ha                   | fato_inscricao    | Conversão para decimal                 |
| Valor_Medio_Venda                         | 01-Inscricao_Cadastro | valor_medio_venda                         | fato_inscricao    | Conversão para decimal                 |
| Total_Area_Cultivada_Soja_Propriedade     | 01-Inscricao_Cadastro | total_area_cultivada_soja_propriedade     | fato_inscricao    | Conversão para decimal                 |
| Area_Agricultavel_Propriedade             | 01-Inscricao_Cadastro | area_agricultavel_propriedade             | fato_inscricao    | Conversão para decimal                 |
| Area_Cultivada_Soja_Propriedade           | 01-Inscricao_Cadastro | area_cultivada_soja_propriedade           | fato_inscricao    | Conversão para decimal                 |

## 3.2. Mapping da Tabela Origem: `02-Historico_Gleba`

| Campo Fonte                                   | Tabela Origem      | Campo DW                                      | Tabela DW       | Transformação / Agregação                                 |
| --------------------------------------------- | ------------------ | --------------------------------------------- | --------------- | --------------------------------------------------------- |
| Inscricao                                     | 02-Historico_Gleba | inscricao                                     | dim_inscricao   | Nenhuma                                                   |
| BD_Origem                                     | 02-Historico_Gleba | bd_origem                                     | dim_inscricao   | Padronização de maiúsculas                                |
| Data_Inscricao                                | 02-Historico_Gleba | data_inscricao                                | dim_inscricao   | Conversão p/ `YYYY-MM-DD`                                 |
| Data_Ultima_Edicao                            | 02-Historico_Gleba | data_ultima_edicao                            | dim_inscricao   | Conversão p/ `YYYY-MM-DD`                                 |
| Safra                                         | 02-Historico_Gleba | safra                                         | dim_inscricao   | Padronização (ex.: `2021/2022` → ano_base + rótulo safra) |
| Categoria                                     | 02-Historico_Gleba | categoria                                     | dim_inscricao   | Normalização de categorias                                |
| Nacional / Regional / Estadual / Municipal    | 02-Historico_Gleba | nacional / regional / estadual / municipal    | dim_inscricao   | Padronização de UF, acentos/casing                        |
| Titulo                                        | 02-Historico_Gleba | titulo                                        | dim_inscricao   | Nenhuma                                                   |
| Patrocinador                                  | 02-Historico_Gleba | patrocinador                                  | dim_inscricao   | Nenhuma                                                   |
| Situacao_Inscricao                            | 02-Historico_Gleba | situacao_inscricao                            | dim_inscricao   | Normalização                                              |
| Auditoria_Realizada                           | 02-Historico_Gleba | auditoria_realizada                           | dim_inscricao   | Padronização binária (Sim/Não)                            |
| Classificado                                  | 02-Historico_Gleba | classificado                                  | dim_inscricao   | Padronização binária (Sim/Não)                            |
| Status_Classificacao                          | 02-Historico_Gleba | status_classificacao                          | dim_inscricao   | Normalização                                              |
| Id_Produtor                                   | 02-Historico_Gleba | id_produtor                                   | dim_produtor    | Cast p/ inteiro / chave natural                           |
| Nome_Produtor                                 | 02-Historico_Gleba | nome_produtor                                 | dim_produtor    | Trim/acentos/casing                                       |
| Id_Consultor                                  | 02-Historico_Gleba | id_consultor                                  | dim_consultor   | Cast p/ inteiro / chave natural                           |
| Nome_Consultor                                | 02-Historico_Gleba | nome_consultor                                | dim_consultor   | Trim/acentos/casing                                       |
| Nome_Propriedade                              | 02-Historico_Gleba | nome_propriedade                              | dim_propriedade | Trim/acentos/casing                                       |
| Registro_CAR_Propriedade                      | 02-Historico_Gleba | registro_car_propriedade                      | dim_propriedade | Remoção de máscara / normalização                         |
| Cidade_Propriedade                            | 02-Historico_Gleba | cidade_propriedade                            | dim_propriedade | Acentos/casing                                            |
| UF_Propriedade                                | 02-Historico_Gleba | uf_propriedade                                | dim_propriedade | Padronização de UF (sigla)                                |
| Regiao_Propriedade                            | 02-Historico_Gleba | regiao_propriedade                            | dim_propriedade | Normalização                                              |
| Gleba_Inscrita                                | 02-Historico_Gleba | gleba_inscrita                                | dim_gleba       | Trim; chave composta com inscrição na modelagem           |
| Ano_Semeadura_Safrinha                        | 02-Historico_Gleba | ano_semeadura_safrinha                        | dim_gleba       | Cast p/ inteiro                                           |
| Safrinha                                      | 02-Historico_Gleba | safrinha                                      | dim_gleba       | Padronização (Sim/Não)                                    |
| Cultura_Safrinha                              | 02-Historico_Gleba | cultura_safrinha                              | dim_gleba       | Normalização                                              |
| Revolvimento_Solo_Gleba                       | 02-Historico_Gleba | revolvimento_solo_gleba                       | dim_gleba       | Normalização (categorias)                                 |
| Implemento_Utilizado                          | 02-Historico_Gleba | implemento_utilizado                          | dim_gleba       | Normalização                                              |
| Houve_Nematoide                               | 02-Historico_Gleba | houve_nematoide                               | dim_gleba       | Padronização binária                                      |
| Tipo_de_Nematoide                             | 02-Historico_Gleba | tipo_de_nematoide                             | dim_gleba       | Normalização                                              |
| Manejos_Utilizados                            | 02-Historico_Gleba | manejos_utilizados                            | dim_gleba       | Split por separador; normalização                         |
| Profundidade_Atingida                         | 02-Historico_Gleba | profundidade_atingida                         | dim_gleba       | Normalização                                              |
| Principais_Doencas                            | 02-Historico_Gleba | principais_doencas                            | dim_doencas     | Split por separador; normalização                         |
| Tipos_de_Controle_Principais_Doencas          | 02-Historico_Gleba | tipos_de_controle_principais_doencas          | dim_doencas     | Split por separador; normalização                         |
| Principais_Plantas_Daninhas                   | 02-Historico_Gleba | principais_plantas_daninhas                   | dim_doencas     | Split por separador; normalização                         |
| Tipos_de_Controle_Principais_Plantas_Daninhas | 02-Historico_Gleba | tipos_de_controle_principais_plantas_daninhas | dim_doencas     | Split por separador; normalização                         |
| Principais_Pragas                             | 02-Historico_Gleba | principais_pragas                             | dim_doencas     | Split por separador; normalização                         |
| Tipos_de_Controle_Principais_Pragas           | 02-Historico_Gleba | tipos_de_controle_principais_pragas           | dim_doencas     | Split por separador; normalização                         |

## 3.3. Mapping da Tabela Origem: `03-Correcao_Solo_Gessagem`

| Campo Fonte                                | Tabela Origem             | Campo DW                                   | Tabela DW                   | Transformação / Agregação                           |
| ------------------------------------------ | ------------------------- | ------------------------------------------ | --------------------------- | --------------------------------------------------- |
| Inscricao                                  | 03-Correcao_Solo_Gessagem | inscricao                                  | dim_inscricao               | Nenhuma                                             |
| BD_Origem                                  | 03-Correcao_Solo_Gessagem | bd_origem                                  | dim_inscricao               | Padronização de maiúsculas                          |
| Data_Inscricao                             | 03-Correcao_Solo_Gessagem | data_inscricao                             | dim_inscricao               | Conversão p/ `YYYY-MM-DD`                           |
| Data_Ultima_Edicao                         | 03-Correcao_Solo_Gessagem | data_ultima_edicao                         | dim_inscricao               | Conversão p/ `YYYY-MM-DD`                           |
| Safra                                      | 03-Correcao_Solo_Gessagem | safra                                      | dim_inscricao               | Padronização (ex.: `2021/2022` → ano_base + rótulo) |
| Categoria                                  | 03-Correcao_Solo_Gessagem | categoria                                  | dim_inscricao               | Normalização                                        |
| Nacional / Regional / Estadual / Municipal | 03-Correcao_Solo_Gessagem | nacional / regional / estadual / municipal | dim_inscricao               | Padronização de UF, acentos e casing                |
| Situacao_Inscricao                         | 03-Correcao_Solo_Gessagem | situacao_inscricao                         | dim_inscricao               | Normalização                                        |
| Auditoria_Realizada                        | 03-Correcao_Solo_Gessagem | auditoria_realizada                        | dim_inscricao               | Normalização (Sim/Não)                              |
| Classificado                               | 03-Correcao_Solo_Gessagem | classificado                               | dim_inscricao               | Normalização (Sim/Não)                              |
| Status_Classificacao                       | 03-Correcao_Solo_Gessagem | status_classificacao                       | dim_inscricao               | Normalização                                        |
| Id_Produtor                                | 03-Correcao_Solo_Gessagem | id_produtor                                | dim_produtor                | Nenhuma                                             |
| Nome_Produtor                              | 03-Correcao_Solo_Gessagem | nome_produtor                              | dim_produtor                | Limpeza de espaços e casing                         |
| Id_Consultor                               | 03-Correcao_Solo_Gessagem | id_consultor                               | dim_consultor               | Nenhuma                                             |
| Nome_Consultor                             | 03-Correcao_Solo_Gessagem | nome_consultor                             | dim_consultor               | Limpeza de espaços e casing                         |
| Nome_Propriedade                           | 03-Correcao_Solo_Gessagem | nome_propriedade                           | dim_propriedade             | Limpeza de espaços                                  |
| Registro_CAR_Propriedade                   | 03-Correcao_Solo_Gessagem | registro_car_propriedade                   | dim_propriedade             | Nenhuma                                             |
| Gleba_Inscrita                             | 03-Correcao_Solo_Gessagem | gleba_inscrita                             | dim_gleba                   | Chave composta com inscrição                        |
| Area_Gleba_ha                              | 03-Correcao_Solo_Gessagem | area_gleba_ha                              | dim_gleba                   | Nenhuma                                             |
| Textura_Solo                               | 03-Correcao_Solo_Gessagem | textura_solo                               | dim_correcao_solo_gessagem  | Normalização                                        |
| Classificacao_Solo                         | 03-Correcao_Solo_Gessagem | classificacao_solo                         | dim_correcao_solo_gessagem  | Normalização                                        |
| Periodo_Correcao                           | 03-Correcao_Solo_Gessagem | periodo_correcao                           | dim_correcao_solo_gessagem  | Normalização                                        |
| Ano_Correcao                               | 03-Correcao_Solo_Gessagem | ano_correcao                               | dim_correcao_solo_gessagem  | Cast p/ inteiro                                     |
| Calcario                                   | 03-Correcao_Solo_Gessagem | calcario                                   | dim_correcao_solo_gessagem  | Normalização                                        |
| Modo_Aplicacao                             | 03-Correcao_Solo_Gessagem | modo_aplicacao                             | dim_correcao_solo_gessagem  | Normalização                                        |
| Periodo_Realizacao_Gessagem                | 03-Correcao_Solo_Gessagem | periodo_realizacao_gessagem                | dim_correcao_solo_gessagem  | Normalização                                        |
| Ano_Gessagem                               | 03-Correcao_Solo_Gessagem | ano_gessagem                               | dim_correcao_solo_gessagem  | Cast p/ inteiro                                     |
| Modo_Aplic_Gesso                           | 03-Correcao_Solo_Gessagem | modo_aplic_gesso                           | dim_correcao_solo_gessagem  | Normalização                                        |
| Dose_Calc_ton_ha                           | 03-Correcao_Solo_Gessagem | dose_calc_ton_ha                           | fato_correcao_solo_gessagem | Nenhuma (ton/ha)                                    |
| Dose_Gesso_ton_ha                          | 03-Correcao_Solo_Gessagem | dose_gesso_ton_ha                          | fato_correcao_solo_gessagem | Nenhuma (ton/ha)                                    |
| Profundidade_Incorporacao_Calcario_cm      | 03-Correcao_Solo_Gessagem | profundidade_incorporacao_calcario_cm      | fato_correcao_solo_gessagem | Nenhuma (cm)                                        |
| Profundidade_Incorporacao_Gesso_cm         | 03-Correcao_Solo_Gessagem | profundidade_incorporacao_gesso_cm         | fato_correcao_solo_gessagem | Nenhuma (cm)                                        |

## 3.4. Mapping da Tabela Origem: `04-Implantacao_Agricola`

| Campo Fonte                                | Tabela Origem           | Campo DW                                   | Tabela DW                 | Transformação / Agregação            |
| ------------------------------------------ | ----------------------- | ------------------------------------------ | ------------------------- | ------------------------------------ |
| Inscricao                                  | 04-Implantacao_Agricola | inscricao                                  | dim_inscricao             | Nenhuma                              |
| BD_Origem                                  | 04-Implantacao_Agricola | bd_origem                                  | dim_inscricao             | Padronização de maiúsculas           |
| Data_Inscricao                             | 04-Implantacao_Agricola | data_inscricao                             | dim_inscricao             | Conversão p/ `YYYY-MM-DD`            |
| Data_Ultima_Edicao                         | 04-Implantacao_Agricola | data_ultima_edicao                         | dim_inscricao             | Conversão p/ `YYYY-MM-DD`            |
| Safra                                      | 04-Implantacao_Agricola | safra                                      | dim_inscricao             | Padronização                         |
| Categoria                                  | 04-Implantacao_Agricola | categoria                                  | dim_inscricao             | Normalização                         |
| Nacional / Regional / Estadual / Municipal | 04-Implantacao_Agricola | nacional / regional / estadual / municipal | dim_inscricao             | Padronização de UF, acentos e casing |
| Id_Produtor                                | 04-Implantacao_Agricola | id_produtor                                | dim_produtor              | Nenhuma                              |
| Nome_Produtor                              | 04-Implantacao_Agricola | nome_produtor                              | dim_produtor              | Limpeza de espaços e casing          |
| Id_Consultor                               | 04-Implantacao_Agricola | id_consultor                               | dim_consultor             | Nenhuma                              |
| Nome_Consultor                             | 04-Implantacao_Agricola | nome_consultor                             | dim_consultor             | Limpeza de espaços e casing          |
| Nome_Propriedade                           | 04-Implantacao_Agricola | nome_propriedade                           | dim_propriedade           | Limpeza de espaços                   |
| Registro_CAR                               | 04-Implantacao_Agricola | registro_car_propriedade                   | dim_propriedade           | Nenhuma                              |
| Gleba_Inscrita                             | 04-Implantacao_Agricola | gleba_inscrita                             | dim_gleba                 | Chave composta com inscrição         |
| Area_Gleba_ha                              | 04-Implantacao_Agricola | area_gleba_ha                              | dim_gleba                 | Nenhuma                              |
| Data_Semeadura                             | 04-Implantacao_Agricola | data_semeadura                             | dim_implantacao_agricola  | Conversão p/ `YYYY-MM-DD`            |
| Fabricante_Cultivar                        | 04-Implantacao_Agricola | fabricante_cultivar                        | dim_implantacao_agricola  | Normalização                         |
| Tamanho_Semente                            | 04-Implantacao_Agricola | tamanho_semente                            | dim_implantacao_agricola  | Normalização                         |
| Vigor_Semente                              | 04-Implantacao_Agricola | vigor_semente                              | dim_implantacao_agricola  | Normalização                         |
| Germinacao_Semente                         | 04-Implantacao_Agricola | germinacao_semente                         | dim_implantacao_agricola  | Normalização                         |
| Arranjo_Espacial                           | 04-Implantacao_Agricola | arranjo_espacial                           | dim_implantacao_agricola  | Normalização                         |
| Sistema_Distribuicao                       | 04-Implantacao_Agricola | sistema_distribuicao                       | dim_implantacao_agricola  | Normalização                         |
| Populacao_Almejadas_plantas_ha             | 04-Implantacao_Agricola | populacao_almejadas_plantas_ha             | fato_implantacao_agricola | Nenhuma (plantas/ha)                 |
| Quantidade_Sementes_kg_ha                  | 04-Implantacao_Agricola | quantidade_sementes_kg_ha                  | fato_implantacao_agricola | Nenhuma (kg/ha)                      |
| Espacamento_Entre_Linhas_cm                | 04-Implantacao_Agricola | espacamento_entre_linhas_cm                | fato_implantacao_agricola | Nenhuma (cm)                         |
| Profundidade_Semeadura                     | 04-Implantacao_Agricola | profundidade_semeadura                     | fato_implantacao_agricola | Nenhuma (cm)                         |
| Abertura_de_Sulco                          | 04-Implantacao_Agricola | abertura_de_sulco                          | fato_implantacao_agricola | Normalização                         |
| Profundidade_Fertilizante                  | 04-Implantacao_Agricola | profundidade_fertilizante                  | fato_implantacao_agricola | Nenhuma (cm)                         |
| Velocidade_Semeadura_km_ha                 | 04-Implantacao_Agricola | velocidade_semeadura_km_ha                 | fato_implantacao_agricola | Nenhuma (km/h)                       |
| Situacao_Inscricao                         | 04-Implantacao_Agricola | situacao_inscricao                         | dim_inscricao             | Normalização                         |
| Auditoria_Realizada                        | 04-Implantacao_Agricola | auditoria_realizada                        | dim_inscricao             | Normalização (Sim/Não)               |
| Classificado                               | 04-Implantacao_Agricola | classificado                               | dim_inscricao             | Normalização (Sim/Não)               |
| Status_Classificacao                       | 04-Implantacao_Agricola | status_classificacao                       | dim_inscricao             | Normalização                         |

## 3.5. Mapping da Tabela Origem: `05-TS`

| Campo Fonte                                | Tabela Origem | Campo DW                                   | Tabela DW               | Transformação / Agregação                    |
| ------------------------------------------ | ------------- | ------------------------------------------ | ----------------------- | -------------------------------------------- |
| Inscricao                                  | 05-TS         | inscricao                                  | dim_inscricao           | Nenhuma                                      |
| BD_Origem                                  | 05-TS         | bd_origem                                  | dim_inscricao           | Padronização de maiúsculas                   |
| Data_Inscricao                             | 05-TS         | data_inscricao                             | dim_inscricao           | Conversão p/ `YYYY-MM-DD`                    |
| Data_Ultima_Edicao                         | 05-TS         | data_ultima_edicao                         | dim_inscricao           | Conversão p/ `YYYY-MM-DD`                    |
| Safra                                      | 05-TS         | safra                                      | dim_inscricao           | Padronização                                 |
| Categoria                                  | 05-TS         | categoria                                  | dim_inscricao           | Normalização                                 |
| Nacional / Regional / Estadual / Municipal | 05-TS         | nacional / regional / estadual / municipal | dim_inscricao           | Padronização de UF, acentos e casing         |
| Id_Produtor                                | 05-TS         | id_produtor                                | dim_produtor            | Nenhuma                                      |
| Nome_Produtor                              | 05-TS         | nome_produtor                              | dim_produtor            | Limpeza de espaços e casing                  |
| Id_Consultor                               | 05-TS         | id_consultor                               | dim_consultor           | Nenhuma                                      |
| Nome_Consultor                             | 05-TS         | nome_consultor                             | dim_consultor           | Limpeza de espaços e casing                  |
| Nome_Propriedade                           | 05-TS         | nome_propriedade                           | dim_propriedade         | Limpeza de espaços                           |
| Registro_CAR                               | 05-TS         | registro_car_propriedade                   | dim_propriedade         | Nenhuma                                      |
| Gleba_Inscrita                             | 05-TS         | gleba_inscrita                             | dim_gleba               | Chave composta com inscrição                 |
| Area_Gleba_ha                              | 05-TS         | area_gleba_ha                              | dim_gleba               | Nenhuma                                      |
| Realizou_TS                                | 05-TS         | realizou_ts                                | dim_tratamento_semente  | Normalização (Sim/Não)                       |
| Onde_Realizou_TS                           | 05-TS         | onde_realizou_ts                           | dim_tratamento_semente  | Padronização                                 |
| Como_Foi_Realizado                         | 05-TS         | como_foi_realizado                         | dim_tratamento_semente  | Normalização                                 |
| Classe_Produto                             | 05-TS         | classe_produto                             | dim_tratamento_semente  | Normalização                                 |
| Fabricante_Produto                         | 05-TS         | fabricante_produto                         | dim_tratamento_semente  | Normalização                                 |
| Produto                                    | 05-TS         | produto                                    | dim_tratamento_semente  | Normalização                                 |
| Unidade                                    | 05-TS         | unidade                                    | dim_tratamento_semente  | Normalização                                 |
| Dose                                       | 05-TS         | dose                                       | fato_tratamento_semente | Nenhuma (unidade conforme registro original) |
| Situacao_Inscricao                         | 05-TS         | situacao_inscricao                         | dim_inscricao           | Normalização                                 |
| Auditoria_Realizada                        | 05-TS         | auditoria_realizada                        | dim_inscricao           | Normalização (Sim/Não)                       |
| Classificado                               | 05-TS         | classificado                               | dim_inscricao           | Normalização (Sim/Não)                       |
| Status_Classificacao                       | 05-TS         | status_classificacao                       | dim_inscricao           | Normalização                                 |

## 3.6. Mapping da Tabela Origem: `06-Adubacao`

| Campo Fonte                                | Tabela Origem | Campo DW                                   | Tabela DW       | Transformação / Agregação                    |
| ------------------------------------------ | ------------- | ------------------------------------------ | --------------- | -------------------------------------------- |
| Inscricao                                  | 06-Adubacao   | inscricao                                  | dim_inscricao   | Nenhuma                                      |
| BD_Origem                                  | 06-Adubacao   | bd_origem                                  | dim_inscricao   | Padronização de maiúsculas                   |
| Data_Inscricao                             | 06-Adubacao   | data_inscricao                             | dim_inscricao   | Conversão p/ `YYYY-MM-DD`                    |
| Data_Ultima_Edicao                         | 06-Adubacao   | data_ultima_edicao                         | dim_inscricao   | Conversão p/ `YYYY-MM-DD`                    |
| Safra                                      | 06-Adubacao   | safra                                      | dim_inscricao   | Padronização                                 |
| Categoria                                  | 06-Adubacao   | categoria                                  | dim_inscricao   | Normalização                                 |
| Nacional / Regional / Estadual / Municipal | 06-Adubacao   | nacional / regional / estadual / municipal | dim_inscricao   | Padronização de UF, acentos e casing         |
| Id_Produtor                                | 06-Adubacao   | id_produtor                                | dim_produtor    | Nenhuma                                      |
| Nome_Produtor                              | 06-Adubacao   | nome_produtor                              | dim_produtor    | Limpeza de espaços e casing                  |
| Id_Consultor                               | 06-Adubacao   | id_consultor                               | dim_consultor   | Nenhuma                                      |
| Nome_Consultor                             | 06-Adubacao   | nome_consultor                             | dim_consultor   | Limpeza de espaços e casing                  |
| Nome_Propriedade                           | 06-Adubacao   | nome_propriedade                           | dim_propriedade | Limpeza de espaços                           |
| Registro_CAR_Proprieade                    | 06-Adubacao   | registro_car_propriedade                   | dim_propriedade | Nenhuma                                      |
| Gleba_Inscrita                             | 06-Adubacao   | gleba_inscrita                             | dim_gleba       | Chave composta com inscrição                 |
| Area_Gleba_ha                              | 06-Adubacao   | area_gleba_ha                              | dim_gleba       | Nenhuma                                      |
| Tipo_Adubacao                              | 06-Adubacao   | tipo_adubacao                              | dim_adubacao    | Normalização                                 |
| Fabricante                                 | 06-Adubacao   | fabricante                                 | dim_adubacao    | Normalização                                 |
| Nome_Comercial                             | 06-Adubacao   | nome_comercial                             | dim_adubacao    | Normalização                                 |
| Unidade                                    | 06-Adubacao   | unidade                                    | dim_adubacao    | Normalização                                 |
| Modo_Aplicacao                             | 06-Adubacao   | modo_aplicacao                             | dim_adubacao    | Padronização                                 |
| Estadio_Fenologico                         | 06-Adubacao   | estadio_fenologico                         | dim_adubacao    | Normalização                                 |
| Origem                                     | 06-Adubacao   | origem                                     | dim_adubacao    | Normalização                                 |
| Momento_Aplicacao                          | 06-Adubacao   | momento_aplicacao                          | dim_adubacao    | Normalização                                 |
| Nitrogenio                                 | 06-Adubacao   | nitrogenio                                 | fato_adubacao   | Nenhuma (kg/ha)                              |
| Fosforo                                    | 06-Adubacao   | fosforo                                    | fato_adubacao   | Nenhuma (kg/ha)                              |
| Potassio                                   | 06-Adubacao   | potassio                                   | fato_adubacao   | Nenhuma (kg/ha)                              |
| Outros_Nutrientes                          | 06-Adubacao   | outros_nutrientes                          | fato_adubacao   | Nenhuma (kg/ha)                              |
| Dose                                       | 06-Adubacao   | dose                                       | fato_adubacao   | Nenhuma (unidade conforme registro original) |
| Dias_Antes_Semeadura                       | 06-Adubacao   | dias_antes_semeadura                       | fato_adubacao   | Nenhuma (dias)                               |
| Dias_Apos_Semeadura                        | 06-Adubacao   | dias_apos_semeadura                        | fato_adubacao   | Nenhuma (dias)                               |
| Situacao_Inscricao                         | 06-Adubacao   | situacao_inscricao                         | dim_inscricao   | Normalização                                 |
| Auditoria_Realizada                        | 06-Adubacao   | auditoria_realizada                        | dim_inscricao   | Normalização (Sim/Não)                       |
| Classificado                               | 06-Adubacao   | classificado                               | dim_inscricao   | Normalização (Sim/Não)                       |
| Status_Classificacao                       | 06-Adubacao   | status_classificacao                       | dim_inscricao   | Normalização                                 |

## 3.7. Mapping da Tabela Origem: `07-Agroquimicos`

| Campo Fonte                                | Tabela Origem   | Campo DW                                   | Tabela DW         | Transformação / Agregação            |
| ------------------------------------------ | --------------- | ------------------------------------------ | ----------------- | ------------------------------------ |
| Inscricao                                  | 07-Agroquimicos | inscricao                                  | dim_inscricao     | Nenhuma                              |
| BD_Origem                                  | 07-Agroquimicos | bd_origem                                  | dim_inscricao     | Padronização de maiúsculas           |
| Data_Inscricao                             | 07-Agroquimicos | data_inscricao                             | dim_inscricao     | Conversão p/ `YYYY-MM-DD`            |
| Data_Ultima_Edicao                         | 07-Agroquimicos | data_ultima_edicao                         | dim_inscricao     | Conversão p/ `YYYY-MM-DD`            |
| Safra                                      | 07-Agroquimicos | safra                                      | dim_inscricao     | Padronização                         |
| Categoria                                  | 07-Agroquimicos | categoria                                  | dim_inscricao     | Normalização                         |
| Nacional / Regional / Estadual / Municipal | 07-Agroquimicos | nacional / regional / estadual / municipal | dim_inscricao     | Padronização de UF, acentos e casing |
| Id_Produtor                                | 07-Agroquimicos | id_produtor                                | dim_produtor      | Nenhuma                              |
| Nome_Produtor                              | 07-Agroquimicos | nome_produtor                              | dim_produtor      | Limpeza de espaços e casing          |
| Id_Consultor                               | 07-Agroquimicos | id_consultor                               | dim_consultor     | Nenhuma                              |
| Nome_Consultor                             | 07-Agroquimicos | nome_consultor                             | dim_consultor     | Limpeza de espaços e casing          |
| Nome_Propriedade                           | 07-Agroquimicos | nome_propriedade                           | dim_propriedade   | Limpeza de espaços                   |
| Registro_CAR_Proprieade                    | 07-Agroquimicos | registro_car_propriedade                   | dim_propriedade   | Nenhuma                              |
| Gleba_Inscrita                             | 07-Agroquimicos | gleba_inscrita                             | dim_gleba         | Chave composta com inscrição         |
| Area_Gleba_ha                              | 07-Agroquimicos | area_gleba_ha                              | dim_gleba         | Nenhuma                              |
| Tipo_Aplicacao                             | 07-Agroquimicos | tipo_aplicacao                             | dim_agroquimicos  | Normalização                         |
| Forma_Aplicacao                            | 07-Agroquimicos | forma_aplicacao                            | dim_agroquimicos  | Normalização                         |
| Estadio_Fenologico                         | 07-Agroquimicos | estadio_fenologico                         | dim_agroquimicos  | Normalização                         |
| Fabricante_Agroquimico                     | 07-Agroquimicos | fabricante_agroquimico                     | dim_agroquimicos  | Normalização                         |
| Classe_Agroquimico                         | 07-Agroquimicos | classe_agroquimico                         | dim_agroquimicos  | Normalização                         |
| Nome_Agroquimico                           | 07-Agroquimicos | nome_agroquimico                           | dim_agroquimicos  | Normalização                         |
| Unidade                                    | 07-Agroquimicos | unidade                                    | dim_agroquimicos  | Normalização                         |
| Nr_Aplicacao                               | 07-Agroquimicos | nr_aplicacao                               | fato_agroquimicos | Nenhuma                              |
| PH_Calda                                   | 07-Agroquimicos | ph_calda                                   | fato_agroquimicos | Nenhuma (pH)                         |
| Volume_Calda_l_ha                          | 07-Agroquimicos | volume_calda_l_ha                          | fato_agroquimicos | Nenhuma (L/ha)                       |
| Dose                                       | 07-Agroquimicos | dose                                       | fato_agroquimicos | Nenhuma (unidade informada)          |
| Situacao_Inscricao                         | 07-Agroquimicos | situacao_inscricao                         | dim_inscricao     | Normalização                         |
| Auditoria_Realizada                        | 07-Agroquimicos | auditoria_realizada                        | dim_inscricao     | Normalização (Sim/Não)               |
| Classificado                               | 07-Agroquimicos | classificado                               | dim_inscricao     | Normalização (Sim/Não)               |
| Status_Classificacao                       | 07-Agroquimicos | status_classificacao                       | dim_inscricao     | Normalização                         |

## 3.8. Mapping da Tabela Origem: `08-Tecnologia`

| Campo Fonte                                | Tabela Origem | Campo DW                                   | Tabela DW         | Transformação / Agregação            |
| ------------------------------------------ | ------------- | ------------------------------------------ | ----------------- | ------------------------------------ |
| Inscricao                                  | 08-Tecnologia | inscricao                                  | dim_inscricao     | Nenhuma                              |
| BD_Origem                                  | 08-Tecnologia | bd_origem                                  | dim_inscricao     | Padronização de maiúsculas           |
| Data_Inscricao                             | 08-Tecnologia | data_inscricao                             | dim_inscricao     | Conversão p/ `YYYY-MM-DD`            |
| Data_Ultima_Edicao                         | 08-Tecnologia | data_ultima_edicao                         | dim_inscricao     | Conversão p/ `YYYY-MM-DD`            |
| Safra                                      | 08-Tecnologia | safra                                      | dim_inscricao     | Padronização                         |
| Categoria                                  | 08-Tecnologia | categoria                                  | dim_inscricao     | Normalização                         |
| Nacional / Regional / Estadual / Municipal | 08-Tecnologia | nacional / regional / estadual / municipal | dim_inscricao     | Padronização de UF, acentos e casing |
| Id_Produtor                                | 08-Tecnologia | id_produtor                                | dim_produtor      | Nenhuma                              |
| Nome_Produtor                              | 08-Tecnologia | nome_produtor                              | dim_produtor      | Limpeza de espaços e casing          |
| Id_Consultor                               | 08-Tecnologia | id_consultor                               | dim_consultor     | Nenhuma                              |
| Nome_Consultor                             | 08-Tecnologia | nome_consultor                             | dim_consultor     | Limpeza de espaços e casing          |
| Nome_Propriedade                           | 08-Tecnologia | nome_propriedade                           | dim_propriedade   | Limpeza de espaços                   |
| Registro_CAR_Proprieade                    | 08-Tecnologia | registro_car_propriedade                   | dim_propriedade   | Nenhuma                              |
| Gleba_Inscrita                             | 08-Tecnologia | gleba_inscrita                             | dim_gleba         | Chave composta com inscrição         |
| Area_Gleba_ha                              | 08-Tecnologia | area_gleba_ha                              | dim_gleba         | Nenhuma                              |
| Usa_Agricultura_Precisao                   | 08-Tecnologia | usa_agricultura_precisao                   | dim_tecnologia    | Normalização (Sim/Não)               |
| Nivel_Utilizacao                           | 08-Tecnologia | nivel_utilizacao                           | dim_tecnologia    | Normalização                         |
| Tecnologia_Agricultura_de_Precisao         | 08-Tecnologia | tecnologia_agricultura_de_precisao         | dim_tecnologia    | Normalização                         |
| Plantadeira_Fabricante                     | 08-Tecnologia | plantadeira_fabricante                     | dim_plantadeira   | Padronização                         |
| Plantadeira_Modelo                         | 08-Tecnologia | plantadeira_modelo                         | dim_plantadeira   | Padronização                         |
| Plantadeira_Ano                            | 08-Tecnologia | plantadeira_ano                            | dim_plantadeira   | Cast p/ inteiro                      |
| Distribuicao_Semente                       | 08-Tecnologia | distribuicao_semente                       | dim_plantadeira   | Normalização                         |
| Tem_Caixa_Adubo                            | 08-Tecnologia | tem_caixa_adubo                            | dim_plantadeira   | Normalização (Sim/Não)               |
| Utilizou_Caixa_Adubo                       | 08-Tecnologia | utilizou_caixa_adubo                       | dim_plantadeira   | Normalização (Sim/Não)               |
| Numero_Linhas                              | 08-Tecnologia | numero_linhas                              | fato_plantadeira  | Nenhuma (unidade: linhas)            |
| Abertura_Sulco                             | 08-Tecnologia | abertura_sulco                             | fato_plantadeira  | Normalização                         |
| Velocidade_Plantadeira_km_h                | 08-Tecnologia | velocidade_plantadeira_km_h                | fato_plantadeira  | Nenhuma (km/h)                       |
| Potencia_Trator_cv                         | 08-Tecnologia | potencia_trator_cv                         | fato_plantadeira  | Nenhuma (CV)                         |
| Pulverizador_Fabricante                    | 08-Tecnologia | pulverizador_fabricante                    | dim_pulverizador  | Padronização                         |
| Pulverizador_Modelo                        | 08-Tecnologia | pulverizador_modelo                        | dim_pulverizador  | Padronização                         |
| Pulverizador_Ano                           | 08-Tecnologia | pulverizador_ano                           | dim_pulverizador  | Cast p/ inteiro                      |
| Pulverizador_Bicos                         | 08-Tecnologia | pulverizador_bicos                         | dim_pulverizador  | Normalização                         |
| Bico_Pulv_1                                | 08-Tecnologia | bico_pulv_1                                | dim_pulverizador  | Normalização                         |
| Bico_Pulv_2                                | 08-Tecnologia | bico_pulv_2                                | dim_pulverizador  | Normalização                         |
| Bico_Pulv_3                                | 08-Tecnologia | bico_pulv_3                                | dim_pulverizador  | Normalização                         |
| Pulverizador_Comprimento_Barra_m           | 08-Tecnologia | pulverizador_comprimento_barra_m           | fato_pulverizador | Nenhuma (m)                          |
| Pulverizador_Velocidade_km_h               | 08-Tecnologia | pulverizador_velocidade_km_h               | fato_pulverizador | Nenhuma (km/h)                       |
| Pulverizador_Volume_Tanque_l               | 08-Tecnologia | pulverizador_volume_tanque_l               | fato_pulverizador | Nenhuma (L)                          |
| Colhedora_Fabricante                       | 08-Tecnologia | colhedora_fabricante                       | dim_colhedora     | Padronização                         |
| Colhedora_Modelo                           | 08-Tecnologia | colhedora_modelo                           | dim_colhedora     | Padronização                         |
| Colhedora_Ano                              | 08-Tecnologia | colhedora_ano                              | dim_colhedora     | Cast p/ inteiro                      |
| Colhedora_Tipo_Plataforma                  | 08-Tecnologia | colhedora_tipo_plataforma                  | dim_colhedora     | Normalização                         |
| Volume_Tanque_Graneleiro_l                 | 08-Tecnologia | volume_tanque_graneleiro_l                 | fato_colhedora    | Nenhuma (L)                          |
| Largura_Plataforma_pes                     | 08-Tecnologia | largura_plataforma_pes                     | fato_colhedora    | Nenhuma (pés)                        |
| Velocidade_Colhedora_km_h                  | 08-Tecnologia | velocidade_colhedora_km_h                  | fato_colhedora    | Nenhuma (km/h)                       |
| Situacao_Inscricao                         | 08-Tecnologia | situacao_inscricao                         | dim_inscricao     | Normalização                         |
| Auditoria_Realizada                        | 08-Tecnologia | auditoria_realizada                        | dim_inscricao     | Normalização (Sim/Não)               |
| Classificado                               | 08-Tecnologia | classificado                               | dim_inscricao     | Normalização (Sim/Não)               |
| Status_Classificacao                       | 08-Tecnologia | status_classificacao                       | dim_inscricao     | Normalização                         |

## 3.9. Mapping da Tabela Origem: `09a-Colheita_Custos_2016-2024`

| Campo Fonte                                | Tabela Origem                 | Campo DW                                   | Tabela DW                    | Transformação / Observação         |
| ------------------------------------------ | ----------------------------- | ------------------------------------------ | ---------------------------- | ---------------------------------- |
| Inscricao                                  | 09a-Colheita_Custos_2016a2024 | inscricao                                  | dim_inscricao                | Nenhuma                            |
| BD_Origem                                  | 09a-Colheita_Custos_2016a2024 | bd_origem                                  | dim_inscricao                | Nenhuma                            |
| Data_Inscricao                             | 09a-Colheita_Custos_2016a2024 | data_inscricao                             | dim_inscricao                | Conversão para datetime            |
| Data_Ultima_Edicao                         | 09a-Colheita_Custos_2016a2024 | data_ultima_edicao                         | dim_inscricao                | Conversão para datetime            |
| Safra                                      | 09a-Colheita_Custos_2016a2024 | safra                                      | dim_inscricao                | Nenhuma                            |
| Categoria                                  | 09a-Colheita_Custos_2016a2024 | categoria                                  | dim_inscricao                | Nenhuma                            |
| Nacional / Regional / Estadual / Municipal | 09a-Colheita_Custos_2016a2024 | nacional / regional / estadual / municipal | dim_inscricao                | Nenhuma                            |
| Id_Produtor                                | 09a-Colheita_Custos_2016a2024 | id_produtor                                | dim_produtor                 | Nenhuma                            |
| Nome_Produtor                              | 09a-Colheita_Custos_2016a2024 | nome_produtor                              | dim_produtor                 | Padronização de caixa (title case) |
| Id_Consultor                               | 09a-Colheita_Custos_2016a2024 | id_consultor                               | dim_consultor                | Nenhuma                            |
| Nome_Consultor                             | 09a-Colheita_Custos_2016a2024 | nome_consultor                             | dim_consultor                | Padronização de caixa              |
| Nome_Propriedade                           | 09a-Colheita_Custos_2016a2024 | nome_propriedade                           | dim_propriedade              | Nenhuma                            |
| Registro_CAR_Propriedade                   | 09a-Colheita_Custos_2016a2024 | registro_car_propriedade                   | dim_propriedade              | Nenhuma                            |
| Gleba_Inscrita                             | 09a-Colheita_Custos_2016a2024 | gleba_inscrita                             | dim_gleba                    | Nenhuma                            |
| Area_Gleba_ha                              | 09a-Colheita_Custos_2016a2024 | area_gleba_ha                              | dim_gleba                    | Nenhuma                            |
| Codigo_Auditoria                           | 09a-Colheita_Custos_2016a2024 | codigo_auditoria                           | dim_auditoria                | Nenhuma                            |
| Latitude                                   | 09a-Colheita_Custos_2016a2024 | latitude                                   | dim_auditoria                | Conversão para decimal             |
| Longitude                                  | 09a-Colheita_Custos_2016a2024 | longitude                                  | dim_auditoria                | Conversão para decimal             |
| Altitude                                   | 09a-Colheita_Custos_2016a2024 | altitude                                   | dim_auditoria                | Conversão para decimal             |
| Ciclo_Maturacao_Cultivar                   | 09a-Colheita_Custos_2016a2024 | ciclo_maturacao_cultivar                   | dim_historico_produtividade  | Normalização                       |
| Procedencia_Semente                        | 09a-Colheita_Custos_2016a2024 | procedencia_semente                        | dim_sementes                 | Normalização                       |
| Fatores_Importancia_na_Escolha_do_Cultivar | 09a-Colheita_Custos_2016a2024 | fatores_importancia_na_escolha_do_cultivar | dim_sementes                 | Normalização                       |
| Fator_01                                   | 09a-Colheita_Custos_2016a2024 | fator_01                                   | dim_sementes                 | Normalização                       |
| Fator_02                                   | 09a-Colheita_Custos_2016a2024 | fator_02                                   | dim_sementes                 | Normalização                       |
| Fator_03                                   | 09a-Colheita_Custos_2016a2024 | fator_03                                   | dim_sementes                 | Normalização                       |
| Realizou_Dessecacao                        | 09a-Colheita_Custos_2016a2024 | realizou_dessecacao                        | dim_pesagem                  | Normalização (Sim/Não)             |
| Estadio_Dessecacao                         | 09a-Colheita_Custos_2016a2024 | estadio_dessecacao                         | dim_pesagem                  | Normalização                       |
| Produto_Utilizado_Dessecacao               | 09a-Colheita_Custos_2016a2024 | produto_utilizado_dessecacao               | dim_pesagem                  | Normalização                       |
| Media_Medicao_Area_Auditada_ha             | 09a-Colheita_Custos_2016a2024 | media_medicao_area_auditada_ha             | fato_auditoria               | Nenhuma (ha)                       |
| Materia_Seca_kg_ha                         | 09a-Colheita_Custos_2016a2024 | materia_seca_kg_ha                         | fato_auditoria               | Nenhuma (kg/ha)                    |
| Perda_Colheita_sc_ha                       | 09a-Colheita_Custos_2016a2024 | perda_colheita_sc_ha                       | fato_auditoria               | Nenhuma (sc/ha)                    |
| Produtividade_Media_Retrasada_kg_ha        | 09a-Colheita_Custos_2016a2024 | produtividade_media_retrasada_kg_ha        | fato_historico_produtividade | Nenhuma (kg/ha)                    |
| Produtividade_Media_Passada_kg_ha          | 09a-Colheita_Custos_2016a2024 | produtividade_media_passada_kg_ha          | fato_historico_produtividade | Nenhuma (kg/ha)                    |
| Produtividade_Media_Atual_kg_ha            | 09a-Colheita_Custos_2016a2024 | produtividade_media_atual_kg_ha            | fato_historico_produtividade | Nenhuma (kg/ha)                    |
| Populacao_Plantas_Calculada_ha             | 09a-Colheita_Custos_2016a2024 | populacao_plantas_calculada_ha             | fato_medicao                 | Nenhuma (plantas/ha)               |
| Media_Vagens_Planta                        | 09a-Colheita_Custos_2016a2024 | media_vagens_planta                        | fato_medicao                 | Nenhuma (vagens/planta)            |
| Graos_por_Vagem_01                         | 09a-Colheita_Custos_2016a2024 | graos_por_vagem_01                         | fato_medicao                 | Nenhuma (grãos/vagem)              |
| Graos_por_Vagem_02                         | 09a-Colheita_Custos_2016a2024 | graos_por_vagem_02                         | fato_medicao                 | Nenhuma (grãos/vagem)              |
| Graos_por_Vagem_03                         | 09a-Colheita_Custos_2016a2024 | graos_por_vagem_03                         | fato_medicao                 | Nenhuma (grãos/vagem)              |
| Media_Stand_Plantas                        | 09a-Colheita_Custos_2016a2024 | media_stand_plantas                        | fato_medicao                 | Nenhuma (plantas/ha)               |
| Media_Altura_Plantas                       | 09a-Colheita_Custos_2016a2024 | media_altura_plantas                       | fato_medicao                 | Nenhuma (cm)                       |
| Media_Insercao_Primeira_Vagem              | 09a-Colheita_Custos_2016a2024 | media_insercao_primeira_vagem              | fato_medicao                 | Nenhuma (cm)                       |
| Peso_Fator_01                              | 09a-Colheita_Custos_2016a2024 | peso_fator_01                              | fato_sementes                | Nenhuma (kg)                       |
| Peso_Fator_02                              | 09a-Colheita_Custos_2016a2024 | peso_fator_02                              | fato_sementes                | Nenhuma (kg)                       |
| Peso_Fator_03                              | 09a-Colheita_Custos_2016a2024 | peso_fator_03                              | fato_sementes                | Nenhuma (kg)                       |
| Peso_Mil_Graos_Afericao_Media_kg           | 09a-Colheita_Custos_2016a2024 | peso_mil_graos_afericao_media_kg           | fato_pesagem                 | Nenhuma (kg)                       |
| Custos_Area_Audit                          | 09a-Colheita_Custos_2016a2024 | custos_area_audit                          | fato_custos                  | Nenhuma (R$)                       |
| Custo_Mao_de_Obra                          | 09a-Colheita_Custos_2016a2024 | custo_mao_de_obra                          | fato_custos                  | Nenhuma (R$)                       |
| Custo_Mecanizacao                          | 09a-Colheita_Custos_2016a2024 | custo_mecanizacao                          | fato_custos                  | Nenhuma (R$)                       |
| Custo_Adubacao_Corretivos                  | 09a-Colheita_Custos_2016a2024 | custo_adubacao_corretivos                  | fato_custos                  | Nenhuma (R$)                       |
| Custo_Defensivos                           | 09a-Colheita_Custos_2016a2024 | custo_defensivos                           | fato_custos                  | Nenhuma (R$)                       |
| Custo_Beneficiamentos                      | 09a-Colheita_Custos_2016a2024 | custo_beneficiamentos                      | fato_custos                  | Nenhuma (R$)                       |
| Custo_Semente                              | 09a-Colheita_Custos_2016a2024 | custo_semente                              | fato_custos                  | Nenhuma (R$)                       |
| Custo_Total_ha                             | 09a-Colheita_Custos_2016a2024 | custo_total_ha                             | fato_custos                  | Nenhuma (R$/ha)                    |
| Custo_Total_sc                             | 09a-Colheita_Custos_2016a2024 | custo_total_sc                             | fato_custos                  | Nenhuma (R$/sc)                    |
| Situacao_Inscricao                         | 09a-Colheita_Custos_2016a2024 | situacao_inscricao                         | dim_inscricao                | Nenhuma                            |
| Auditoria_Realizada                        | 09a-Colheita_Custos_2016a2024 | auditoria_realizada                        | dim_inscricao                | Nenhuma                            |
| Classificado                               | 09a-Colheita_Custos_2016a2024 | classificado                               | dim_inscricao                | Nenhuma                            |
| Status_Classificacao                       | 09a-Colheita_Custos_2016a2024 | status_classificacao                       | dim_inscricao                | Nenhuma                            |

## 3.10. Mapping da Tabela Origem: `09b-Colheita_Custos_2016-2024`

| Campo Fonte                                | Tabela Origem                 | Campo DW                                   | Tabela DW       | Transformação / Observação         |
| ------------------------------------------ | ----------------------------- | ------------------------------------------ | --------------- | ---------------------------------- |
| Inscricao                                  | 09b-Colheita_Custos_2016a2024 | inscricao                                  | dim_inscricao   | Nenhuma                            |
| BD_Origem                                  | 09b-Colheita_Custos_2016a2024 | bd_origem                                  | dim_inscricao   | Nenhuma                            |
| Data_Inscricao                             | 09b-Colheita_Custos_2016a2024 | data_inscricao                             | dim_inscricao   | Conversão para datetime            |
| Data_Ultima_Edicao                         | 09b-Colheita_Custos_2016a2024 | data_ultima_edicao                         | dim_inscricao   | Conversão para datetime            |
| Safra                                      | 09b-Colheita_Custos_2016a2024 | safra                                      | dim_inscricao   | Nenhuma                            |
| Categoria                                  | 09b-Colheita_Custos_2016a2024 | categoria                                  | dim_inscricao   | Nenhuma                            |
| Nacional / Regional / Estadual / Municipal | 09b-Colheita_Custos_2016a2024 | nacional / regional / estadual / municipal | dim_inscricao   | Nenhuma                            |
| Id_Produtor                                | 09b-Colheita_Custos_2016a2024 | id_produtor                                | dim_produtor    | Nenhuma                            |
| Nome_Produtor                              | 09b-Colheita_Custos_2016a2024 | nome_produtor                              | dim_produtor    | Padronização de caixa (title case) |
| Id_Consultor                               | 09b-Colheita_Custos_2016a2024 | id_consultor                               | dim_consultor   | Nenhuma                            |
| Nome_Consultor                             | 09b-Colheita_Custos_2016a2024 | nome_consultor                             | dim_consultor   | Padronização de caixa              |
| Nome_Propriedade                           | 09b-Colheita_Custos_2016a2024 | nome_propriedade                           | dim_propriedade | Nenhuma                            |
| Registro_CAR_Propriedade                   | 09b-Colheita_Custos_2016a2024 | registro_car_propriedade                   | dim_propriedade | Nenhuma                            |
| Gleba_Inscrita                             | 09b-Colheita_Custos_2016a2024 | gleba_inscrita                             | dim_gleba       | Nenhuma                            |
| Codigo_Auditoria                           | 09b-Colheita_Custos_2016a2024 | codigo_auditoria                           | dim_auditoria   | Nenhuma                            |
| Latitude                                   | 09b-Colheita_Custos_2016a2024 | latitude                                   | dim_auditoria   | Conversão para decimal             |
| Longitude                                  | 09b-Colheita_Custos_2016a2024 | longitude                                  | dim_auditoria   | Conversão para decimal             |
| Altitude                                   | 09b-Colheita_Custos_2016a2024 | altitude                                   | dim_auditoria   | Conversão para decimal             |
| Densidade_40_a_50                          | 09b-Colheita_Custos_2016a2024 | densidade_40_a_50                          | fato_medicao    | Nenhuma                            |
| Densidade_50_a_60                          | 09b-Colheita_Custos_2016a2024 | densidade_50_a_60                          | fato_medicao    | Nenhuma                            |
| Densidade_60_a_70                          | 09b-Colheita_Custos_2016a2024 | densidade_60_a_70                          | fato_medicao    | Nenhuma                            |
| Densidade_70_a_80                          | 09b-Colheita_Custos_2016a2024 | densidade_70_a_80                          | fato_medicao    | Nenhuma                            |
| Densidade_80_a_90                          | 09b-Colheita_Custos_2016a2024 | densidade_80_a_90                          | fato_medicao    | Nenhuma                            |
| Densidade_90_a_100                         | 09b-Colheita_Custos_2016a2024 | densidade_90_a_100                         | fato_medicao    | Nenhuma                            |
| Situacao_Inscricao                         | 09b-Colheita_Custos_2016a2024 | situacao_inscricao                         | dim_inscricao   | Nenhuma                            |
| Auditoria_Realizada                        | 09b-Colheita_Custos_2016a2024 | auditoria_realizada                        | dim_inscricao   | Nenhuma                            |
| Classificado                               | 09b-Colheita_Custos_2016a2024 | classificado                               | dim_inscricao   | Nenhuma                            |
| Status_Classificacao                       | 09b-Colheita_Custos_2016a2024 | status_classificacao                       | dim_inscricao   | Nenhuma                            |

# 4. Transformações ETL

Após a extração dos dados, a etapa de transformação garante que os registros estejam consistentes, padronizados e preparados para a carga no **modelo dimensional** (tabelas de dimensão e fatos).  As transformações foram organizadas em grupos de regras de negócio aplicadas aos dados.

Inicialmente se aplicam técnicas para corrigir, padronizar e uniformizar as informações, garantindo que o conjunto de dados esteja íntegro e livre de inconsistências antes de avançar para a modelagem.

## 4.1. Aplicação do mapping nas colunas. 

Deve ser aplicado um processo de **padronização de nomenclatura** em todas as colunas das fontes. Esse mapeamento consiste em ajustar os nomes para uma nomenclatura consistente (snake_case) que facilite a leitura e corrija divergências entre a origem e a modelagem alvo

## 4.2. Limpeza e Padronização

| Tipo de Transformação | Colunas Afetadas | Regra de Negócio |
|------------------------|------------------|------------------|
| **Substituição de valores inválidos por NULL** | Todas as colunas com valores `N/D` e `#N/A` | Garantir consistência sem rótulos artificiais ou valores placeholders. |
| **Remoção de caracteres inválidos** | `genero_produtor`, `fabricante_cultivar`, `fabricante_produto`, `tipo_adubacao`, `nome_comercial`, `unidade`, `estadio_fenologico`, `origem`, `fabricante_agroquimico`, `nome_agroquimico`, `tecnologia_agricultura_de_precisao`, `plantadeira_fabricante`, `plantadeira_modelo`, `pulverizador_fabricante`, `pulverizador_modelo`, `bico_pulv_1`, `bico_pulv_2`, `bico_pulv_3`, `colhedora_fabricante`, `colhedora_modelo`, `tipo_plataforma` | Substituir caracteres como `"-"`, `".."`, `"?"`, entre outros, por NULL para manter apenas valores válidos. |
| **Remover valores não alfabéticos** | `safrinha`, `arranjo_espacial`, `fabricante_produto` e `produto` | Eliminar registros com dígitos ou símbolos em campos categóricos. |
| **Normalização de datas** | `data_nascimento_produtor`, `data_nascimento_consultor`, `data_semeadura`, `data_ultima_edicao` | Conversão para formato `YYYY-MM-DD`, seguindo o padrão ISO 8601. |
| **Padronização de categorias** | `unidade`, `nivel_utilizacao` | Ajuste de nomenclaturas e unidades para valores consistentes. |
| **Conversão de intervalos em colunas numéricas** | `tempo_exploracao_agricola_area_inscrita`, `profundidade_atingida`, `tamanho_semente`, `vigor_semente`, `germinacao_semente`, `potencia_trator_cv`, `profundidade_semeadura`, `profundidade_fertilizante` | Transformar intervalos textuais em colunas numéricas mínimas e máximas separadas. |

## 4.3. Tratamento de Valores Numéricos

| Tipo de Transformação | Colunas Afetadas | Regra de Negócio |
|------------------------|------------------|------------------|
| **Remover números negativos** | `tamanho_propriedade`, `numero_linhas`, `total_area_cultivada_soja_propriedade`, `area_agricultavel_propriedade`, `area_cultivada_soja_propriedade` | Valores devem ser positivos. |
| **Remover zeros inválidos** | `tamanho_propriedade` | Tamanho de propriedade não pode ser zero. |
| **Remover outliers estatisticamente** | `tamanho_propriedade`, `media_medicao_area_auditada_ha`, `colhedora_velocidade_km_h`, `colhedora_largura_plataforma_pes`, `media_vagens_planta`, `graos_por_vagem_01`, `graos_por_vagem_02`, `graos_por_vagem_03`, `graos_por_vagem_04`, `media_altura_plantas`, `pulverizador_comprimento_barra_m`, `pulverizador_velocidade_km_h`, `pulverizador_volume_tanque_l`, `peso_mil_graos_afericao_media_kg`, `produtividade_media_retrasada_kg_ha`, `produtividade_media_passada_kg_ha`, `produtividade_media_atual_kg_ha`, `velocidade_semeadura_km_ha` | Aplicação de limites estatísticos |
| **Remover outliers logicamente** | `ano_semeadura_safrinha`, `ano_correcao`, `ano_gessagem`, `colhedora_volume_tanque_graneleiro_l`, `populacao_almejadas_plantas_ha` | Restrições de negócio |

## 4.4. Normalização Geográfica

| Tipo de Transformação | Colunas Afetadas | Regra de Negócio |
|------------------------|------------------|------------------|
| **Latitude** | `latitude` | Converter para micrograus (`*1e6`) e remover valores < -90 ou > 90. |
| **Longitude** | `longitude` | Converter para micrograus (`*1e6`) e remover valores < -180 ou > 180. |
| **Altitude** | `altitude` | Converter para micrograus (`*1e6`) e remover valores < -430 ou > 8.849. |

## 4.5. Transformações Condicionais

Estas transformações aplicam critérios específicos da operação e do negócio para filtrar ou ajustar os dados antes da modelagem.

| Tipo de Transformação | Coluna | Regra de Negócio |
|----------------------|---------------------------|-----------------|
| **Filtragem por faixa numérica** | `produtividade_final_sc_por_ha` | Considerar apenas registros cujo valor esteja entre 50 e 149,09. |


## 4.6. Modelagem de Views

Nessa etapa, os dados limpos são organizados e integrados de acordo com a estrutura das views (dimensão e fatos), visando otimizar consultas e análises. Importante ressaltar que as dimensões foram destacadas no [tópico 1 deste documento](#2-tabelas-de-dimensão) e os fatos [tópico 2 deste documento](#1-tabelas-de-fato).

## 4.7. Integração e Pós-Modelagem de Views

| Transformação | Regra de Negócio |
|---------------|------------------|
| **Concatenação de colunas equivalentes** | Integração de atributos de diferentes fontes em uma mesma dimensão (ex: `dim_inscricao`). |
| **Remoção de duplicatas** | Identificação por chaves naturais ou `inscricao` e retenção do registro mais recente/mais completo. |
| **Criação de Surrogate Keys (SKs)** | Geração de ID sequenciais para dimensões, substituindo chaves naturais. |
| **Lookup de chaves estrangeiras** | Para cada fato, buscar o SK correspondente na dimensão e popular a FK. |

##### Lógica de Remoção de Duplicatas e Consolidação de Dados

Cada dimensão ou tabela fato possui um ou mais atributos que definem a unicidade dos registros, seja um identificador único ou uma combinação de campos. A partir desses atributos, os registros duplicados são identificados e removidos, garantindo que cada dimensão contenha apenas linhas únicas.

após a remoção das duplicatas é aplicada a lógica de retenção para determinar qual registro será mantido quando múltiplos registros possuíam os mesmos valores nos atributos de unicidade. Essa abordagem garante que a dimensão tenha consistência antes da criação das chaves substitutas e do relacionamento com as tabelas fato.

1. Registros mais recentes prevalecem: quando disponível, utiliza-se colunas de datas para manter a linha mais atualizada.  

2. Registros com maior completude de dados: caso as datas sejam iguais ou ausentes, prioriza-se o registro com mais campos preenchidos, garantindo que não se perca informação relevante.  

##### Geração e Uso de Chaves Substitutas no ETL

A utilização de chaves substitutas (Surrogate Keys) é uma prática essencial no processo de modelagem de dados. Essas chaves não possuem significado de negócio, mas são fundamentais para garantir consistência nas relações entre tabelas fato e dimensões.

No processo de modelagem de dados, todas as fontes possuem o identificador `inscricao`, que funciona como Primary Key na origem. Entretanto, na construção das views do Data Warehouse, o objetivo é manter o uso do `inscricao` apenas na dimensão central `dim_inscricao`, enquanto as demais dimensões e tabelas fato se relacionam a ela por meio de chaves substitutas (Surrogate Keys).

O processo funciona da seguinte maneira:

1. Ao criar as views das dimensões e fatos, cada tabela recebe uma **chave substituta sequencial**, que substitui o uso direto do identificador de negócio (`inscricao`).  
2. As relações entre dimensões e fatos são estabelecidas utilizando essas SKs, garantindo consistência e integridade referencial.  
3. Após a criação das SKs e o estabelecimento dos relacionamentos, o identificador original `inscricao` pode ser removido das demais dimensões e fatos, mantendo-o apenas em `dim_inscricao`.

Vantagens de usar IDs sequenciais como SKs:

- Valores inteiros ocupam menos espaço e tornam junções mais rápidas.  
- A ordenação natural dos números sequenciais simplifica auditoria e depuração.  
- Alterações nos identificadores de negócio não afetam a integridade do modelo dimensional.  
- Evita propagação de identificadores longos ou complexos pelas tabelas.

Em resumo, a criação de chaves substitutas sequenciais permite que o modelo dimensional funcione de forma consistente e eficiente, centralizando o uso do `inscricao` em `dim_inscricao` e mantendo todas as demais tabelas referenciando apenas os IDs internos.

## 4.7. Resultado Final

Ao final, os dados passam a:
- Estar livres de inconsistências, duplicações e outliers.  
- Ter valores padronizados em datas, categorias, medidas e coordenadas.
- Contar com Surrogate Keys para integração consistente.
- Permitir a criação de views bem definidas, com regras de negócio explícitas.

# 5. Diagrama de tabelas dimensão e fato - V1

O diagrama abaixo apresenta a estrutura do cubo de dados, mostrando as **tabelas de dimensão** e **tabelas fato**, bem como os **relacionamentos** entre elas.

As tabelas de dimensão contêm informações detalhadas e descritivas (como produtores, pesagens e inscrições), enquanto as tabelas fato registram métricas quantitativas.

![Diagrama de tabelas dimensão e fato](images/data_cube_diagram.png)

# 6. Diagrama de tabelas dimensão e fato - V2

Com os feedbacks e correções aplicadas na sprint 1, o diagrama de tabelas dimensão e fato foi atualizado. Abaixo está o novo diagrama, seguindo esta documentação.

![Diagrama de tabelas dimensão e fato](images/data_cube_diagram_v2.png)

> Fonte principal dos dados foi análise contínua das planilhas fornecidas pelo parceiro CESB.
> Chat Utilizado: [ChatGPT](https://chatgpt.com/share/689fe9b0-960c-8005-a916-b12a873ad6a4)
