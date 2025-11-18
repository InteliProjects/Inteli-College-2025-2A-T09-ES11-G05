# Relatório Financeiro — Business Case DWH & Dashboards (CESB)

> **Nota de implementação**  
> Este relatório foi construído para funcionar com **Google Sheets (locale Brasil, pt-BR)** como fonte de dados à partir da planilha `Projeção Financeira Projeto CESB.xlsx`. Todos os valores mencionados aqui devem ser obtidos das abas **"Resumo Executivo"** e **"Fluxo de Caixa"** da planilha, que por sua vez referenciam **"Mapa de Custos"** e **"Receitas e Benefícios"**

## Sumário

1. [Sumário Executivo](#1-sumário-executivo)
2. [Contexto e Objetivos](#2-contexto-e-objetivos)
3. [Escopo e Horizonte](#3-escopo-e-horizonte)
4. [Metodologia](#4-metodologia)
5. [Premissas](#5-premissas)
6. [Estimativa de Custos](#6-estimativa-de-custos)
      - 6.1. [O que entra como custo](#61-o-que-entra-como-custo)
      - 6.2. [Como os custos viram série mensal na planilha (Sheets pt-BR)](#62-como-os-custos-viram-série-mensal-na-planilha-sheets-pt-br)
      - 6.3. [Critérios contábeis e decisões de classificação](#63-critérios-contábeis-e-decisões-de-classificação)
      - 6.4. [Validações/Auditoria](#64-validaçõesauditoria)
      - 6.5. [Riscos de custo e mitigação](#65-riscos-de-custo-e-mitigação)
7. [Projeção de Benefícios Financeiros](#7-projeção-de-benefícios-financeiros)
      - 7.1. [Tipologia e exemplos](#71-tipologia-e-exemplos)
      - 7.2. [Como os ganhos viram série mensal (Sheets pt-BR)](#72-como-os-ganhos-viram-série-mensal-sheets-pt-br)
      - 7.3. [Padrões de mensuração (como preencher "driver/notas")](#73-padrões-de-mensuração-como-preencher-drivernotas)
      - 7.4. [Validações/Auditoria das receitas e benefícios](#74-validaçõesauditoria-das-receitas-e-benefícios)
      - 7.5. [Cautelas e riscos de over/under-estimation](#75-cautelas-e-riscos-de-overunder-estimation)
8. [Projeções por Cenário](#8-projeções-por-cenário)
      - 8.1. [Lógica geral de cenários](#81-lógica-geral-de-cenários)
      - 8.2. [Aplicação por horizonte](#82-aplicação-por-horizonte)
9. [Indicadores Financeiros](#9-indicadores-financeiros)
10. [Resumo Executivo](#10-resumo-executivo)
11. [Análise de Riscos e Premissas](#11-análise-de-riscos-e-premissas)
12. [Cronograma e Marcos](#12-cronograma-e-marcos)
13. [Descrição Técnica do Projeto](#13-descrição-técnica-do-projeto)
14. [Próximos Passos](#14-próximos-passos)

## 1. Sumário Executivo

- **Objetivo do projeto:** implantar um **Data Warehouse** integrado a **dashboards analíticos** para decisões gerenciais ágeis e confiáveis.
- **Escopo:** ingestão e transformação (ETL/ELT), DW colunar, camada semântica/BI, observabilidade, governança de dados.
- **Principais resultados esperados:**
     - Redução de esforço manual em relatórios, menor retrabalho/erros, rapidez e assertividade na decisão.
     - Disponibilidade de KPIs unificados e trilha de auditoria.
- **Destaques financeiros:**
     - **Investimento inicial (CAPEX):** ver “Resumo Executivo” → bloco _Investimento Inicial_.
     - **Total de custos no período:** ver “Resumo Executivo” → _Total Custos Mensais_.
     - **Total de benefícios no período:** ver “Resumo Executivo” → _Total de Benefícios_.
     - **Payback (meses):** ver “Resumo Executivo” → _Payback_ (primeiro mês com acumulado ≥ 0).
     - **ROI (%):** ver “Resumo Executivo” → _ROI_.
- **Riscos-chave (síntese):** variação de custos de nuvem (egress/uso), qualidade de dados de origem, adoção dos dashboards, dependências externas.

## 2. Contexto e Objetivos

- **Problema/Oportunidade:**
     - Dados dispersos, reconciliação manual, múltiplas “verdades” e baixa rastreabilidade.
     - Tempo elevado para gerar relatórios, decisões tardias e maior risco operacional.
- **Objetivos específicos:**
     - **Dados confiáveis** e governados (catálogo, linhagem, qualidade).
     - **KPIs unificados** e **automação de relatórios** recorrentes.
     - **Self-service BI** com segurança por papéis.
     - **Base analítica** para decisões com granularidade mensal.
- **Referências técnicas internas:**  
  `docs/tecnico/Especificação-Técnica-do-Sistema-ETL.md`,  
  `docs/tecnico/Modelagem-Dimensional-do-Data-Warehouse.md`,  
  `docs/tecnico/Especificação-dos-Dashboards-em-Power BI.md` (e versão2),  
  `docs/tecnico/Governança-de-Dados-do-Projeto.md`,  
  `docs/tecnico/Contextualização-e-Especificação-de-Requisitos-do-Projeto.md`,  
  `docs/tecnico/Gestão-Evolutiva-do-Projeto-Sprint-1.md`, `...-Sprint-5.md`.

## 3. Escopo e Horizonte

O projeto cobre ponta a ponta o ciclo de dados analíticos necessário para decisões gerenciais: ingestão e transformação (ETL/ELT), armazenamento em **Data Warehouse colunar** com modelagem dimensional, camada semântica e **dashboards em Power BI**, além de **observabilidade** e **governança**. A operação e a análise financeira foram desenhadas com granularidade **mensal** e controle de horizonte por um único input (“Número de Meses”) no **Resumo Executivo** da planilha `Projeção Financeira Projeto CESB.xlsx`.

**Escopo funcional e técnico (o que entra)**

- **Pipelines ETL/ELT**: ingestão incremental a partir das fontes priorizadas, tratamentos, regras de qualidade, orquestração, alertas de falha/latência.
- **DW colunar com modelagem dimensional**: tabelas fato por processo de negócio (ex.: vendas, financeiro, operações), dimensões conformadas, histórico (SCD quando aplicável).
- **Camada semântica/BI**: métricas e medidas padronizadas, segurança por papéis, pastas temáticas; publicação controlada dos relatórios.
- **Observabilidade**: métricas de execução (duração, SLA de carga, taxa de erro), logs e notificações operacionais.
- **Governança de Dados**: catálogo, linhagem, políticas de acesso/retensão, trilhas de auditoria.

**Fora do escopo (deliberadamente não incluído agora)**

- MDM corporativo amplo; projetos de ciência de dados/ML; implementação ou troca de sistemas transacionais; automações de CRM/ERP; visualizações fora do Power BI.

**Ambientes e maturidade**

- **Dev/Stage/Prod** com promoção de artefatos versionada; checklist de qualidade de dados antes da promoção.
- Maturidade cresce por horizonte: no **curto prazo**, foco na cadeia crítica de dados e nos painéis “core”; no **médio**, expansão de domínios e automação; no **longo**, otimização de custo, retenção histórica e governança avançada.

**Horizontes e entregas**

- **Curto (0–6m)**: pipelines e DW mínimos viáveis; 1–2 domínios críticos; KPIs fundamentais publicados; operação e alertas básicos.
- **Médio (7–18m)**: novas fontes/dimensões; cobertura >80% dos KPIs priorizados; catálogo e linhagem efetivos; segurança refinada.
- **Longo (19–36m)**: otimizações de performance/custo; retenção histórica consolidada; governança e auditoria em rotina; ampliação de escopo analítico.

**Rastreabilidade na planilha**

- **Custos mensais**: aba **Fluxo de Caixa**, **coluna D**.
- **Benefícios totais**: aba **Fluxo de Caixa**, **coluna G** (soma de receita direta e benefício indireto).
- **CAPEX (one-offs)**: aba **Fluxo de Caixa**, **coluna I** (lançado no mês 1).
- **Controle de horizonte**: **Resumo Executivo → “Número de Meses”** (Sheets pt-BR).

## 4. Metodologia

A projeção financeira combina **bottom-up** por item/contrato com **top-down** por **drivers de negócio**. Cada linha de custo ou benefício nasce de um registro explícito nas abas **Mapa de Custos** e **Receitas e Benefícios**, e é transformada em séries mensais no **Fluxo de Caixa** conforme regras transparentes (todas implementadas para **Google Sheets**, com nomes de funções em português e separador `;`).

**Como os custos viram série mensal**

1. **Classificação por recorrência** no _Mapa de Custos_:
      - `Mensal` → o valor já é mensal e é somado diretamente à base do período.
      - `Anual` → é **rateado** para mensalidade (Qtd × Preço ÷ 12) e indexado conforme premissas.
      - `Única` → compõe o **CAPEX** e entra **somente no mês 1** (coluna I do _Fluxo de Caixa_).
2. **Indexadores e crescimento**: custos mensais recebem, quando definido, **crescimento/inflação** parametrizados no topo do _Fluxo de Caixa_; a lógica é multiplicativa ao longo dos meses (Sheets pt-BR).
3. **Centros de custo e notas**: cada item preserva _categoria/centro_ e _notas_ para permitir reconciliações no relatório.

**Como os benefícios viram série mensal**

1. **Tipificação** em _Receitas e Benefícios_:
      - `Receita` (direta): ganhos financeiros de novas vendas, upsell/cross, expansão etc.
      - `Benefício` (indireto monetizado): economia de horas, redução de erros, produtividade, compliance.
2. **Drivers e hipóteses**: cada linha deve registrar o **driver** (ex.: _horas poupadas × valor hora_, _% de erros evitados × custo médio do incidente_, _novos contratos × ticket médio_).
3. **Adoção e ramp-up**: captura de benefício ocorre segundo uma **curva de adoção** mensal (parametrizada), garantindo que ganhos no curto prazo sejam conservadores e cresçam com o uso real dos dashboards.
4. **Crescimento**: receitas/benefícios recebem **crescimento mensal** próprio, separado do custo, também parametrizado.

**Construção do Fluxo (ligação entre abas)**

- A aba **Fluxo de Caixa** agrega:
     - **D** = Custos Mensais (custos “Mensais” + “Anuais” rateados, com crescimento),
     - **E**/**F** = Receita Direta / Benefício Indireto (com adoção e crescimento),
     - **G** = Benefício Total (E + F),
     - **I** = CAPEX (itens “Única” no mês 1),
     - **J** = **Fluxo de Caixa** (Benefícios – Custos – CAPEX quando aplicável),
     - **K** = **Fluxo Acumulado** (base do Payback),
     - **M** = **Fluxo Descontado** (se VPL estiver sendo utilizado), com taxa mensal definida no topo.
- O **Resumo Executivo** lê essas séries e **limita o cálculo ao horizonte** definido pelo usuário (um único campo). Assim, _Investimento Inicial_, _Totais de Custos/Benefícios_, _Payback_ e _ROI_ se ajustam automaticamente quando o horizonte muda.

**Cenários**

- Mantemos a capacidade de simular **Otimista / Base / Pessimista** variando alavancas (eficiência de cloud, ramp-up de adoção, renegociação de licenças, inflação/câmbio).
- Os multiplicadores/percentuais são parametrizados no topo do _Fluxo de Caixa_ ou em seções de premissas; a recomputação respeita o locale pt-BR do Sheets.

**Validação e qualidade**

- **Conferência de coerência temporal**: custos e benefícios não podem “saltar” fora das curvas esperadas sem anotação de justificativa.
- **Rastreabilidade**: toda cifra do relatório aponta para _aba/coluna/período_ da planilha.
- **Regras de pronto**:
     1. séries mensais fecham sem células como texto;
     2. Payback calculável quando existir;
     3. ROI positivo no Base ou justificativa documentada;
     4. premissas datadas, com fonte e responsável.

**Observação sobre o ambiente (Sheets pt-BR)**

- As fórmulas utilizam funções em português (`SOMA`, `FILTER`, `SEERRO`, `ÍNDICE`, `CORRESP`, `VPL`) e separador `;`. A moeda é aplicada por **formatação de célula em R$**, nunca com “R$” digitado no valor. Isso evita erros de multiplicação e soma e garante reprodutibilidade dos indicadores no Resumo Executivo.

## 5. Premissas

A projeção foi construída com funções em português e separador `;`. Todas as séries são **mensais**. As premissas abaixo devem estar documentadas na aba de parâmetros do “Fluxo de Caixa” e replicadas aqui com **Fonte / Data / Responsável / Status**.

**Comerciais e de adoção**

- **Ramp-up de usuários/clientes** dos dashboards e do DW; curva de adoção conservadora no curto prazo.
- **Crescimento de benefícios** (receitas/economias) em função da adoção e do alcance do backlog de melhorias.
- **Sazonalidade** opcional por mês (se aplicável ao parceiro/setor).

**Técnicas**

- **Volumes e janelas de carga** por domínio (SLA de processamento).
- **Retenção** no lake/DW (impacto em storage/backup/egress).
- **Ambientes dev/stage/prod** com promoção de artefatos e critérios de “pronto”.

## 6. Estimativa de Custos

Esta seção formaliza **o que entra**, **como é calculado** e **como é auditado** o custo do projeto. O objetivo é garantir que qualquer leitor consiga **reproduzir** os números apenas com a planilha `Projeção Financeira Projeto CESB.xlsx`, usando as abas **Mapa de Custos** → **Fluxo de Caixa** → **Resumo Executivo**.

### 6.1. O que **entra** como custo

**Tecnologia (Infra/SaaS/Observabilidade)**

- Compute, Storage, Backup, Data Lake/Objeto, Egress/Rede.
- Orquestração (ex.: Airflow/Prefect/cron), CI/CD runners, mensageria, e-mails transacionais/alertas.
- Observabilidade (Grafana/Loki/Promtail) e domínios/SSL.
- Ferramentas de BI (Power BI Pro/Premium) e outras licenças necessárias ao time.

**Humanos (CLT/PJ/Freela)**

- Engenharia de Dados, BI/Analytics, DevOps/SRE, Data Steward/Governança.
- Inclui encargos/benefícios quando aplicável (INSS/FGTS/férias/13º, VR/VT/saúde/bonificações).

**Operacionais/Administrativos**

- Contabilidade/Jurídico, seguros, taxas e despesas operacionais diretamente atribuíveis ao projeto.

**One-offs (CAPEX)**

- Implantação DW/ETL, Migração/Backfill, Treinamento, Setup de licenças e scripts.
- Entram como **CAPEX** na projeção (mês 1), mesmo que parcelados no mundo real.

> **Não entram**: custos de sistemas transacionais que **existiriam sem o projeto** (a não ser que haja **incremental** comprovado pelo DW/BI), investimentos fora do escopo (MDM amplo, projetos de ciência de dados independentes), e itens com dupla contagem (ex.: a mesma licença contabilizada duas vezes).

### 6.2. Como os custos viram **série mensal** na planilha (Sheets pt-BR)

**Aba “Mapa de Custos” (fonte bruta)**

- Campos mínimos: _Item_, _Categoria_, _Fornecedor/Stack_, _Unidade_, **Qtd (F)**, **Preço Unit (G)**, **Recorrência (H)** = `Mensal` / `Anual` / `Única`, _Opex/Capex_, _Centro de Custo_, _Risco_, _Notas_, **Custo Mensal (M)**.
- **Regra de cálculo** por recorrência:
     - `Mensal` → **M = F×G** (valor mensal).
     - `Anual` → **M = (F×G)/12** (rateio mensal).
     - `Única` → **não** entra em M (valor vai para **CAPEX** no mês 1 da projeção).

**Aba “Fluxo de Caixa” (projeção mensal)**

- **Coluna D (Custos Mensais)** = soma dos _Mensais_ + _Anuais rateados_ trazidos do _Mapa de Custos_, já com **crescimento/índices** aplicados.
- **Coluna I (CAPEX Inicial)** = soma dos itens `Única` (one-offs) no **mês 1**.
- Os parâmetros **Crescimento de custos** e **Inflação/Índice** são aplicados **mês a mês** (multiplicativo).
- O **horizonte** é controlado por um **único input** no **Resumo Executivo** (ex.: E3).

**Aba “Resumo Executivo” (consolidação para o período definido)**

- **Total de Custos** = Σ _Fluxo de Caixa_ **col. D** do mês 1 até o índice informado.
- **Investimento Inicial** = Σ _Fluxo de Caixa_ **col. I** do mês 1 até o índice (na prática, o mês 1).

> **Locale Brasil:** funções em português e `;` como separador. **Formate moeda** em R$ (não digite “R$” no valor). Isso evita erros do tipo “MULTIPLY espera número, recebeu texto”.

### 6.3. Critérios contábeis e decisões de classificação

**Opex vs. Capex**

- **Opex**: tudo que **se repete** (SaaS, cloud, pessoal, suporte).
- **Capex**: **implantação** e itens **não recorrentes** (setup, backfill, treinamento). No projeto, Capex **entra no mês 1** e compõe o investimento necessário ao payback.

**Mensal vs. Anual vs. Única**

- `Mensal` e `Anual` **alimentam D** (Custos Mensais) via Mapa de Custos.
- `Única` **alimenta I** (CAPEX).
- Se um contrato anual for pago à vista, contabilize como `Anual` e **rateie** para manter a análise de caixa **mensal** coerente.

### 6.4. **Validações/Auditoria**

1. **Sem texto em colunas numéricas**

      - Procure por células com “R$” digitado ou valores com vírgula/espaco errados.
      - Use `ÉNÚMERO()` em filtros e **formatação de moeda**.

2. **Recorrência obrigatória** (`Mensal`/`Anual`/`Única`)

      - Crie uma **Validação de dados** com lista. Qualquer item sem recorrência bloqueia a projeção.

3. **Conciliação Mapa de Custos ↔ Fluxo**

      - Soma de **Mensais + Anuais/12** do Mapa deve bater com a **Base de Custos** mostrada no topo do _Fluxo de Caixa_ (antes de aplicar crescimento).
      - **CAPEX** (itens `Única`) deve bater com **I** do mês 1.

4. **Crescimento e índice**

      - Verifique se o crescimento mensal aplicado em D é **consistente** com o parâmetro. Uma amostra: mês 1 × (1+g) ≈ mês 2, etc.

5. **Anulações/Duplicidades**
      - Itens migrados (ex.: “SaaS antigo” substituído por “SaaS novo”) devem ter **períodos não sobrepostos** ou notas claras.

### 6.5. Riscos de custo e mitigação

- **Egress/transferência** de dados e **picos de consulta**: particione tabelas, use compressão, cache/CDN onde fizer sentido e **limite de tráfego**.
- **Observabilidade subdimensionada** levando a incidentes: métricas de jobs e alertas obrigatórios.
- **Volatilidade cambial** (se houver serviços em moeda estrangeira): premissa de câmbio com **buffer** e revisão trimestral.
- **Turnover de perfis críticos**: **buffer** de horas e documentação de pipelines.
- **Renegociação de licenças**: reservar gatilho para **revisão** ao atingir marcos de adoção.

## 7. Projeção de Benefícios Financeiros

Aqui detalhamos **como mensurar** e **como projetar** os ganhos, com especial atenção para **evitar dupla contagem** e **viés de otimismo**. A aba **Receitas e Benefícios** é a origem; a aba **Fluxo de Caixa** materializa as séries; o **Resumo Executivo** consolida por horizonte.

### 7.1. Tipologia e exemplos

**Receitas diretas**

- **Novos clientes/contas** habilitados pelos dashboards (ex.: produtos de consultoria/analytics).
- **Upsell/Cross-sell** decorrente de **melhor segmentação** e **tempo de resposta**.
- **Expansão** geográfica/setorial/portfólio.
- Driver típico: `Novos clientes × ARPU/ARPA × taxa de conversão`.

**Economias e benefícios indiretos (monetizados)**

- **Automação de relatórios** e _data prep_: `(horas poupadas/mês) × (valor hora total)`.
- **Redução de erros/retrabalho**: `(incidentes evitados) × (custo médio incidente)`.
- **Produtividade da equipe**: `(entregas/mês adicionais) × (margem/unidade)`.
- **Compliance/auditoria**: redução de risco/tempo de evidência; monetize por **tempo/consultoria evitada**.

> **Não conte duas vezes** o mesmo ganho (ex.: horas poupadas já usadas para gerar entregas adicionais **não** devem ser somadas novamente como economia isolada). Prefira um **rastro por driver** com justificativa.

### 7.2. Como os ganhos viram **série mensal** (Sheets pt-BR)

**Aba “Receitas e Benefícios”**

- Campos mínimos: _Iniciativa_, **Tipo = `Receita` ou `Benefício`**, _Driver/Notas_, _Unidade_, **Qtd (F)**, **Valor Unit (G)**, **Recorrência (H)**, **Receita/Benefício Mensal (M)**.
- **Cálculo base mensal**:
     - `Mensal` → **M = F×G**
     - `Anual` → **M = (F×G)/12**
     - `Única` → por padrão **não** entra (se existir, tratar como _ajuste pontual_ com nota e evitar projetar como recorrente).

**Aba “Fluxo de Caixa”**

- **Coluna E (Receita Direta)**: soma das linhas `Tipo=Receita`.
- **Coluna F (Benefício Indireto)**: soma das linhas `Tipo=Benefício`.
- **Coluna G (Benefício Total)**: **E + F**.
- **Crescimento** e **curva de adoção** aplicados **mês a mês** conforme parâmetros (ex.: 0,5 → 0,7 → 0,9 nos primeiros meses para ser conservador).

**Aba “Resumo Executivo”**

- **Total de Benefícios** = Σ **G** do mês 1 até o horizonte.
- **Resultado** = Benefícios − Custos; **ROI** conforme definição acordada.

### 7.3. Padrões de mensuração (como preencher “driver/notas”)

Use descrições **quantitativas** e **reprodutíveis**:

- **Automação de relatórios**: “X relatórios/mês automatizados × Y horas/relatório × R$ valor/hora (**inclui** encargos/gerais) × adoção(t)”.
- **Redução de erros**: “(erros base/mês × %queda) × custo médio por incidente (tempo + retrabalho + risco) × adoção(t)”.
- **Upsell/cross-sell**: “(base de clientes elegíveis × %expostos × taxa de conversão × ticket adicional) × sazonalidade(t)”.
- **Eficiência cloud**: “base de custo cloud × %redução por otimização (após tuning/partição/cache) × adoção(t)”.
- **Tempo de decisão**: converter a “hora executiva” poupada em R$ **apenas se** houver proxy confiável e **sem** contar novamente em outras iniciativas.

> **Recomendação**: defina **limites de captura** (ex.: máximo de 70–80% no ano 1) e **atrasos de adoção** para evitar **overshooting**.

### 7.4. Validações/Auditoria das receitas e benefícios

1. **Todos os lançamentos com Tipo** (`Receita` ou `Benefício`) e **Recorrência** (`Mensal`/`Anual`).
2. **Sem “texto” em valores** (`ÉNÚMERO()` nas somas) e **sem “R$” digitado** no campo.
3. **Checagem de dupla contagem**: se uma iniciativa usa **as mesmas horas poupadas** de outra, deixe **apenas uma linha** válendo ou fraccione o driver.
4. **Adoção coerente com a realidade**: ganhos lineares e totais acima de 100% no curto prazo indicam erro.
5. **Conciliação**: Σ **E** e Σ **F** projetados no _Fluxo_ devem bater com as bases mensais oriundas da aba _Receitas e Benefícios_ (antes de aplicar crescimento/adoção).

### 7.5. Cautelas e riscos de over/under-estimation

- **Otimismo em conversões**: ancorar taxa de conversão/upsell em **histórico** ou **benchmark**; documentar a fonte (data e responsável).
- **Economias “teóricas” sem captura real**: prefira hipóteses com **proprietário de captura** (quem garante a mudança?) e **plano de ação** (treinamento, metas, rotina).
- **Sazonalidade ignorada**: em setores com forte sazonalidade, aplique `fator_sazonal(mês)` para **Receita Direta** (col. E).
- **Curvas de adoção muito agressivas**: use “S-curve” simples (0,5 → 0,7 → 0,85 → 1,0) nos primeiros meses; revise após 90 dias.

## 8. Projeções por Cenário

Esta seção descreve **como o cenário (Otimista / Base / Pessimista)** altera as séries de **custos** e **benefícios** na planilha e como interpretar os resultados por **horizonte** (curto, médio, longo). O objetivo é permitir que qualquer leitor reproduza a projeção apenas trocando os parâmetros de cenário no topo da aba **Fluxo de Caixa**.

### 8.1. Lógica geral de cenários

Os cenários afetam **alavancas mensais** (crescimentos, descontos, ramp-up de adoção) aplicadas às bases provenientes de **Mapa de Custos** e **Receitas e Benefícios**. A mudança de cenário **não altera o método**, apenas **os parâmetros**. Mantemos três leituras:

- **Base (Conservador)**: usa preços e contratos vigentes, curvas de adoção prudentes e inflação/câmbio conforme premissas.
- **Otimista**: ganhos de eficiência e adoção ligeiramente maiores; renegociações bem-sucedidas.
- **Pessimista**: pressão de custos e atraso na captura de benefícios; conserva a estrutura mas reduz a velocidade de realização.

> 1. Mude **um grupo de alavancas por vez** e anote no relatório (data, responsável, motivo).
> 2. Limite ganhos mensais àquilo que é **operacionalmente plausível**
> 3. Cenário “Otimista” não deve depender de decisões fora do controle do projeto; “Pessimista” não deve inviabilizar a operação sem justificativa.

### 8.2. Aplicação por horizonte

- **Curto (0–6m)**: CAPEX pesa; benefícios estão “rampando”. Resultado tende a ser negativo até próximo do **payback**.
- **Médio (7–18m)**: benefícios já compensam CAPEX+OPEX; **ROI** melhora mês a mês se a adoção ocorrer conforme o plano.
- **Longo (19–36m)**: retorno consolidado; atenção à **manutenção da eficiência** (cloud/licenças) para preservar margens.

Para cada horizonte, troque o “**Número de Meses**” no **Resumo Executivo** (um único input) e registre os indicadores (Payback, ROI e, se aplicável, VPL). Em seguida, anote aqui as leituras e a **data de corte**.

## 9. Indicadores Financeiros

Esta seção consolida os **principais indicadores financeiros e operacionais** utilizados para demonstrar a **viabilidade do investimento**. Todos os cálculos derivam das abas **“Fluxo de Caixa”** e **“Resumo Executivo”** da planilha `Projeção Financeira Projeto CESB.xlsx`, conforme definidas no dicionário de KPIs do guia.

| Indicador                                | Definição                                                                                 | Fórmula / Fonte                                            | Interpretação                                                          | Observações                                                                  |
| ---------------------------------------- | ----------------------------------------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| **Investimento Inicial (CAPEX)**         | Valor total de implantação (setup, backfill, licenças, treinamento) concentrado no mês 1. | “Fluxo de Caixa” → col. **I**                              | Representa o aporte inicial necessário antes do início dos benefícios. | Deve ser consistente com os itens “Recorrência = Única” no “Mapa de Custos”. |
| **OPEX Total (Custos Operacionais)**     | Custos mensais e anuais rateados ao longo do horizonte.                                   | “Fluxo de Caixa” → col. **D**                              | Mede a manutenção do projeto após o go-live (cloud, licenças, equipe). | Verificar crescimento e índices aplicados mensalmente.                       |
| **Benefício Total**                      | Receita direta + benefício monetizado (produtividade, redução de erros, etc.).            | “Fluxo de Caixa” → col. **G = E + F**                      | Indica o ganho acumulado do projeto até o horizonte definido.          | Drivers documentados em “Receitas e Benefícios”.                             |
| **Resultado (Fluxo de Caixa acumulado)** | Benefícios − Custos.                                                                      | “Resumo Executivo” (coluna de Resultado)                   | Mostra se o projeto gera valor líquido positivo.                       | Deve convergir para positivo após o payback.                                 |
| **Payback (meses)**                      | Primeiro mês com fluxo acumulado ≥ 0.                                                     | “Resumo Executivo” → _Payback_                             | Indica o tempo necessário para recuperar o investimento inicial.       | Essencial para o Go/No-Go de expansão de escopo.                             |
| **ROI (%)**                              | Retorno sobre o investimento no horizonte definido.                                       | `(Σ Benefícios − (CAPEX + Σ Custos)) ÷ (CAPEX + Σ Custos)` | Mede a eficiência do investimento. ROI > 0 confirma atratividade.      | Sensível a ramp-up e curva de adoção.                                        |
| **VPL (Valor Presente Líquido)**         | Soma dos fluxos descontados ao longo do período.                                          | “Fluxo de Caixa” → col. **M**                              | Permite comparar o retorno considerando o valor do dinheiro no tempo.  | Usa a taxa de desconto definida na aba Fluxo.                                |

**Interpretação integrada:**

- No **curto prazo (0–6m)**, o ROI tende a ser negativo, refletindo o peso do CAPEX.
- No **médio prazo (7–18m)**, o payback é atingido e o ROI se estabiliza positivo.
- No **longo prazo (19–36m)**, o VPL cresce e o projeto consolida retorno líquido.

**Premissas críticas que sustentam os indicadores:**

- Crescimento anual de custos: **3–5%**, aplicado mensalmente.
- Crescimento de benefícios: **5–7%**, condicionado à curva de adoção.
- Taxa de desconto mensal: **0,5–0,8%**, refletindo custo de oportunidade.
- Adoção plena prevista até o mês 18.

## 10. Resumo Executivo

> **Nota**  
> As imagens abaixo são exportadas diretamente da planilha `Projeção Financeira Projeto CESB.xlsx`. Elas refletem os resultados do **Resumo Executivo** ao variar o **Número de Meses**
> Paths no repositório: `/docs/images/re_curto_1.png`, `/docs/images/re_curto_6.png`, `/docs/images/re_medio_12.png`, `/docs/images/re_longo_36.png`.

<div align="center">
  <sub>Figura 1: Resumo Executivo — Curto (1 mês)</sub>
  <img src="../images/re_curto_1.png" alt="Resumo Executivo curto 1 mês" width="100%">
  <sup>Fonte: Planilha Google Sheets — Resumo Executivo</sup>
</div>

**Análise (1 mês)**  
No primeiro mês, o **CAPEX** (one-offs) pesa de forma concentrada e a **captura de benefícios** ainda está no início (adoção e ramp-up). É esperado que o **Resultado** e o **ROI** estejam **negativos** neste recorte, e que **não haja payback**. O foco gerencial aqui é validar a prontidão técnica (pipelines mínimos viáveis, DW básico e primeiros dashboards) e acelerar **adoção** (onboarding, champions, releases rápidos) para encurtar o tempo até o ponto de equilíbrio.

<div align="center">
  <sub>Figura 2: Resumo Executivo — Curto (6 meses)</sub>
  <img src="../images/re_curto_6.png" alt="Resumo Executivo curto 6 meses" width="100%">
  <sup>Fonte: Planilha Google Sheets — Resumo Executivo</sup>
</div>

**Análise (6 meses)**  
Com seis meses, a **curva de adoção** já deve sustentar **benefícios mensais** mais relevantes. Ainda assim, é comum que o **Resultado acumulado** continue pressionado pelo CAPEX inicial. Se o **payback** estiver projetado **após** este ponto, use esta leitura para confirmar os **drivers de benefício** (horas poupadas, redução de erros, ganhos comerciais) e para reforçar ações de **captura**: treinamento dirigido, metas por área usuária, pequenas melhorias com alto impacto.

<div align="center">
  <sub>Figura 3: Resumo Executivo — Médio (18 meses)</sub>
  <img src="../images/re_medio_18.png" alt="Resumo Executivo médio 18 meses" width="100%">
  <sup>Fonte: Planilha Google Sheets — Resumo Executivo</sup>
</div>

**Análise (18 meses)**  
No horizonte de médio prazo, o projeto tende a **cruzar o payback** (se ainda não cruzou) e exibir **ROI positivo**. Este é o período ideal para avaliar a **sustentação dos ganhos**: benefícios recorrentes devem superar custos mensais com folga e a **adoção** precisa estar estabilizada. Atenção à **deriva de OPEX** (cloud/licenças/pessoal); mantenha revisões de eficiência (particionamento/retention/caching, renegociação de licenças, otimização de agenda de cargas) para preservar margens.

<div align="center">
  <sub>Figura 4: Resumo Executivo — Longo (36 meses)</sub>
  <img src="../images/re_longo_36.png" alt="Resumo Executivo longo 36 meses" width="100%">
  <sup>Fonte: Planilha Google Sheets — Resumo Executivo</sup>
</div>

**Análise (36 meses)**  
No longo prazo, observa-se a **consolidação do retorno**: o **ROI** tende a crescer com a maturidade do uso e a acumulação de benefícios. A prioridade gerencial passa a ser **governança e otimização contínua** para evitar erosão de resultado: controle de custos de nuvem (egress, storage, consulta), higiene de dashboards (evitar proliferação e consultas caras), e **backlog disciplinado** para expandir escopo com **baixo custo marginal**. Se a organização decidir ampliar os domínios analíticos, recomenda-se fazê-lo de forma faseada, preservando os **unit economics** que suportam o caso (mesmo sem publicá-los aqui).

**Leituras complementares sugeridas nesta seção**

- **Coerência temporal**: os indicadores devem melhorar monotonicamente ao aumentar o horizonte (1 → 6 → 18 → 36 meses), salvo mudanças explícitas de premissa.
- **Explicabilidade**: sempre que um salto ou queda for atípico, anotar no relatório a **causa** (ex.: revisão de preços de cloud, nova renegociação, correção de driver).
- **Reprodutibilidade**: qualquer número mostrado nas imagens deve ser reproduzível ao ajustar o **Número de Meses** no **Resumo Executivo**, mantendo as mesmas premissas.

## 11. Análise de Riscos e Premissas

A tabela abaixo prioriza os **principais riscos financeiros, técnicos e organizacionais**, com base na **Governança de Dados**, **ETL**, e nas **Sprints 1–5**. O objetivo é garantir **visibilidade e plano de ação proativo**.

| Risco                                                      | Prob. | Impacto | Mitigação                                                                                                                                     | Owner        | Status             |
| ---------------------------------------------------------- | ----- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | ------------------ |
| **Custos de Cloud e Egress acima do previsto**             | Alta  | Alto    | Monitorar uso via observabilidade (Grafana/Loki), ajustar partições, aplicar caching e compressão; renegociar plano de cloud trimestralmente. | Eng. Dados   | Em mitigação       |
| **Qualidade dos dados de origem**                          | Alta  | Alto    | Implementar Data Quality Monitor, logs de anomalias, e validação em camadas antes do DW.                                                      | Data Steward | Mitigação contínua |
| **Baixa adoção dos Dashboards (BI)**                       | Média | Alto    | Treinamento contínuo, champions em cada área, coleta de feedbacks mensais; dashboards simplificados e responsivos.                            | BI Lead      | Em curso           |
| **Dependência de fontes externas (APIs, integrações)**     | Média | Médio   | Implementar fallback em cache/local storage e versionamento de endpoints; monitorar SLAs externos.                                            | DevOps       | Controlado         |
| **Rotatividade da equipe técnica**                         | Baixa | Alto    | Documentação de pipelines e automação de deploy; repositório versionado com handover padronizado.                                             | Tech Lead    | Monitorado         |
| **Subestimação de custos operacionais (licenças ocultas)** | Média | Médio   | Revisar contratos anualmente e atualizar Mapa de Custos; inserir linha “Administrativo-Oculto”.                                               | Finanças     | Aberto             |
| **Mudança no escopo de dados (novos domínios)**            | Média | Médio   | Planejar expansão faseada, com priorização por ROI incremental e uso real.                                                                    | PM           | Aberto             |
| **Volatilidade cambial (serviços em dólar)**               | Média | Médio   | Premissa de câmbio com buffer e revisão trimestral.                                                                                           | Finanças     | Mitigado           |

**Observações:**

- Cada risco possui **trilha de auditoria** nas reuniões de Steering Committee (documentadas no Notion/Drive).
- O plano de mitigação é revisto a cada **sprint de governança**.
- Probabilidade e impacto são escalas qualitativas (Baixa/Média/Alta), revisadas trimestralmente.

## 12. Cronograma e Marcos

O cronograma a seguir resume o planejamento de **seis semanas** de execução intensiva (fase de MVP e validação financeira). Cada marco é associado a **entregas tangíveis e marcos de decisão**.

| Semana  | Entregas Principais                                                                            | Marcos / Decisões                                                | Responsável    |
| ------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- | -------------- |
| **0–1** | Planejamento e setup de ambiente (Dev/Stage/Prod); carga inicial de dados; conexão com fontes. | Validação de infraestrutura e SLAs básicos de ingestão.          | Eng. Dados     |
| **2**   | Desenvolvimento do ETL incremental e logs estruturados; integração com observabilidade.        | Go/No-Go para testes de performance.                             | Tech Lead      |
| **3**   | Criação do DW colunar e modelagem dimensional; deploy dos primeiros datasets.                  | Aprovação do esquema e conformidade com Governança.              | Data Architect |
| **4**   | Construção dos dashboards “core” (produtividade, performance, ESG).                            | Validação de KPIs e curva de adoção inicial.                     | BI Lead        |
| **5**   | Revisão financeira (Fluxo de Caixa e Payback base 6 meses); ajustes de premissas.              | Go/No-Go para rollout de domínios adicionais.                    | Finanças       |
| **6**   | Entrega do relatório consolidado + revisões executivas; checkpoint do Steering Committee.      | Decisão final sobre continuidade (ROI positivo e Payback < 18m). | PM / CESB      |

**Marcos adicionais (fase pós-MVP):**

- **Mês 3:** auditoria de qualidade de dados e reavaliação de curva de adoção.
- **Mês 6:** relatório de ROI consolidado (primeira revisão financeira).
- **Mês 12:** expansão de escopo com base nos indicadores de sucesso e TCO ajustado.

## 13. Descrição Técnica do Projeto

### 13.1. Breve Descrição da Arquitetura da Solução

O sistema Data Warehouse & Dashboards (DWH) para o CESB é uma **solução integrada de engenharia de dados** construída com base no padrão **ETL (Extract, Transform, Load)** e organizando em arquitetura de **três camadas**. A solução foi projetada para processar, padronizar e disponibilizar dados agronômicos complexos do Desafio Nacional de Máxima Produtividade da Soja de forma escalável, confiável e orientada a insights analíticos.

**Arquitetura Geral:**

- **Camada de Ingestão**: Responsável pela captura automatizada de dados brutos das fontes de origem (planilhas Excel, sistemas legados) via MinIO (Object Storage) com notificações RabbitMQ
- **Camada de Processamento**: Pipeline ETL em Python com transformações orientadas a objetos, aplicando limpeza, normalização e regras de negócio
- **Camada de Armazenamento**: Data Warehouse dimensional implementado em ClickHouse (banco colunar) otimizado para consultas analíticas
- **Camada de Apresentação**: Dashboards interativos em Power BI conectados ao DW via conexão direta
- **Camada de Observabilidade**: Stack completo de monitoramento com Grafana, Loki e Promtail para logs estruturados e métricas de performance

A arquitetura segue os **princípios de Programação Orientada a Objetos (POO)**, garantindo modularidade, extensibilidade e facilidade de manutenção. Cada componente ETL é implementado como classes independentes, promovendo reutilização de código e testabilidade.

### 13.2. Camadas do Data Warehouse

O Data Warehouse foi estruturado seguindo a **Medallion Architecture**, organizando o fluxo de dados em três camadas progressivas que garantem qualidade, governança e otimização para consumo analítico:

#### 13.2.1. Camada Bronze (Raw Data Layer)

- **Função**: Armazenamento de dados brutos exatamente como recebidos das fontes, sem transformações
- **Tecnologia**: MinIO (Data Lake) + ClickHouse (tabela `raw_data`)
- **Implementação**:
     - Módulo de ingestão: `app/src/ingestion/ingestor.py`
     - Validação de schema: `app/src/ingestion/schema_generator.py`
     - Scripts SQL: `create_raw_data.py`, `insert_in_raw_data.py`
- **Características**:
     - Preservação integral dos dados originais
     - Rastreabilidade completa (data_tag, timestamps)
     - Staging area para validação e auditoria
     - Suporte a diferentes formatos de entrada (.xlsx, .csv)

#### 13.2.2. Camada Silver (Refined Data Layer)

- **Função**: Aplicação de transformações, limpeza e padronização seguindo regras de negócio
- **Implementação**:
     - Normalização de datas: `app/src/working/normalize_dates.py`
     - Normalização geográfica: `app/src/working/normalize_geo.py`
     - Limpeza de caracteres: `app/src/working/removal_invalid_characters.py`
     - Remoção de inconsistências: `app/src/working/remove_invalid_properties.py`
     - Padronização de chaves: `app/src/working/normalize_keys.py`
- **Transformações Aplicadas**:
     - **Data Quality**: Remoção de caracteres especiais, valores nulos e outliers
     - **Padronização**: Normalização de unidades de medida (kg/ha, R$/ha, sc/ha)
     - **Enriquecimento**: Conversão de códigos geográficos, padronização de nomenclaturas
     - **Business Rules**: Aplicação de regras específicas do domínio agrícola

#### 13.2.3. Camada Gold (Business-Ready Data Layer)

- **Função**: Estruturas otimizadas para consumo analítico (data cubes, agregações, KPIs)
- **Implementação**:
     - **Modelagem Dimensional**: 17 tabelas de fato + 22 tabelas de dimensão
     - **Views Agregadas**: Cubos pré-calculados para dashboards
     - **Métricas de Negócio**: KPIs padronizados (produtividade média, custo por hectare)
- **Estruturas Principais**:
     - `fato_auditoria`, `fato_custos`, `fato_produtividade`
     - `dim_produtor`, `dim_propriedade`, `dim_consultor`
     - Views analíticas otimizadas para Power BI

### 13.3. Ferramentas de ETL Utilizadas

O pipeline ETL foi desenvolvido integralmente em **Python 3.10+** utilizando uma stack moderna e robusta de ferramentas:

#### 13.3.1. Core ETL Framework

- **Linguagem**: Python com paradigma Orientado a Objetos
- **Orquestração**: Pipeline Manager customizado (`app/src/utils/pipeline_manager.py`)
- **Processamento**: Threading e multiprocessing para paralelização
- **Gerenciamento de Estado**: Controle de incrementais vs. full refresh

#### 13.3.2. Conectores e Integrações

- **ClickHouse Client**: Interface para banco colunar (`app/src/infra/clickhouse_client.py`)
- **MinIO Client**: Operações de object storage (`app/src/infra/minio_client.py`)
- **RabbitMQ Client**: Mensageria para processamento assíncrono (`app/src/infra/rabbitmq_client.py`)
- **SendGrid Client**: Notificações por email (`app/src/infra/sendgrid_client.py`)

#### 13.3.3. Ferramentas de Infraestrutura

- **Containerização**: Docker + Docker Compose para ambientes padronizados
- **Message Queue**: RabbitMQ 3-management para desacoplamento e escalabilidade
- **Object Storage**: MinIO compatível com S3 para data lake
- **Banco Analítico**: ClickHouse para performance em consultas OLAP

#### 13.3.4. Stack de Desenvolvimento

- **Versionamento**: Git com GitFlow branching strategy
- **CI/CD**: GitHub Actions com testes automatizados
- **Quality Assurance**: SonarQube para análise de código
- **Testing**: PyTest para testes unitários e de integração
- **Documentation**: Documentação técnica automatizada

### 13.4. Ferramentas de Visualização

#### 13.4.1. Power BI (Ferramenta Principal)

- **Conexão**: Conexão direta ao ClickHouse via driver ODBC
- **Dashboards Implementados**:

     - **Dashboard de Custos**: Análise de custos médios por região, safra e tecnologia
     - **Dashboard de Produtividade**: KPIs de produtividade, análises comparativas regionais
     - **Dashboard de Tecnologia**: Adoção de pulverizadores, equipamentos e práticas

- **Recursos de Acessibilidade**:
     - Conformidade WCAG 2.1 AA
     - Alt-text em todos os visuais
     - Ordem de tabulação otimizada para navegação por teclado
     - Contraste de cores adequado (mínimo 4.5:1)
     - Suporte a leitores de tela

#### 13.4.2. Grafana (Observabilidade)

- **Função**: Monitoramento de pipeline, métricas de performance e logs estruturados
- **Dashboards de Sistema**:
     - Métricas de ETL (tempo de execução, registros processados)
     - Saúde dos componentes de infraestrutura
     - Alertas proativos para falhas ou anomalias

#### 13.4.3. Recursos Analíticos Avançados

- **Filtros Dinâmicos**: Segmentação por região, safra, consultor e produtor
- **Drill-down Hierárquico**: Navegação Região → UF → Cidade → Produtor
- **Export e Sharing**: Funcionalidades nativas do Power BI Service
- **Responsividade**: Adaptação automática para diferentes dispositivos

### 13.5. Tipos de Dados Analisados e Origem dos Dados

#### 13.5.1. Domínios de Dados Agronômicos

**Dados de Inscrição e Cadastro:**

- Informações dos produtores, propriedades e consultores técnicos
- Localização geográfica (coordenadas, município, UF, região)
- Características das áreas inscritas (hectarage, histórico produtivo)

**Dados de Manejo Agrícola:**

- **Correção de Solo**: Aplicações de calcário, gesso e corretivos
- **Implantação**: Práticas de plantio, espaçamento e população de plantas
- **Adubação**: Fertilizantes aplicados (NPK, micronutrientes, doses)
- **Tratamento de Sementes**: Produtos aplicados e metodologias
- **Agroquímicos**: Defensivos, herbicidas, fungicidas e inseticidas

**Dados de Tecnologia e Equipamentos:**

- **Plantadeiras**: Modelos, configurações e performance
- **Pulverizadores**: Velocidade, modelos, eficiência operacional
- **Colhedoras**: Capacidade, perdas e produtividade

**Dados de Resultados:**

- **Produtividade**: Sacas por hectare por gleba
- **Custos**: Detalhamento por categoria (sementes, defensivos, combustível, mão de obra)
- **Medições de Campo**: Dados de auditoria e validação
- **Pesagem**: Resultados de colheita por área

#### 13.5.2. Origens dos Dados

**Fonte Principal**: Sistema de Inscrição do Desafio CESB

- **Volume**: ~4.725 áreas inscritas na edição 2024/2025
- **Cobertura**: ~4 milhões de hectares plantados
- **Granularidade**: Dados por gleba/talhão individual

**Formatos de Entrada:**

- Planilhas Excel (.xlsx) estruturadas por módulo temático
- 10 módulos principais numerados sequencialmente (01-Inscricao_Cadastro a 09b-Colheita_Custos)
- Padronização de colunas e metadados por planilha

**Características dos Dados:**

- **Heterogeneidade**: Diferentes escalas, unidades e formatos de entrada
- **Sazonalidade**: Dados anuais concentrados no período pós-colheita
- **Geoespacialidade**: Distribuição nacional com concentração no Centro-Oeste, Sul e Nordeste
- **Qualidade Variável**: Necessidade de sanitização e padronização intensiva

**Frequência de Atualização:**

- **Carga Principal**: Anual (pós-safra)
- **Cargas Incrementais**: Correções e atualizações conforme auditoria de campo
- **Dados Históricos**: Série temporal desde 2016 para análises longitudinais

#### 13.5.3. Volume e Escala

**Métricas de Volume (Edição 2024/2025):**

- **4.725 áreas inscritas** em análise
- **812 áreas auditadas** em campo
- **~4 milhões de hectares** em acompanhamento
- **Produtividade média**: 95,69 sc/ha vs. 58,9 sc/ha (média nacional)
- **67% dos produtores** superaram 90 sc/ha
- **~300 produtores** atingiram mais de 100 sc/ha

**Distribuição Geográfica:**

- Presença em todos os biomas brasileiros
- Concentração nos estados: MT, PR, RS, GO, BA, MG
- Diversidade de sistemas produtivos e condições edafoclimáticas

Esta arquitetura técnica garante que o sistema seja **escalável, resiliente e orientado à qualidade dos dados**, permitindo que o CESB tenha uma plataforma analítica robusta para apoiar suas decisões estratégicas e disseminar conhecimento técnico para o setor agrícola brasileiro.

## 14. Próximos Passos

A seguir, as **ações priorizadas** para continuidade da operação e amadurecimento do Business Case:

| Ação                                                                   | Responsável             | Prazo      | Objetivo                                                          |
| ---------------------------------------------------------------------- | ----------------------- | ---------- | ----------------------------------------------------------------- |
| **Validar drivers de automação com áreas usuárias**                    | BI Lead / Eng. Dados    | 15/10/2025 | Confirmar captura real dos benefícios de automação de relatórios. |
| **Revisar curva de adoção dos dashboards (após 90 dias)**              | PM / Data Steward       | 30/12/2025 | Ajustar parâmetros de crescimento e benefícios monetizados.       |
| **Implementar rotina de reavaliação de custos cloud trimestral**       | Eng. Dados / Finanças   | 01/01/2026 | Reduzir risco de egress e sobrecustos operacionais.               |
| **Publicar relatório semestral de indicadores (ROI, Payback, VPL)**    | PMO                     | 15/01/2026 | Manter visibilidade executiva sobre resultados e ajustes.         |
| **Planejar expansão do DW para novos domínios (agronomia, comercial)** | Data Architect / CESB   | 01/02/2026 | Garantir escalabilidade e ROI incremental.                        |
| **Auditoria de governança e conformidade (LGPD e metadados)**          | Data Steward / Jurídico | 15/02/2026 | Fortalecer confiança e compliance institucional.                  |

**Síntese estratégica:**

- Os próximos passos priorizam **adoção, eficiência operacional e transparência financeira**.
- A meta é alcançar **ROI sustentável > 30%** e **Payback < 18 meses** dentro do ciclo fiscal.
- Após a consolidação, recomenda-se criar um **comitê de análise contínua** (Finanças + Dados + PMO) para revisar métricas e orientar a evolução do DW.

* Os próximos passos priorizam **adoção, eficiência operacional e transparência financeira**.
* A meta é alcançar **ROI sustentável > 30%** e **Payback < 18 meses** dentro do ciclo fiscal.
* Após a consolidação, recomenda-se criar um **comitê de análise contínua** (Finanças + Dados + PMO) para revisar métricas e orientar a evolução do DW.
