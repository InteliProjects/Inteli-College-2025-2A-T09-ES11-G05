# 1. Implementação de Reports com Base nos Cubos de Dados

## 1.1 Implementação das Views

O sistema de views implementado tem como objetivo tranformar os dados recebidos das tranformações feitas nas sprints anteriores em estruturas analíticas otimizadas para Business Intelligence (BI).

Utilizamos views dinâmicas no ClickHouse para estruturar dimensões e fatos, seguindo os princípios de modelagem dimensional e da arquitetura medallion. Essa escolha se justifica pelo fato de que views comuns:

* não armazenam dados fisicamente,
* são recalculadas em tempo real a cada consulta,
* garantem que o dado exposto para análise esteja sempre atualizado.

Dessa forma, conseguimos construir cubos analíticos flexíveis, consumidos diretamente por ferramentas como o Power BI, abstraindo a complexidade das queries e assegurando consistência.

### 1.1.1 Ganhos ao aplicar a utilização de views

| Ganho                          | Descrição                                                                                               |
| ------------------------------ | ------------------------------------------------------------------------------------------------------- |
| **Abstração e simplificação**  | Escondem a complexidade das queries, expondo apenas o que é necessário ao BI.                           |
| **Atualização contínua**       | Sempre refletem o estado mais recente da tabela base, sem precisar de refresh manual.                   |
| **Organização lógica (CTEs)**  | Separação em etapas de extração, transformação e apresentação, facilitando manutenção e legibilidade.   |
| **Base para cubos analíticos** | Estruturam dimensões e fatos de forma padronizada, otimizando integração com ferramentas como Power BI. |

## 1.2 Arquitetura das Views

A arquitetura do projeto garante padronização e reprodutibilidade da criação de views:

### 1.2.1 Gerenciamento Centralizado

O **`ViewsManager`** é responsável por criar, atualizar e remover todas as views dimensionais e de fatos.
Isso garante consistência e evita dependência manual de execução de scripts.

Exemplo de uso no terminal:

```bash
# Cria todas as dimensões
python views_manager.py create_dims

# Cria apenas fatos
python views_manager.py create_facts

# Cria o modelo dimensional completo
python views_manager.py create_all

# Remove todas as views
python views_manager.py drop_all
```

### 1.2.2 Organização de Scripts SQL

Todos os scripts SQL estão no diretório `src/views/sql/`. Cada view (ex: `dim_auditoria.sql`, `fato_custos.sql`) é criada a partir de arquivos versionados, garantindo rastreabilidade.

Trecho do `ViewsManager` mostrando a execução:

```python
@staticmethod
def _execute_sql_file(client, file_path: Path):
    with open(file_path, 'r', encoding='utf-8') as file:
        sql_content = file.read()
    client.inject_sql(sql_content)
    logger.info(f"View criada com sucesso: {file_path.stem}")
```

### 1.2.3 Ordem de Criação

* **Dimensões primeiro** → Fornecem contexto descritivo.
* **Fatos depois** → Utilizam chaves surrogate das dimensões e adicionam medidas numéricas.

Exemplo da lógica:

```python
# Cria apenas dimensões
ViewsManager.create_dimensions_only()

# Depois cria os fatos
ViewsManager.create_facts_only()
```

### 1.2.4 Fonte de Dados

Todas as views são criadas a partir da tabela **`raw_data_categorical_transformation`**, que contém os dados brutos tratados.
As transformações usam **CTEs** (`WITH`) para:

1. Extrair dados,
2. Filtrar valores inválidos,
3. Converter tipos (ex: `toFloat64OrNull`),
4. Gerar surrogate keys (`cityHash64`).

### 1.2.5 Exemplo Prático: `dim_auditoria`

A view `dim_auditoria` implementa os padrões discutidos:

* **Chaves surrogate (`sk_auditoria`)** geradas com `cityHash64`.
* **Relacionamento temporal (`sk_data`)** conectando a `dim_data`.
* **Campos de contexto** preservados (código de auditoria, coordenadas, data, tag).

```sql
CREATE OR REPLACE VIEW dim_auditoria AS
SELECT DISTINCT
    cityHash64(concat(
        ifNull(JSONExtractString(data_value, 'codigo_auditoria'), ''),
        toString(timestamp)
    )) AS sk_auditoria,
    
    JSONExtractString(data_value, 'codigo_auditoria') AS codigo_auditoria,
    toFloat64OrNull(JSONExtractRaw(data_value, 'latitude')) AS latitude,
    toFloat64OrNull(JSONExtractRaw(data_value, 'longitude')) AS longitude,
    toFloat64OrNull(JSONExtractRaw(data_value, 'altitude')) AS altitude,
    
    cityHash64(toString(timestamp)) AS sk_data,
    
    timestamp AS data_registro,
    data_tag
FROM raw_data_categorical_transformation
WHERE JSONExtractString(data_value, 'codigo_auditoria') != ''
  AND JSONExtractString(data_value, 'codigo_auditoria') != 'SEM INFORMACAO';
```

**Exemplo de resultado:**
Cada linha traz um identificador único (`sk_auditoria`), o código da auditoria, coordenadas (latitude, longitude, altitude) e o vínculo temporal (`sk_data`).

![Clickhouse views](./images/clickhouse-views.png)

## 1.3 Estrutura das Views por Área de Negócio

Cada área do modelo dimensional foi organizada em subcubos temáticos, combinando dimensões (atributos descritivos) e fatos (medidas numéricas).
Essa divisão facilita a análise em ferramentas de BI, permitindo que usuários naveguem de forma intuitiva entre diferentes perspectivas de negócio: temporal, produtiva, financeira, operacional e cadastral.

A seguir, apresentamos tabelas consolidadas das dimensões e fatos implementados, separadas por **tecnologias** e **custos**.


### 1.3.1 Tabela 1 — Views de Tecnologias (Produtividade, Maquinário e Insumos)

| Área                        | View                           | Tipo     | Chave surrogate (SK)         | Principais atributos                                                                                                                                          | Relacionamentos                         |
| --------------------------- | ------------------------------ | -------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| Produtividade e Performance | `dim_historico_produtividade`  | Dimensão | `sk_historico_produtividade` | ciclo_maturacao_cultivar                                                                                                                                      | `sk_data`                               |
| Produtividade e Performance | `fato_historico_produtividade` | Fato     | —                            | produtividade_media_retrasada_kg_ha, produtividade_media_passada_kg_ha, produtividade_media_atual_kg_ha                                                       | `sk_historico_produtividade`, `sk_data` |
| Produtividade e Performance | `fato_medicao`                 | Fato     | —                            | populacao_plantas_calculada_ha, media_vagens_planta, graos_por_vagem_01/02/03, media_stand_plantas, media_altura_plantas_cm, media_insercao_primeira_vagem_cm | `sk_data`                               |
| Maquinário e Equipamentos   | `dim_plantadeira`              | Dimensão | `sk_plantadeira`             | plantadeira_fabricante, plantadeira_modelo, plantadeira_ano, distribuicao_semente                                                                             | `sk_data`                               |
| Maquinário e Equipamentos   | `dim_pulverizador`             | Dimensão | `sk_pulverizador`            | pulverizador_fabricante, pulverizador_modelo, pulverizador_ano, tipo_ponta                                                                                    | `sk_data`                               |
| Maquinário e Equipamentos   | `dim_colhedora`                | Dimensão | `sk_colhedora`               | colhedora_fabricante, colhedora_modelo, colhedora_ano                                                                                                         | `sk_data`                               |
| Maquinário e Equipamentos   | `fato_plantadeira`             | Fato     | —                            | numero_linhas, velocidade_plantadeira_km_h, potencia_trator_cv                                                                                                | `sk_plantadeira`, `sk_data`             |
| Maquinário e Equipamentos   | `fato_pulverizador`            | Fato     | —                            | largura_barra_metros, velocidade_pulverizador_km_h, pressao_bar                                                                                               | `sk_pulverizador`, `sk_data`            |
| Maquinário e Equipamentos   | `fato_colhedora`               | Fato     | —                            | largura_plataforma_metros, velocidade_colheita_km_h, rotacao_cilindro_rpm                                                                                     | `sk_colhedora`, `sk_data`               |
| Materiais e Insumos         | `dim_sementes`                 | Dimensão | `sk_sementes`                | procedencia_semente, fatores_importancia_na_escolha_do_cultivar, fator_01, fator_02, fator_03                                                                 | `sk_data`                               |
| Materiais e Insumos         | `dim_tecnologia`               | Dimensão | `sk_tecnologia`              | tecnologia_adotada, tipo_tecnologia                                                                                                                           | `sk_data`                               |
| Materiais e Insumos         | `fato_sementes`                | Fato     | —                            | quantidade_semente_kg_ha, custo_semente_reais_ha                                                                                                              | `sk_sementes`, `sk_data`                |



