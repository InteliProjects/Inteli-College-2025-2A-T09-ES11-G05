# Especificação dos Dashboards em Power BI V2

# Sumário

- [1. Visão Geral](#1-visão-geral)
- [2. Descrição dos Dashboards Criados](#2-descrição-dos-dashboards-criados)
- [3. Tabela de Rastreabilidade RF ↔ Dashboards](#3-tabela-de-rastreabilidade-rf--dashboards)
- [4. Filtros e Segmentações](#4-filtros-e-segmentações)
- [5. Implementações e Estudo de Acessibilidade - WCAG](#5-implementações-e-estudo-de-acessibilidade---wcag)
    - [5.1 Seleção de Cards](#51-seleção-de-cards)
    - [5.2 Pesquisa e Análise](#52-pesquisa-e-análise)
        - [5.2.1 Operável](#521-operável)
        - [5.2.2 Perceptível](#522-perceptível)
        - [5.2.3 Compreensível](#523-compreensível)
    - [5.3. Recursos de Acessibilidade no Power BI](#53-recursos-de-acessibilidade-no-power-bi)
        - [5.3.1. Checklist](#531-checklist)

# 1. Visão Geral

O Dashboard da CESB foi desenvolvido para oferecer uma visão estratégica sobre custos e produtividade das lavouras, permitindo análises comparativas entre regiões, safras e tecnologias utilizadas. Seu propósito central é transformar os dados coletados em informações relevantes para apoiar a tomada de decisão técnica e gerencial no âmbito da agricultura de precisão.

A partir dele, buscamos responder a perguntas-chave como:

* **Quais práticas de manejo estão associadas às maiores produtividades?**
  O dashboard permite cruzar informações de custos médios, produtividade por hectare e uso de tecnologias (ex.: pulverizadores), identificando padrões que levam a resultados superiores.

* **Qual a variação da produtividade média por região ou consultor?**
  Gráficos comparativos e filtros por região, estado e ano possibilitam avaliar como a produtividade se comporta em diferentes contextos geográficos, identificando potenciais boas práticas regionais.

* **Como tem evoluído a adoção de determinadas tecnologias nas lavouras?**
  Visualizações relacionadas ao uso de pulverizadores e custos por safra mostram a evolução tecnológica ao longo do tempo, permitindo verificar se há correlação entre modernização das práticas e ganhos de produtividade.

Em conjunto, o dashboard fornece uma base analítica confiável, capaz de guiar decisões de gestão agrícola, apoiar auditorias de campo e gerar insights para recomendações técnicas mais assertivas.

# 2. Descrição dos Dashboards Criados

### Medidas e Filtros Utilizados

* **Medidas principais:**

  * Custo Médio (R\$/ha)
  * Custo Médio Colheita (R\$/ha)
  * Produtividade Média (sc/ha)
  * Soma da Velocidade Média de Pulverizadores (km/h)
  * Contagem de Pulverizadores

* **Filtros principais:**

  * Região/UF
  * Cidade
  * Ano (safra)

### Visuais Utilizados e Justificativas

1. **Gráfico de Barras – Custo Médio por Região**

   * **Dados:** `regiao_propriedade` × `Custo Médio (R$/ha)`
   * **Justificativa:** adequado para comparação direta entre diferentes regiões produtoras, destacando variações nos custos médios.

2. **Gráfico de Área – Custo Médio de Colheita por Safra**

   * **Dados:** `safra` × `Custo Médio Colheita`
   * **Justificativa:** permite visualizar a evolução temporal dos custos de colheita, destacando tendências de alta ou queda ao longo dos anos.

3. **Cartões de Indicadores – Custo Médio e Produtividade Média**

   * **Dados:** `Custo Médio (R$/ha)` e `Produtividade Média (sc/ha)`
   * **Justificativa:** facilitam a leitura rápida de métricas agregadas críticas, servindo como KPIs principais do painel.

4. **Gráfico de Barras com Linha – Pulverizadores por Velocidade Média**

   * **Dados:**

     * Eixo X: `pulverizador_modelo`
     * Valores: `Contagem de pulverizador_id` e `Soma de pulverizador_velocidade_km_h`
   * **Justificativa:** combina volume (quantidade de pulverizadores por modelo) com desempenho técnico (velocidade média), permitindo avaliar padrões de adoção tecnológica e eficiência operacional.

### Fonte dos Dados

Todos os dados utilizados para os dashboards são provenientes do **cubo do projeto**, garantindo consistência, padronização e confiabilidade nas análises. Para mais detalhes do código que gerou o cubo acesse a pasta `src` e a documentação `Modelagem-Dimensional-do-Data-Warehouse.md`.

<p align="center"><strong>Figura X: Gráfico de Produção de Soja no Biênio 2019-2020</strong></p>

![output.png](/docs/images/Dashs%20sprint%202.png)


# 3. Tabela de Rastreabilidade RF ↔ Dashboards

| RF   | Nome do Relatório/Dashboard                      | Tipo Visual Principal               | Medidas Utilizadas                                      |
| ---- | ------------------------------------------------ | ----------------------------------- | ------------------------------------------------------- |
| RF01 | Filtros de Safra, UF e Cidade                    | Filtros (Slicer)                    | Custos e Produtividade (todas as medidas do cubo)       |
| RF02 | Custo Médio por Região                           | Gráfico de Barras                   | Custo Médio (R\$/ha)                                    |
| RF03 | Custo Médio Colheita por Safra                   | Gráfico de Área (linha/área)        | Custo Médio Colheita                                    |
| RF04 | Indicador de Custo Médio                         | Cartão (KPI)                        | Custo Médio (R\$/ha)                                    |
| RF05 | Indicador de Produtividade Média                 | Cartão (KPI)                        | Produtividade Média (sc/ha)                             |
| RF06 | Pulverizadores por Velocidade Média              | Gráfico de Barras + Linha           | Contagem de pulverizador\_id, Soma de velocidade (km/h) |
| RF07 | Drill-down Região → UF → Cidade → Produtor/Gleba | Hierarquia de filtros + Gráficos    | Custos e Produtividade (dependente do recorte)          |
| RF08 | Exportação de Visões e Relatórios                | Função Exportar (Power BI Service)  | Todas as medidas (exportação filtrada)                  |
| RF09 | Indicadores de Qualidade do Dado                 | Cartão + Indicador                  | Data da última carga, Qtd. de amostras                  |
| RF10 | Comparativo de Regiões                           | Gráfico de Barras com Diferença     | Custos e Produtividade (valores absolutos e %)          |
| RF11 | Regras de Cálculo Consistentes                   | Todas as visões (regra interna DAX) | Custos médios ponderados, Produtividade ponderada       |
| RF12 | Bookmarks com Visões Pré-configuradas            | Bookmarks (Power BI Service)        | Todas as medidas (dependente da configuração)           |


# 4. Filtros e Segmentações

Os dashboards contam com filtros estratégicos que permitem ao usuário explorar os dados em diferentes recortes e níveis de granularidade. Esses filtros são fundamentais para garantir análises comparativas e contextualizadas.

### Principais Filtros Disponíveis

* **Ano da Safra**

  * Permite selecionar uma ou mais safras (2019–2024).
  * Impacta diretamente gráficos de evolução temporal (ex.: custo médio de colheita por safra) e indicadores agregados, ajustando a linha do tempo analisada.

* **Região / UF**

  * Filtro hierárquico que possibilita comparar custos e produtividade entre diferentes regiões produtoras (Norte, Sul, Sudeste, Centro-Oeste, Nordeste).
  * Afeta o gráfico de barras de custo médio por região, bem como os KPIs de custo médio e produtividade.

* **Cidade**

  * Permite o detalhamento granular dentro da UF selecionada.
  * Essencial para análises locais e drill-down até nível de produtor/gleba (RF07).

* **Pulverizador (Modelo / Velocidade Média)**

  * Possibilita filtrar a performance de pulverizadores por modelo ou por velocidade operacional.
  * Impacta diretamente o gráfico combinado (barras + linha) que mostra quantidade de pulverizadores e velocidade média registrada.

### Campos de Segmentação Potenciais (expansão futura)

* **Tipo de Solo** – análises de produtividade correlacionadas a condições agronômicas.
* **Consultor Técnico** – segmentação de resultados por responsável técnico.
* **Produto Aplicado** – permite verificar custos e produtividade associados a defensivos, fertilizantes ou tecnologias específicas.

### Efeitos dos Filtros nas Visualizações

* Os filtros aplicados são **dinâmicos** e afetam todas as visualizações simultaneamente, garantindo consistência nos indicadores exibidos.
* Facilitam comparações **longitudinais** (ao longo do tempo, via safra/ano) e **transversais** (entre regiões, cidades ou tecnologias).
* Favorecem análises exploratórias: o usuário pode, por exemplo, isolar a região Sul na safra 2023 e verificar o impacto no custo médio de colheita e na produtividade média.

# 5. Implementações e Estudo de Acessibilidade - WCAG

## 5.1 Seleção de Cards

Para garantirmos a acessibilidade e usabilidade dentro dos nossos dashboards, selecionamos os seguintes cards por categoria, utilizando o site oficial do WCAG https://guia-wcag.com:

* **Categoria Operável** → critério **2.1.1 – Teclado \[A]**
* **Categoria Perceptível** → critério **1.4.11 – Contraste não textual \[AA]**
* **Categoria Compreensível** → critério **3.2.3 – Navegação consistente \[AA]**

## 5.2 Pesquisa e Análise

### 5.2.1 Operável

Optamos pelo critério **2.1.1 – Teclado \[A]**, da categoria Operável, pois esse princípio garante que todas as funcionalidades possam ser acessadas por meio do teclado, sem exigir exclusivamente o uso do mouse.

No contexto do nosso dashboard em Power BI para o CESB, este critério assegura que usuários com deficiência visual, motora ou que utilizem tecnologias assistivas consigam navegar entre filtros, gráficos e painéis de forma independente.

Esse item exige manutenção contínua, já que novas tecnologias assistivas surgem constantemente. Garantir a compatibilidade com teclado hoje e no futuro é essencial para que o dashboard mantenha sua relevância e acessibilidade.

### 5.2.2 Perceptível

Para a categoria **Perceptível**, escolhemos o critério **1.4.11 – Contraste não textual \[AA]**, que trata da garantia de contraste adequado não apenas em textos, mas também em elementos visuais como ícones, bordas, indicadores de filtro e gráficos.

**Medições realizadas com a ferramenta TPGi Color Contrast Analyser:**

* Textos principais (ex.: “Dashboard CESB”): **6:1** – atende ao nível AA.
* Labels de filtros (ex.: “Região”, “UF”, “Cidade”): **13,7:1** – acima do mínimo exigido.
* Títulos dos dashboards (ex.: “Custo médio por região”): **11,9:1** – em conformidade.
* Indicadores numéricos (ex.: “Produtividade Média”): **20,9:1** – excelente legibilidade.

**Ponto de atenção:**

* Textos de eixos e barras em determinados gráficos apresentaram valores entre **3:1 e 3,8:1**, abaixo do recomendado.

  * Exemplo: no gráfico “Custo Médio Colheita por Safra”, o fundo (#92A3AF) e os números do eixo x (#A3A3A5) apresentaram contraste de **3:1**, não conformidade com a norma.

### 5.2.3 Compreensível

Na categoria **Compreensível**, escolhemos o critério **3.2.3 – Navegação consistente \[AA]**.

Aplicamos esse critério configurando a **ordem de tabulação** para usuários que navegam por teclado. Assim, o foco segue uma lógica organizada:

1. Gráficos de **custos**
2. Indicadores de **produtividade**
3. Dados de **tecnologias**

Essa estrutura garante que a navegação seja consistente e intuitiva, permitindo que usuários com deficiência visual ou que utilizem tecnologias assistivas tenham uma experiência fluida.

## 5.3. Recursos de Acessibilidade no Power BI

**Vídeo de navegação acessível:** [Ver no Google Drive](https://drive.google.com/file/d/15sXCXfkBdzt_zsfgXY61Y0J_9kgSD5Qi/view?usp=sharing)

### 5.3.1. Checklist

* **Alt-text aplicado**

  * Gráficos: “Custo Médio por Região”, “Custo Médio Colheita por Safra”
  * Indicadores: “Custo Médio (R\$/ha)” e “Produtividade Média (sc/ha)”
  * Gráfico: “Pulverizadores por Velocidade Média”
  * ➝ Permite que leitores de tela descrevam os insights de cada visual.

* **Ordem de tabulação definida**

  * Fluxo: título → filtros → gráficos/indicadores de custo → produtividade → tecnologia.
  * A logo no rodapé foi retirada da tabulação por ser decorativa.
  * ➝ Facilita a navegação por teclado, eliminando distrações.

* **Títulos e rótulos claros**

  * Ajustes como “Custo Médio por Região” e “Custo Médio Colheita por Safra”.
  * Nomes completos e legíveis em eixos e indicadores.
  * ➝ Evita jargões, tornando os visuais mais claros e acessíveis.

* **Modo de foco**

  * Aplicado em todos os gráficos.
  * ➝ Expande o visual para tela inteira, auxiliando pessoas com baixa visão.

* **Mostrar tabela de dados**

  * Ativado em todos os gráficos.
  * ➝ Permite converter os visuais em tabelas acessíveis, compatíveis com leitores de tela.