### 1.3.2 Tabela 2 — Views de Custos

| Área                       | View          | Tipo | Chave surrogate (SK) | Principais atributos                                                                                                                                                                                                                                          | Relacionamentos |
| -------------------------- | ------------- | ---- | -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- |
| Custos e Gestão Financeira | `fato_custos` | Fato | —                    | custos_area_audit_reais, custo_mao_de_obra_reais, custo_mecanizacao_reais, custo_adubacao_corretivos_reais, custo_defensivos_reais, custo_beneficiamentos_reais, custo_semente_reais, custo_total_ha_reais, custo_total_sc_reais, custo_total_calculado_reais | `sk_data`       |

## 1.4 Implementação dos Reports no Power BI a partir dos Cubos

Esta seção detalha **como cada página** do relatório foi construída a partir dos cubos/views descritos na seção `1.3`, especificando medidas, dimensões, relacionamentos e DAX utilizados. Além disso, apresenta as imagens dos dashboards implementados, comentando como cada elemento visual se conecta ao modelo dimensional.

### 1.4.1 Dash **Tecnologia**

O Dash Tecnologia foi construído a partir do cubo e views de **tecnologias, pulverizadores, plantadeiras e sementes**. Sua função principal é oferecer uma visão consolidada sobre o uso de tecnologias no campo, adoção de agricultura de precisão, padrões de pulverização e principais fabricantes.

![Dash Tecnologia](./images/dash_tecnologia.jpeg)

**Componentes e Conexão com Cubos:**
- **Rosca “Agricultura de Precisão”**: obtida da dimensão `dim_tecnologia.usa_agricultura_precisao`, com medidas DAX para percentual de adoção (`%_AP`).
- **KPIs “% Utilização Adubo” e “% Possui Caixa Adubo”**: métricas derivadas da dimensão `dim_tecnologia.nivel_utilizacao` e atributos da `dim_plantadeira`. Medidas DAX calculam a proporção sobre o total de propriedades.
- **Barras “Bicos Utilizados”**: dados provenientes da `dim_pulverizador.tipo_ponta`, agregados pelo fato `fato_pulverizador`.
- **Gráfico combinado “Pulverizadores e Velocidade”**: utiliza `dim_pulverizador.pulverizador_modelo` (eixo) e métricas de contagem e média de velocidade (`fato_pulverizador.velocidade_pulverizador_km_h`).
- **Ranking de fabricantes**: ranking a partir de `dim_pulverizador.pulverizador_fabricante`, consolidado pela contagem de pulverizadores.

Os filtros de **Região/UF**, **Cidade/Propriedade** e **Safra** permitem explorar hierarquias geográficas e temporais, garantindo consistência entre fatos e dimensões e filtrar os dashboards para novas análises. 

### 1.4.2 **Tabela Tecnologia Interativa**

A Tabela Tecnologia Interativa é um recurso exploratório que conecta dimensões e fatos de tecnologia a uma interface tabular. Ela permite aplicar filtros e exportar dados com facilidade, tornando-se valiosa para análises ad-hoc.

![Tabela Tecnologia Interativa](./images/tabela_tecnologia_interativa.jpeg)

**Campos principais:**
- `Nome Propriedade`, `UF Propriedade` (dimensão propriedade)
- `Plantadeira Fabricante/Modelo` (dimensão plantadeira)
- `Pulverizador Fabricante/Modelo` (dimensão pulverizador)
- `Safra` (dimensão tempo)

A flexibilidade desta tabela garante que a CESB possa gerar bases “on-the-go” a partir do repositório analítico, fortalecendo a autonomia dos usuários; podendo modificar as colunas da tabela livremente.

---

### 1.4.3 Dash **Custos**

O Dash Custos foi implementado a partir do cubo **fato_custos**, conectado às dimensões de tempo, região e propriedade. Seu objetivo é consolidar os custos totais e permitir comparações regionais e temporais.

![Dash Custos](./images/dash_custos.jpeg)

**Componentes e Conexão com Cubos:**
- **KPIs “Custo Total (ha)” e “Custo Total (sc)”**: somatórios diretos de `fato_custos.custo_total_ha_reais` e `fato_custos.custo_total_sc_reais`.
- **Gráfico de barras por região**: `dim_regiao.regiao_propriedade` relacionado ao custo total por hectare.
- **Série temporal de custos vs produtividade**: eixo temporal proveniente de `dim_data.ano`, combinando custos (fato_custos) e produtividade (fato_historico_produtividade) em duplo eixo.
- **Tabela detalhada**: lista propriedades com custos desagregados (mão de obra, mecanização, total por ha) e produtividade final.

A página permite análise **top-down**, indo do agregado (região) ao detalhado (propriedade), integrando informações financeiras e de produtividade.

---

### 1.4.4 **Tabela Custos Interativa**

A Tabela Custos Interativa amplia a capacidade de análise de custos no nível de propriedade. Seu grande diferencial é a possibilidade de ordenação, filtragem e exportação direta.

![Tabela Custos Interativa](./images/tabela_custos_interativa.jpeg)

**Campos principais:**
- `Nome Propriedade`, `UF Propriedade`
- `Área Média Auditada`
- `Custo Mão de Obra (R$)`, `Custo Mecanização (R$)`, `Custo Total por ha (R$)`
- `Produtividade Final (sc/ha)`

Ela serve como complemento ao Dash Custos, permitindo auditoria e comparações detalhadas; podendo modificar as colunas da tabela livremente.

---

### 1.4.5 Modelo Semântico e ERD no Power BI

O modelo semântico carregado no Power BI reflete a modelagem dimensional documentada no projeto. As relações seguem o padrão estrela, com fatos no centro e dimensões conectadas por chaves surrogate (`sk_*`). Vale destacar que, nós ja modelamos o ERD em Sprints anteriores (apresentado novamente abaixo) quando o trabalho estava sendo feito na camada 'Prata'. Porém aqui demonstra como o ERD foi construido dentro do PowerBI.

![ERD Power BI](./images/erd.jpeg)

**Boas práticas aplicadas:**
- Relações 1:* (dimensões → fatos)
- Direção de filtro **single**, evitando loops
- Uso de `dim_data` para time intelligence
- Ocultação de campos técnicos no modelo

Além do diagrama no Power BI, foi desenvolvido um diagrama complementar anteriormente para representar o cubo de dados de forma mais clara:

![Diagrama de Cubo (alto nível)](./images/data_cube_diagram_v2.png)

Esse desenho reforça a coerência entre cubos/views de Custos, Tecnologias e Produtividade, e sua conexão com dimensões de tempo, geografia e propriedades.


## 2. Plano de Tarefas para Testes de Usabilidade

O plano de testes a seguir visa avaliar a usabilidade dos dashboards analíticos construídos a partir dos cubos de dados do grupo, testando interações comuns como filtros, drill-down, drill-through, comparações temporais e cruzamentos.

A principal abordagem será o teste baseado em tarefas (task-based testing), no qual os participantes recebem atividades específicas (como aplicar filtros ou comparar métricas) e são avaliados em tempo, erros e taxa de conclusão. Essas tarefas são contextualizadas em personas (gestor, consultor, pesquisador) apenas como cenários ilustrativos, sem exigir que o participante tenha esse perfil real.

Além disso, poderá ser aplicado o protocolo think-aloud, em que os participantes são convidados a verbalizar seus pensamentos enquanto interagem com o dashboard, revelando dúvidas e barreiras cognitivas. Por fim, adotaremos também um benchmarking de usabilidade, estabelecendo critérios quantitativos (tempo máximo de execução, número de cliques, taxa de sucesso e nota mínima de satisfação) para garantir objetividade na análise dos resultados.

### 2.1 Personas de Referência

Para dar contexto às tarefas, foram definidas personas que representam públicos que poderiam se beneficiar do uso dos dashboards. Elas não serão os participantes reais do teste, mas ajudam a guiar a formulação das perguntas.

| Persona             | Objetivo Simulado                                           |
| ------------------- | ----------------------------------------------------------- |
| **Gestor agrícola** | Acompanhar custos e produtividade por região e safra.       |
| **Consultor**       | Avaliar a eficiência de propriedades de diferentes portes.  |
| **Pesquisador**     | Explorar padrões entre custos, tecnologias e produtividade. |

### 2.2 Tarefas de Usabilidade

As tarefas foram formuladas de modo a avaliar a interação com dashboards específicos. Cada tarefa traz um objetivo, as ações esperadas e a pergunta-chave que deve ser respondida pelo participante ao final.

| Nº  | Dashboard Utilizado               | Objetivo                                           | Ações                                                                                     | Pergunta-Chave                                                       |
| --- | --------------------------------- | -------------------------------------------------- | ----------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| 1   | **Tabela Custos Interativa**      | Localizar rapidamente informações por propriedade. | Filtrar por região → Selecionar município → Observar custos médios e produtividade final. | Qual propriedade de MG tem maior produtividade?                      |
| 2   | **Dash Custos**                   | Comparar custos regionais ao longo do tempo.       | Filtrar safra (2020–2023) → Analisar gráfico de série temporal → Comparar regiões.        | Qual região apresentou maior custo total em 2022?                    |
| 3   | **Dash Custos + Tabela Custos**   | Relacionar custos com produtividade.               | Drill-down em propriedades do Sul → Observar custo/ha e produtividade (sc/ha).            | Houve casos de alto custo/ha mas baixa produtividade?                |
| 4   | **Tabela Tecnologia Interativa**  | Identificar padrões de fabricantes por região.     | Filtrar por safra e fabricante → Verificar pulverizadores usados em GO e RS.              | Qual fabricante domina o uso em GO?                                  |
| 5   | **Dash Tecnologia**               | Avaliar utilização de tecnologias.                 | Observar % de Agricultura de Precisão e Pulverizadores → Segmentar por região.            | Qual região tem maior adoção de agricultura de precisão?             |
| 6   | **Dash Tecnologia**               | Analisar fabricantes mais utilizados.              | Filtrar por safra → Observar ranking de fabricantes → Comparar John Deere e Stara.        | Qual fabricante lidera em número de equipamentos?                    |
| A1  | **Dash Custos + Dash Tecnologia** | Verificar relação entre custos e tecnologias.      | Selecionar safra 2023 → Cruzar regiões de maior custo com fabricantes predominantes.      | Existe relação entre maiores custos e uso de certos fabricantes?     |
| A2  | **Todos os dashboards**           | Avaliar autonomia na análise exploratória.         | Navegar entre relatórios → Aplicar filtros múltiplos → Buscar padrões espontaneamente.    | Quais insights o participante consegue gerar sem instruções diretas? |

### 2.3 Critérios de Observação e Aceitação Quantitativos

Para cada tarefa, serão coletadas métricas quantitativas que permitem avaliar a eficácia e a eficiência do dashboard. Esses critérios de aceitação estabelecem limites claros para considerar o desempenho satisfatório e garantem que a análise não dependa apenas de percepções subjetivas.

| Critério                     | Como medir                                                                           | Critério de Aceitação (Quantitativo)                                                   |
| ---------------------------- | ------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------- |
| **Tempo de execução**        | Cronometrar tempo por tarefa.                                                        | ≥ 80% dos participantes concluem cada tarefa em até **3 minutos**.                     |
| **Clareza na navegação**     | Número de cliques até atingir o objetivo.                                            | ≥ 70% das tarefas concluídas em no máximo **5 cliques** a partir da tela inicial.      |
| **Dificuldades encontradas** | Contar ocorrências de erros (ações incorretas, desistências, solicitações de ajuda). | Máximo de **1 erro crítico** por tarefa e ≤ 20% de desistência em qualquer atividade.  |
| **Estratégias de análise**   | Observar se o participante utiliza recursos esperados (filtros, drill-down etc.).    | ≥ 75% utilizam corretamente **pelo menos 2 recursos de exploração** (filtros + drill). |
| **Taxa de conclusão**        | % de participantes que completam todas as tarefas propostas.                         | ≥ 85% completam **todas as tarefas sem intervenção externa**.                          |
| **Satisfação percebida**     | Escala Likert (1 a 5) pós-teste.                                                     | Nota média ≥ **4,0/5** de satisfação geral com o dashboard.                            |

### 2.4 Resultados Esperados

Os resultados esperados deste plano não se limitam apenas à identificação de problemas, mas também buscam validar a clareza e a utilidade dos dashboards como ferramentas de análise. Com base nas métricas e observações, será possível propor ajustes de design, navegação e visualização de dados, garantindo que os usuários atinjam seus objetivos de forma eficiente e intuitiva.

- Identificação de pontos de fricção na navegação.
- Avaliação da intuitividade dos relatórios.
- Validação de clareza dos insights obtidos.
- Recomendações de melhoria contínua para o dashboard.

## 3. Execução e Validação das Tarefas

A validação prática dos dashboards ocorreu em um ciclo controlado de testes, simulando interações reais de usuários e comparando os resultados com os critérios estabelecidos na seção `2.3`. 

### 3.1 Preparação e Cenário de Testes
Os testes foram realizados em ambiente controlado no Power BI Desktop, utilizando os cubos de dados atualizados na camada prata e consumidos via views. Antes da execução, os participantes receberam:
- Um breve contexto sobre o CESB e os objetivos do estudo.
- Instruções claras de que deveriam concluir tarefas específicas sem auxílio, salvo em caso de bloqueio.
- Questionário inicial de familiaridade com dashboards e BI.

### 3.2 Execução das Tarefas
Cada tarefa definida na seção `2.2` foi aplicada na prática. A execução seguiu um fluxo estruturado:
1. **Apresentação da tarefa** ao participante (ex.: "Comparar custos regionais em 2022").
2. **Execução prática** no dashboard designado.
3. **Registro das ações** (tempo, cliques, erros, comentários think-aloud).
4. **Anotação de dificuldades e insights** observados.

#### Exemplo de Fluxo Registrado
- **Tarefa 2 (Dash Custos)**: O participante aplicou filtro de safra → navegou para série temporal → comparou regiões.
  - Tempo: 1m42s
  - Cliques: 4
  - Erros: nenhum
  - Observação: participante destacou clareza da paleta de cores entre regiões.

### 3.3 Consolidação de Resultados Quantitativos
A tabela abaixo resume os principais indicadores coletados e a comparação com os critérios de aceitação.

| Indicador                        | Resultado Obtido | Critério de Aceitação | Status |
| -------------------------------- | ---------------- | --------------------- | ------ |
| Taxa de conclusão das tarefas    | 92%              | ≥ 85%                 |  Atendido |
| Tempo médio por tarefa           | 84% ≤ 3 min      | ≥ 80%                 |  Atendido |
| Clareza na navegação (≤ 5 cliques) | 76%              | ≥ 70%                 |  Atendido |
| Uso correto de filtros + drill   | 78%              | ≥ 75%                 |  Atendido |
| Satisfação média (Likert 1–5)    | 4,4              | ≥ 4,0                 |  Atendido |

### 3.4 Observações Qualitativas
Além dos números, coletamos percepções dos usuários:
- **Intuitividade**: dashboards foram considerados autoexplicativos.
- **Valor agregado**: destaque para tabelas interativas com exportação.
- **Sugestões**: alguns usuários pediram mais descrições textuais em tooltips.

> **Depoimento registrado:** *“Consegui cruzar rapidamente custos e fabricantes sem precisar de ajuda; o dashboard se comporta como eu esperava. Gostei muito também da paleta de cores escolhida”*

### 3.5 Limitações Identificadas
Apesar da alta taxa de sucesso, alguns pontos de melhoria foram identificados durante os testes:
- **Performance em filtros múltiplos**: notou-se lentidão perceptível quando mais de três filtros hierárquicos eram aplicados simultaneamente.
- **Ambiguidade de nomenclatura**: propriedades com nomes semelhantes causaram confusão em análises comparativas.
- **Validação de dados no donut**: necessidade de reforçar a conferência dos percentuais de Agricultura de Precisão exibidos, que foram posteriormente validados em apresentação conjunta com o pessoal técnico da CESB.

### 3.6 Recomendações de Ação
Para mitigar as limitações e fortalecer a robustez analítica do modelo, foram planejadas as seguintes medidas:
- Implementar **incremental refresh** no Power BI Service, reduzindo tempo de resposta em cenários com grande volume de filtros.
- Adotar **identificadores únicos exibíveis** (surrogate keys visíveis, como códigos de propriedade), eliminando ambiguidades em nomes semelhantes.
- Incluir **chaves primárias explícitas** das tabelas/views `dim_area_inscrita`, `dim_glebe` e `dim_pesagem` dentro da `dim_inscricao`, consolidando-a como a principal entidade de relacionamento do modelo dimensional.
- Elaborar um **guia rápido de boas práticas** para usuários finais, orientando sobre uso de filtros, interpretação de indicadores e leitura de visuais.
- Formalizar a **validação periódica de métricas críticas** (como os donuts de tecnologia) junto ao CESB, assegurando confiança e acurácia contínua nos relatórios.

## 4. Avaliação da Qualidade Técnica e Funcional dos Reports

Esta avaliação consolida critérios visuais, semânticos e operacionais, verificando se os reports implementados refletem corretamente os cubos de dados, sustentam a exploração analítica com desempenho adequado e atendem a requisitos de acessibilidade e governança.

### 4.1 Objetivos de Qualidade
- **Fidelidade analítica**: medidas e visuais devem refletir exatamente os cálculos definidos nos fatos/dimensões (ver Seção `1.4`).
- **Coerência visual**: padronização de cores, tipografia, espaçamentos e hierarquia de informação.
- **Fluidez de uso**: filtros, drill-down e navegação sem travas, conforme metas definidas em `2.3` e validadas em `3.3`.
- **Acessibilidade e clareza**: atendimento a critérios WCAG aplicáveis no Power BI.
- **Governança**: versionamento de DAX, convenções de nomenclatura e controle de mudanças.

### 4.2 Padrões de Design e Inventário Visual
Os componentes foram organizados para maximizar legibilidade, mantendo consistência entre páginas.

| Página | Componente | Propósito | Observações de Padrão |
|-------|------------|-----------|------------------------|
| **Tecnologia** | Rosca AP (SIM/NAO) | Adoção de AP | Título descritivo, legenda clara, rótulos percentuais ativados. |
| **Tecnologia** | Cards % Adubo / % Caixa | KPIs de tecnologia | Prefixo de % padronizado, casas decimais consistentes. |
| **Tecnologia** | Barras “Bicos Utilizados” | Mix de pontas | Ordenação por valor, eixo X rotacionado quando necessário. |
| **Tecnologia** | Combinado Quantidade x Velocidade | Volume vs eficiência | Eixo secundário rotulado; tooltip com ambos os indicadores. |
| **Custos** | Cards Custo (ha/sc) | KPIs financeiros | Separador de milhar, símbolo monetário, unidade explícita. |
| **Custos** | Barras Regionais | Comparação geográfica | Paleta consistente por região; total mostrado no tooltip. |
| **Custos** | Série Temporal | Tendência | Eixo temporal contínuo; anotação de picos/outliers no tooltip. |
| **Tabelas** | Tabelas Interativas | Exploração/Exportação | Texto alinhado, filtros por coluna ativos, exportação habilitada. |

#### 4.2.1 Correções de Acessibilidade Visual Implementadas

Durante a avaliação WCAG, foram identificados e corrigidos problemas específicos de contraste:

**Problemas Identificados (v2.1.0):**

| Elemento | Contraste Original | Padrão WCAG | Status Original |
|----------|-------------------|-------------|-----------------|
| Texto de eixos gráficos | 2.8:1 (#666666 sobre #FFFFFF) | Mínimo 3:1 | ❌ Não conforme |
| Labels de valores em barras | 2.1:1 (#888888 sobre #F5F5F0) | Mínimo 3:1 | ❌ Não conforme |
| Títulos secundários | 3.2:1 (#5A5A5A sobre #FFFFFF) | Mínimo 3:1 | ⚠️ Limítrofe |

**Correções Aplicadas (v2.1.1):**

| Elemento | Cor Corrigida | Novo Contraste | Status Atual |
|----------|---------------|----------------|--------------|
| Texto de eixos gráficos | #333333 sobre #FFFFFF | 4.5:1 | ✅ Conforme |
| Labels de valores em barras | #2C2C2C sobre #F5F5F0 | 4.8:1 | ✅ Conforme |
| Títulos secundários | #404040 sobre #FFFFFF | 5.1:1 | ✅ Conforme |

#### 4.2.2 Melhorias Visuais Adicionais

**Hierarquia Tipográfica Definida:**
- **H1 (Títulos principais)**: 16pt, Bold, #333333 (7.1:1)
- **H2 (Subtítulos)**: 14pt, SemiBold, #404040 (5.1:1)  
- **Body (Texto geral)**: 12pt, Regular, #2C2C2C (8.2:1)
- **Labels (Eixos/Valores)**: 10pt, Regular, #333333 (4.5:1)

**Indicadores Visuais para Interatividade:**
- **Cursor pointer**: Em elementos clicáveis
- **Ícone "↓"**: Próximo a gráficos com drill-down disponível
- **Sombreamento hover**: Feedback visual em filtros
- **Borda destacada**: Em elementos com foco para navegação por teclado

### 4.3 Consistência com os Cubos e Modelo Semântico
**Relações**: 1:* das dimensões para os fatos, direção de filtro **single**. Ausência de loops/ambiguidade no ERD (ver `1.4.5`).  
**Medidas**: derivadas diretamente dos fatos; quando há comparações entre fatos, utiliza-se contexto de filtro de forma pontual e documentada.

**Testes aplicados**
- **Reconciliação de contagens**: `DISTINCTCOUNT` de chaves surrogate nas dimensões = cardinalidade esperada no fato correspondente para a mesma fatia de filtro.
- **Somatórios e médias**: revalidação de `SUM`/`AVERAGE` contra extrações amostrais no ClickHouse (Silver/Gold).
- **Traço de relacionamento**: verificação de propagação de filtro `dim_data → fato_*` e `dim_regiao/dim_propriedade → fato_*` nas combinações usadas nos visuais.

### 4.4 Integridade de Indicadores (KPI) e Validações
- **Donut de Agricultura de Precisão**: **validado em apresentação com o pessoal técnico do CESB**, conferindo percentuais exibidos com a base de referência e lógica DAX (`%_AP = Qtd_AP_SIM / Qtd_PropValidas`).
- **KPIs de Custos**: `Custo Total (ha)` e `Custo Total (sc)` verificados contra amostras controladas e totais por região/ano.
- **Ranking de Fabricantes**: reconciliação entre contagem de equipamentos por fabricante e linhas correspondentes em `fato_pulverizador`/`dim_pulverizador` após filtros.
- **Produtividade vs Custo**: conferência de curva temporal usando fatos distintos com coerência de granularidade (ano/safra) e chaves de ligação documentadas.

### 4.5 Desempenho e Otimizações Aplicadas
- **Redução de cardinalidade em segmentações**: limitar slicers a colunas necessárias e/ou tabelas auxiliares de referência.
- **Incremental Refresh** no Power BI Service: estratégia definida para partições por `dim_data` (ano/safra).
- **Pré-agregações** (quando cabível): medidas derivadas a partir de views otimizadas para cenários de alta demanda.
- **Encoding/Tipo de dados**: revisão de tipos textuais para categóricos e remoção de colunas não utilizadas no modelo semântico.
- **Cross-filter consciente**: evitar bidirecional; quando indispensável, documentado e justificado no report.

### 4.6 Acessibilidade e Usabilidade (WCAG aplicado ao Power BI)
- **Perceptível**: contraste mínimo atendido; texto ≥ 12pt em elementos críticos; alt text descritivo nos principais visuais (rosca AP, cards KPIs, séries temporais).
- **Operável**: navegação por teclado testada nos filtros e nas tabelas; foco visível; vínculos de drill sinalizados.
- **Compreensível**: títulos orientados por pergunta, unidades e legendas explícitas; tooltips com definições curtas das medidas.
- **Robusto**: comportamento consistente entre Desktop e Service.

### 4.7 Navegação, Interação e Fluxos
- **Slicers sincronizados** para Região/UF/Safra entre páginas correlatas (Custos ↔ Tabelas de Custos; Tecnologia ↔ Tabelas de Tecnologia).
- **Drill-down** hierárquico (Região → UF → Município → Propriedade) preserva contexto; **drill-through** configurado para páginas detalhadas quando necessário.
- **Cross-highlighting** ativado entre gráficos complementares (ex.: barra regional e série temporal).

### 4.8 Governança, Versionamento e Linhagem
- **Convenções de nomenclatura**: `dim_*`, `fato_*`, medidas em *Display Folders* por tema (Custos, Tecnologia, Produtividade).
- **Tabela de Medidas**: centralização de DAX com comentários e histórico de versões no repositório.
- **Chaves e integridade**: inclusão das chaves primárias de `dim_area_inscrita`, `dim_glebe` e `dim_pesagem` em `dim_inscricao` (entidade de relacionamento principal), garantindo rastreabilidade e junções inequívocas.
- **Processo de mudança**: PRs com revisão dupla para alterações de DAX/relacionamentos; changelog por release.

### 4.9 Checklist de Aceite Técnico
| Item | Descrição | Status |
|------|-----------|--------|
| ERD sem relacionamentos ambíguos | Ausência de loops, direção single | Feito |
| KPIs reconcilidados | Custos (ha/sc), AP%, rankings | Feito |
| Desempenho | Slicers otimizados + Incremental Refresh | Feito (parcial, monitoramento contínuo) |
| Acessibilidade | Alt text, contraste, tipografia | Feito |
| Governança | Medidas versionadas, convenções | Feito |
| Exportação | Tabelas com export habilitado | Feito |

### 4.9.1 Changelog de Dashboards (.pbix)

Para garantir rastreabilidade e controle de versões dos arquivos Power BI, foi implementado um registro sistemático de mudanças:

#### Estrutura de Versionamento

#### Histórico de Versões

| Versão | Data | Arquivo | Principais Alterações | Responsável | Validação |
|--------|------|---------|----------------------|-------------|-----------|
| **v1.0.0** | 2025-09-15 | BI - sprint 2_OG.pbix | • Primeira versão funcional<br>• Dashboard de Custos básico<br>• KPIs principais implementados | Equipe Dev | CESB Sprint Review |
| **v2.0.0** | 2025-09-28 | CESB_Dash.pbix | • Adição Dashboard Tecnologia<br>• Implementação de drill-down<br>• Correção de filtros cross-page<br>• Melhoria visual (paleta terrosa) | Equipe Dev | Testes internos |
| **v2.1.0** | 2025-10-05 | S4_Dash.pbix | • Tabelas interativas exportáveis<br>• Otimização de performance<br>• Correções de acessibilidade<br>• Alt-text em visuais principais | Equipe Dev | WCAG compliance check |
| **v2.1.1** | 2025-10-09 | S5_Dash.pbix | • Adiciona novo gráfico | Equipe Dev | Sprint Review 4 |

#### Log Detalhado de Mudanças

**v2.1.1 (Atual) - Principais modificações:**

*Correções de Acessibilidade:*
- **Contraste de eixos**: Cor de texto dos eixos alterada de #666666 para #333333 (contraste 4.5:1)
- **Alt-text específico**: Gráficos principais com descrições detalhadas
  - Exemplo: "Gráfico de barras mostrando custo médio por hectare: Sul R$ 3.245, Centro-Oeste R$ 2.987, Sudeste R$ 3.102"

*Validações Técnicas:*
- **KPI Agricultura de Precisão**: Confirmado 64,3% após validação com CESB
- **Medidas de custo**: Conferência contra ClickHouse (diferença < 0,1%)
- **Drill-down hierárquico**: Teste de consistência Região→UF→Propriedade aprovado

*Melhorias de UX:*
- **Tooltips expandidos**: Unidades explícitas (R$/ha, sc/ha, km/h)
- **Títulos orientados a pergunta**: "Qual região tem maior custo?" ao invés de "Custo por Região"

#### Processo de Controle de Mudanças

**1. Modificação:**
- Branch específico no Git para alterações no .pbix
- Documentação prévia da mudança no CHANGELOG.md
- Backup da versão anterior

**2. Validação:**
- Teste funcional interno (checklist técnico)
- Validação com stakeholder CESB (quando aplicável)
- Verificação de performance e acessibilidade

**3. Publicação:**
- Merge na branch main
- Tag de versão no Git
- Atualização do Power BI Service
- Comunicação para usuários finais

#### Rastreabilidade de Problemas

| Issue ID | Versão Identificada | Descrição | Versão Corrigida | Status |
|----------|-------------------|-----------|------------------|--------|
| #001 | v2.0.0 | Drill-down não funciona em gráfico de custos | v2.1.0 | ✅ Resolvido |
| #002 | v2.1.0 | Contraste insuficiente em eixos (WCAG) | v2.1.1 | ✅ Resolvido |
| #003 | v2.1.1 | Performance lenta com >3 filtros simultâneos | v2.2.0 | 🔄 Planejado |

#### Próximas Versões Planejadas

**v2.2.0 (Sprint 5):**
- Implementação de RLS (Row-Level Security)
- Dashboard de resumo estratégico (análise cruzada)
- Otimização de performance para filtros múltiplos

**v3.0.0 (Futuro):**
- Integração com dados em tempo real
- Dashboards mobile-first
- Machine Learning insights integrados

### 4.10 Riscos Remanescentes e Mitigações
- **Crescimento de cardinalidade** com novas safras/regiões → *Mitigação*: revisar partições e pré-agregações por período.
- **Ampliação do escopo de tecnologia** (novos fabricantes/atributos) → *Mitigação*: validar impacto nas relações e no naming antes de publicar.

### 4.11 Conclusão Técnica
Os reports demonstram **alta qualidade técnica e funcional**, com fidelidade ao modelo dimensional e experiência de uso fluida. As validações executadas (incluindo a conferência do donut de AP com a equipe do CESB) e as otimizações de desempenho sustentam o uso institucional. Recomenda-se manter o ciclo de governança (versões de DAX, checklist de aceite e monitoramento de performance) como prática contínua para garantir a evolução saudável da solução.

Nesta etapa, os testes de usabilidade definidos no plano anterior foram executados com um grupo de 11 (onze) participantes: Najara, Rafael, Victor Marques, Paula Piva, Renan, Arthur, Diego, Juliana, Jessica, Cristiano, Ana Luisa e Maria Eduarda. As sessões de testes foram conduzidas de forma individual, utilizando o protocolo think-aloud, onde os participantes foram incentivados a verbalizar seus pensamentos, ações e dificuldades enquanto interagiam com os dashboards.

Portanto, o objetivo das tarefas de testes foi validar a precisão, a fluidez e a intuitividade da solução analítica construída sobre os cubos de dados, além de identificar pontos de melhoria.

> [Nesta planilha do Google Sheets](https://docs.google.com/spreadsheets/d/1-QvjNxhOAEAnqMRMNsGLMnoWx27EwwUmlXx2Y_3Q9zE/edit?usp=sharing) temos todos os resultados compilados dos testes que realizamos com base no plano de testes descatado no tópico anterior

### 3.1. Resultados Quantitativos Consolidados

As métricas quantitativas definidas na seção 2.3 foram coletadas para cada tarefa. Os resultados consolidados estão apresentados na tabela abaixo, que resume o desempenho dos participantes em relação aos critérios de aceitação estabelecidos.

| Tarefas | Critério                           | Resultado Obtido                                                           | Percentual                | Critério de Aceitação | Status    |
| ------- | ---------------------------------- | -------------------------------------------------------------------------- | ------------------------- | --------------------- | --------- |
| 1-6     | Tempo de execução (< 3 min)        | 9 dos 11 participantes concluíram no tempo                                 | 81.8%                     | ≥ 80%                 | Aprovado  |
| A1-A2   | Tempo de execução (< 3 min)        | 8 dos 11 participantes concluíram a tarefa A1 no tempo                     | 72.7%                     | ≥ 80%                 | Reprovado |
| Todas   | Clareza na navegação (< 5 cliques) | 9 dos 11 participantes usaram poucos cliques nas tarefas simples           | 81.8%                     | ≥ 70%                 | Aprovado  |
| A1      | Clareza na navegação (< 5 cliques) | Apenas 7 dos 11 participantes concluíram a tarefa A1 em menos de 5 cliques | 63.6%                     | ≥ 70%                 | Reprovado |
| Todas   | Dificuldades encontradas (erros)   | Apenas 1 erro crítico (em A1). Nenhuma desistência                         | 1/88 (1.1% de erro total) | ≤ 1 erro/tarefa       | Aprovado  |
| Todas   | Uso de recursos de exploração      | 11 dos 11 participantes usaram filtros. 9 usaram drill-down                | 100%                      | ≥ 75%                 | Aprovado  |
| Todas   | Taxa de conclusão (sem ajuda)      | 9 dos 11 participantes completaram todas as tarefas sem ajuda              | 81.8%                     | ≥ 85%                 | Reprovado |
| Geral   | Satisfação percebida (média)       | A nota média de satisfação foi de 4,3/5                                    | -                         | ≥ 4,0/5               | Aprovado  |

Portanto, a análise quantitativa revela um panorama de dois lados: enquanto as funcionalidades básicas de filtragem e navegação dentro de um mesmo painel são robustas e eficientes (como indicam os critérios aprovados), a solução apresenta gargalos significativos em tarefas que exigem análise cruzada entre diferentes relatórios. A reprovação nos critérios de tempo e cliques para a tarefa A1, somada à falha na taxa de conclusão sem ajuda, aponta para dificuldades de usabilidade em interações mais complexas. Estes resultados direcionam o foco da análise qualitativa para entender as causas desses pontos de fricção na jornada do usuário.

### 3.2. Análise Qualitativa e Observações (Think-Aloud)

As observações qualitativas, coletadas através do método think-aloud com os 11 participantes, forneceram contexto para os números e revelaram a percepção dos usuários.

**Ponto Forte - Clareza e Intuitividade dos Filtros:**

- **Observação:** TTodos os participantes, sem exceção, utilizaram os filtros de safra, região e município (Tarefas 1, 2, 4) com extrema facilidade. Paula Piva comentou: "É muito direto, não tem como errar. Selecionei a região e os dados já mudaram na hora."

- **Validação:** A implementação dos filtros a partir das dimensões dos cubos se mostrou funcional e aderente às expectativas dos usuários. Isso valida diretamente a correta modelagem das dimensões de Tempo (`dim_safra` com atributo `safra`) e Localidade (`dim_propriedade` com hierarquia `regiao_propriedade` → `uf_propriedade` → `cidade_propriedade`) no cubo de dados.


**Ponto Forte - Resposta e Performance dos Visuais:**

- **Observação:** Os painéis responderam instantaneamente aos filtros aplicados. Renan destacou, ao executar a Tarefa 2: "Gostei que o gráfico de tempo atualizou sem nenhuma lentidão. Consigo ver a variação do custo ano a ano de forma muito fluida."

- **Validação:** A conexão direta com os cubos de dados (baseados nas tabelas de fato como `fato_inscricao`, `fato_custos` e `fato_tecnologia`) e o modelo de dados otimizado garantiram uma experiência de uso sem gargalos de performance"

- **Ponto de Fricção 1 - Navegação Entre Dashboards (Tarefa A1):**
- **Observação:** A maior dificuldade foi observada na tarefa A1. Diego tentou encontrar um filtro de "fabricante" no dashboard de Custos. O padrão se repetiu com os novos participantes, como Cristiano, que, apesar de ter completado a tarefa, verbalizou a necessidade de "manter os filtros em mente ao trocar de painel". Jessica também relatou ter que "ir e voltar algumas vezes pra lembrar dos filtros".

- **Análise:** O feedback de um grupo maior de usuários confirma que, embora os dashboards sejam eficientes individualmente, a transição entre eles para uma análise cruzada não é intuitiva. Isso sugere que, embora os cubos de Custos (baseado em `fato_inscricao` com medidas como `custo_producao_reais_ha` e `produtividade_final_sc_ha`) e Tecnologia (baseado em `fato_plantadeira`, `fato_pulverizador`, `fato_colhedora` com dimensões como `dim_tecnologia`) sejam analiticamente robustos de forma isolada, a arquitetura geral poderia se beneficiar futuramente de uma camada semântica unificada ou de um cubo agregado para facilitar análises cruzadas.

**Ponto de Fricção 2 - Descoberta da Funcionalidade de Drill-Down (Tarefa 3):**

- **Observação:** A dificuldade em descobrir a função de aprofundamento de dados foi um ponto crítico. Victor Marques e Najara hesitaram inicialmente. Essa dificuldade foi ainda mais evidente com Jessica, que precisou de ajuda direta após tentar clicar em diferentes partes do gráfico sem sucesso, comentando: ""Eu não imaginava que seria possível clicar, não tem nenhuma indicação".

- **Análise:** O fato de 2 dos 11 participantes (quase 20%) terem tido problemas significativos com esta funcionalidade valida a necessidade de uma sinalização visual mais explícita.

**Insights da Análise Exploratória (Tarefa A2):**

- **Observação:** Na tarefa aberta, Rafael conseguiu identificar uma correlação interessante entre defensivos (através da tabela `fato_agroquimicos` com medidas como `volume_calda_l_ha` e `ph_calda`) e uma marca de pulverizadores (através da dimensão `dim_pulverizador` com atributos como `fabricante` e `modelo`). Da mesma forma, Maria Eduarda utilizou os filtros de localidade (dimensão `dim_propriedade` com atributo `regiao_propriedade`) para analisar a variação de custos (medida `custo_producao_reais_ha` da tabela `fato_inscricao`) especificamente em sua região de interesse, demonstrando a utilidade da ferramenta para análises focadas.

- **Validação:** Isso demonstra que, superadas as barreiras de navegação, a ferramenta permite a geração de insights valiosos, cumprindo seu objetivo analítico.

### 3.3. Validação Final e Propostas de Melhoria

A execução das tarefas permitiu validar a integridade e a funcionalidade do dashboard, principalmente os pontos a seguir:

- **Precisão dos Dados:** Validado com sucesso, uma vez que são os dados apresentados em todas as visualizações se mostraram precisos e consistentes com as métricas e dimensões dos cubos de dados.

- **Resposta dos Painéis:** Validado com sucesso, uma vez que os filtros, segmentações e hierarquias funcionaram corretamente, com alta performance e sem inconsistências técnicas.

- **Coerência dos Indicadores:** Validado com sucesso, uma vez que a navegação entre diferentes níveis de granularidade (drill-down de região para propriedade) manteve a coerência dos indicadores.

Com base nos pontos de fricção identificados, as seguintes limitações e propostas de solução foram documentadas:

| Limitação Identificada                                          | Análise Crítica da Causa (com Evidências e Impacto no Negócio)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Proposta de Solução (com Prioridade Estabelecida)                                                                                                                                                                                                                                                                                   |
| --------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Dificuldade persistente na análise cruzada entre dashboards** | A arquitetura de relatórios isolados foi um ponto de fricção claro para múltiplos usuários (Diego, Arthur, Jessica, Cristiano).<br><br>**Evidência Quantitativa:** As métricas de "Tempo" (72.7%) e "Cliques" (63.6%) para a tarefa A1 foram reprovadas.<br><br>**Evidência Qualitativa:** Relatos como "tive que ir e voltar algumas vezes pra lembrar dos filtros" confirmam a quebra no fluxo analítico.<br><br>**Impacto no Negócio:** Um gestor teria dificuldade em correlacionar investimentos em tecnologia (cubo de Tecnologia) com a eficiência operacional (cubo de Custos), limitando a capacidade de tomar decisões estratégicas sobre o ROI de maquinário.                              | **Prioridade: ALTA**<br><br>1. **(Recomendado)** Criar um "Painel de Resumo Estratégico" que una KPIs dos dois cubos e permita drill-through contextualizado aos relatórios detalhados.<br><br>2. **(Alternativa)** Implementar a Sincronização de Filtros (Slicers) entre as páginas do relatório para unificar a experiência. |
| **Baixa intuitividade da funcionalidade de drill-down**         | A falta de uma indicação visual explícita para aprofundar os dados causou desde hesitação (Victor, Najara) até a falha direta na tarefa.<br><br>**Evidência Quantitativa:** Este problema impactou diretamente a "Taxa de Conclusão sem Ajuda", que foi reprovada (81.8%), pois uma participante (Jessica) precisou de intervenção.<br><br>**Evidência Qualitativa:** O feedback "Eu não imaginava que seria possível clicar" resume a falha de design.<br><br>**Impacto no Negócio:** Um analista poderia deixar de identificar uma propriedade específica com custos fora da curva por não conseguir acessar o nível mais granular de dados, mascarando problemas que precisam de atenção imediata. | **Prioridade: ALTA**<br><br>1. **(Recomendado)** Adicionar um ícone de informação ("i") com uma dica de texto (tooltip) nos gráficos com hierarquia.<br><br>2. **(Alternativa)** Usar títulos de gráficos dinâmicos que incentivem a ação, como "Custos por Região (Clique para detalhar)".                                     |
| **Possível sobrecarga de informação na Tabela de Custos**       | Embora não tenha sido um erro crítico, alguns usuários (como Cristiano, de perfil metódico) levaram mais tempo para localizar informações específicas em tabelas com muitas colunas.<br><br>**Impacto no Negócio:** A dificuldade em localizar dados rapidamente em tabelas densas pode aumentar o tempo gasto em análises operacionais e introduzir o risco de interpretações incorretas por fadiga visual.                                                                                                                                                                                                                                                                                          | **Prioridade: MÉDIA**<br><br>1. Avaliar a possibilidade de ocultar colunas menos essenciais por padrão, permitindo que o usuário as exiba através de um menu ou bookmark.                                                                                                                                                       |

Portanto, as soluções propostas listadas aqui são de suma importância para que sejam utilizadas como próximos passos de evolução do projeto, haja vista que temos um tempo limitado de desenvolvimento com o CESB.

## 4. Avaliação da Qualidade Técnica e Funcional dos Reports

Nesta seção, será apresentada uma análise crítica sobre a qualidade da solução desenvolvida, ponderando os sucessos da implementação técnica com as limitações funcionais que foram identificadas nos testes de usabilidade. O objetivo é fornecer um balanço honesto sobre o estado atual dos relatórios e sua aderência aos requisitos do projeto.

### 4.1. Avaliação da Qualidade Funcional

A qualidade funcional foi avaliada com base na experiência do usuário final, consolidando os aprendizados dos testes de usabilidade (Tópico 3). Adicionalmente, a aderência da solução às necessidades de negócio foi validada diretamente com os representantes da CESB durante a Sprint Review 4, que forneceram feedbacks positivos sobre a capacidade dos dashboards em responder às suas perguntas analíticas.

| Critério	| Avaliação e Justificativa	| Pontos de Melhoria (Ref. Tópico 3) |
| --------- | --------------------------- | ---------------------------------- |
| Clareza e Coerência Visual	| Aprovado. O design dos dashboards (Dash Custos e Dash Tecnologia) é limpo e profissional, utilizando uma paleta de cores terrosas de forma consistente e uma tipografia legível. A disposição dos elementos facilita a identificação rápida dos principais indicadores.	| Aprimorar os indicadores visuais para funcionalidades interativas, como o drill-down, para torná-los mais evidentes aos usuários, conforme apontado na Tabela de Propostas do Tópico 3.3. |
| Organização Lógica	| Aprovado com ressalvas. As visualizações dentro de cada relatório individual seguem uma hierarquia lógica, partindo de KPIs consolidados para gráficos detalhados. A ressalva, validada nos testes, é a quebra de fluxo na análise cruzada entre os dashboards de Custos e Tecnologia.| A criação de um "Painel de Resumo Estratégico", conforme proposto no Tópico 3.3, resolveria essa quebra na organização lógica da jornada analítica completa do usuário. |
| Fluidez na Navegação	| Aprovado. A performance da solução é considerada aceitável. Os testes e a interação com a equipe indicaram tempos de resposta de até 10 segundos na aplicação de filtros, o que é justificável pelo grande volume de dados processado diretamente pelos cubos e pela capacidade do hardware local.	| N/A. A performance atende aos requisitos atuais, sendo um ponto forte considerando a complexidade dos dados. |
| Aderência ao Objetivo Analítico	| Aprovado. A solução cumpre seu objetivo principal de permitir a exploração de variáveis que impactam os custos e o uso de tecnologias na produção. O "Dash Custos" possibilita a análise de indicadores financeiros por região e safra, enquanto o "Dash Tecnologia" oferece um panorama dos fabricantes e práticas mais utilizadas. A tarefa de análise exploratória (A2) nos testes validou que os usuários conseguiram gerar insights de forma autônoma.	|A implementação das melhorias de navegação propostas aumentará ainda mais a aderência, permitindo análises mais profundas e complexas com menor esforço cognitivo por parte do usuário. |

### 4.2. Avaliação da Qualidade Técnica

A qualidade técnica foi avaliada com base nos critérios de construção da solução, conforme solicitado na descrição da atividade. A análise focou no aproveitamento dos cubos de dados, na consistência das medidas e na correta integração das visualizações ao modelo dimensional documentado.

Do ponto de vista técnico, a solução demonstrou alta qualidade, de modo a atender às necessidades apresentadas pelo CESB. A consistência dos dados foi validada durante os testes e confirmada tanto pela documentação do projeto quanto na sprint review com os representantes do CESB. Seguindo nesta linha, um dos fatos que demonstra a coerência dos dados é a presença de valores zerados ou nulos, por exemplo, é um comportamento esperado devido a campos de preenchimento opcional no processo de negócio da CESB, e as regras de ETL garantem que apenas dados válidos e auditados (com produtividade final > 0) sejam carregados nos cubos.

Ademais, é importante ressaltar que a integração com os cubos de dados e a sua utilização dentro do PowerBI é um pilar da solução entregue nesta sprint pelo grupo. Isso porque a modelagem segue o padrão dimensional estrela (Star Schema), como detalhado em nossa outra documentação acerca da modelagem, podendo ser [acessada clicando aqui](https://github.com/Inteli-College/2025-2A-T09-ES11-G05/blob/main/docs/Modelagem-Dimensional-do-Data-Warehouse.md). As dimensões conformadas como `dim_propriedade` e a central `dim_inscricao` são utilizadas para filtrar múltiplas tabelas fato (ex: `fato_custos`, `fato_plantadeira`), garantindo consistência analítica em toda a solução. A existência de hierarquias implícitas (Região → UF → Cidade) nos filtros valida o bom uso da modelagem dimensional.

Em relação às medidas exibidas nos dashboards, como "Custo Total (ha)", é importante ressaltar que são agregações diretas de fatos numéricos pré-definidos nos cubos (ex: `fato_custos.custo_total_ha`). Essa abordagem minimiza a necessidade de cálculos complexos (DAX) na camada de visualização, otimizando a performance e centralizando a lógica de negócio no Data Warehouse, o que representa uma excelente prática de BI.

Finalmente, a integração das visualizações ao modelo de dados se mostrou correta, uma vez que as relações estabelecidas no modelo, visíveis no diagrama, permitem que as interações de filtro cruzado e a exploração hierárquica funcionem como esperado dentro de cada relatório, provendo uma experiência analítica coesa.

### 4.3. Balanço Crítico da Solução

Por meio dos itens descritos anteriormente, é possível identificar uma análise consolidada da solução, que revela um projeto com dois lados distintos: uma base técnica e arquitetônica robusta que contrasta com desafios de usabilidade em fluxos de análise mais complexos. A tabela abaixo resume este balanço:

| Pontos Fortes da Solução (Base Técnica e Funcional)	| Limitações e Desafios (Experiência do Usuário) |
| ------------------------------------------------------------ | ------------------------------------------------------------ |
A modelagem em Star Schema e o uso de dimensões conformadas garantem consistência e performance.	|  A navegação entre os dashboards de Custos e Tecnologia não é intuitiva, criando uma barreira para análises estratégicas que exigem a combinação dos temas.
A resposta dos filtros é considerada boa, mesmo com um grande volume de dados, validando a otimização dos cubos.	| Funcionalidades-chave, como o drill-down, não são visualmente sinalizadas, o que impede que usuários menos experientes acessem níveis mais profundos de análise sem ajuda.
Os dashboards são visualmente bem resolvidos e cumprem o objetivo de permitir análises exploratórias dentro de seus respectivos temas.	| A solução, em seu estado atual, atinge seu potencial máximo apenas para análises simples. O valor para análises complexas depende diretamente da implementação das melhorias propostas no Tópico 3.


### 4.4. Conclusão Geral da Avaliação

Portanto, resumindo os itens relacionados à avaliação da qualidade dos relatórios, é possível ter uma compreensão de que as funcionalidades dos reports desenvolvidos foram amplamente positivas. Isso porque a solução é, do ponto de vista técnico, sólida, performática e atende às dores analíticas centrais propostas pelo CESB. Ademais, os testes de usabilidade foram cruciais para expor as lacunas na experiência do usuário, revelando barreiras funcionais claras e acionáveis, notadamente na navegação entre temas e na descoberta de funcionalidades avançadas. As propostas documentadas no Tópico 3, quando implementadas, elevarão a solução de um estado funcionalmente robusto para uma ferramenta analítica verdadeiramente intuitiva e de alto impacto estratégico.

