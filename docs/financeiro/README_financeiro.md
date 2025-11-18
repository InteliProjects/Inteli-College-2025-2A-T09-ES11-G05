# README_financeiro.md — Guia Geral da Análise Financeira (CESB)

> **Propósito**  
> Este README é o **guia operacional** para produzir, revisar e manter a **Análise Financeira** do projeto de **Data Warehouse + Dashboards**.  
> Ele explica **como preencher a planilha (Google Sheets em pt-BR)**, **como calcular os KPIs** e **como montar o relatório final** (Markdown) conforme a **descrição oficial da atividade da CESB**.  
> **Importante:** esta entrega **não inclui gráficos/visualizações**. O foco é a **planilha + relatório textual**.



## 1) Compatibilidade e Locale (Google Sheets)

- **Aplicação alvo:** Google Sheets.
- **Locale:** Brasil (pt-BR).  
  - **Separador de argumentos:** `;` (ponto e vírgula).  
  - **Separador decimal:** `,` (vírgula).  
  - **Moeda:** formate a célula como **R$**; **não** digite “R$” dentro do número.  
  - **Datas:** `dd/mm/aaaa`.  
  - **Nomes de funções:** em pt-BR (`SOMA`, `SOMARPRODUTO`, `FILTER`, `SEERRO`, `ÍNDICE`, `CORRESP`, `ÉNÚMERO`, `VPL`).
- **Se abrir no Excel/en-US:** adapte separadores e nomes de funções (ex.: `SUM`, `FILTER`, `IFERROR`, `INDEX`, `MATCH`, `ISNUMBER`, `NPV`).



## 2) Escopo e Objetivos

- **Objetivo:** comprovar **viabilidade e atratividade** do investimento no DW + Dashboards por meio de **custos, benefícios e indicadores** (Payback, ROI) alinhados à CESB.
- **Escopo financeiro:**  
  - **CAPEX (aquisição/one-offs)**, **OPEX (operacional)**, **manutenção**, **administrativo/ocultos**, **benefícios diretos e indiretos monetizados**, **premissas** e **riscos**.
- **Entregáveis:**  
  - **Planilha (Google Sheets)** com abas: **Mapa de Custos**, **Receitas e Benefícios**, **Fluxo de Caixa**, **Resumo Executivo** (um único input: **Número de Meses**).  
  - **Relatório final** em `docs/financeiro/relatorio_financeiro_CESB.md` 


## 3) Organização do Repositório (sugerida)

- `README_financeiro.md` ← **este arquivo** (guia).  
- `Estimativa Custos` → Planilha Google Sheets   
- `docs/financeiro/` → `relatorio_financeiro_CESB.md` (preenchido a partir da planilha).  
- `docs/` → artefatos que fundamentam o projeto:  
  - Especificação-Técnica-do-Sistema-ETL.md  
  - Modelagem-Dimensional-do-Data-Warehouse.md  
  - Especificação-dos-Dashboards-em-Power BI.md (e versão2)  
  - Governança-de-Dados-do-Projeto.md  
  - Contextualização-e-Especificação-de-Requisitos-do-Projeto.md  
  - Gestão-Evolutiva-do-Projeto-Sprint-1.md / Sprint-2.md / Sprint-3.md / Sprint-4.md / Sprint-5.md



## 4) Planilha — Visão Geral e Dependências

### 4.1 Aba **Mapa de Custos**
- Cadastro por linha com: **Item**, **Categoria**, **Fornecedor/Stack**, **Unidade**, **Qtd (col. F)**, **Preço Unit (col. G)**, **Recorrência (col. H)** (`Mensal` / `Anual` / `Única`), **Opex/Capex**, **Centro de Custo**, **Risco**, **Notas**, **Custo Mensal (col. M)**.
- **Regras:**  
  - Itens **“Anual”** serão **rateados** no Fluxo (F×G/12).  
  - Itens **“Única”** formam o **CAPEX** (mês 1 no Fluxo).  
- **Sugestão opcional:** criar coluna **“Classe TCO”** (`Aquisição` / `Operacional` / `Manutenção` / `Administrativo-Oculto`) 

### 4.2 Aba **Receitas e Benefícios**
- **Tipo (col. B)**: `Receita` (direta) ou `Benefício` (indireto monetizado).  
- **Campos chave:** **Unidade**, **Qtd (F)**, **Valor Unit (G)**, **Recorrência (H)**, **Receita Mensal (M)**.  
- **Notas:** registre **drivers** (ex.: horas poupadas × valor hora; incidentes evitados × custo médio; contratos habilitados × ticket).

### 4.3 Aba **Fluxo de Caixa** (36 meses a partir de **Nov/25**)
- **Parâmetros (topo):** Mês inicial, **Meses (horizonte)**, **Taxa de desconto mensal**, **Crescimento custos**, **Crescimento receitas/benefícios**.  
- **Bases (dinâmicas):** puxam **Mapa de Custos** e **Receitas e Benefícios** sem cabeçalhos (intervalos iniciando na linha de dados; uso de `FILTER`/`SOMARPRODUTO`).  
- **Colunas principais:**  
  - **D** = Custos Mensais; **E** = Receita Direta; **F** = Benefício Indireto; **G** = Benefício Total;  
  - **H** = Fluxo Operacional; **I** = CAPEX Inicial; **J** = Fluxo de Caixa;  
  - **K** = Fluxo Acumulado; **L** = Fator Desconto; **M** = Fluxo Descontado.  
- **Divisórias** (Curto/Médio/Longo) são **visuais**; as fórmulas do Resumo filtram pelo **índice numérico (col. B)**.

### 4.4 Aba **Resumo Executivo**
- **Único input:** **Número de Meses** (ex.: célula `E3`).  
- Campos calculados (sempre **do mês 1 até o índice**):  
  - **Investimento Inicial (CAPEX)** = Σ col. **I**.  
  - **Total de Custos** = Σ col. **D**.  
  - **Total de Benefícios** = Σ col. **G**.  
  - **Resultado** = Benefícios − Custos.  
  - **Payback (meses)** = 1º mês com **K ≥ 0** (limitado a E3).  
  - **ROI**, **TCO**, **VPL** (definições abaixo).



## 5) Dicionário de KPIs (como calcular e de onde vem)

> As fórmulas operacionais já estão na planilha com **funções pt-BR**. Abaixo está o **método** e a **origem** dos dados.

- **Investimento Inicial (CAPEX)**  
  - **Origem:** “Fluxo de Caixa” **col. I** (entra no mês 1; somar até E3 por segurança).  
  - **Base bruta:** “Mapa de Custos” com `Recorrência = "Única"` (F×G).

- **Total de Custos (OPEX no período)**  
  - **Origem:** “Fluxo de Caixa” **col. D**, somado do mês 1 até **E3** (já aplica crescimento).

- **Total de Benefícios**  
  - **Origem:** “Fluxo de Caixa” **col. G**, somado do mês 1 até **E3**.

- **Resultado**  
  - **Cálculo:** **Total de Benefícios − Total de Custos** (no mesmo horizonte).

- **Payback (meses)**  
  - **Lógica:** primeiro mês com **Fluxo Acumulado (col. K) ≥ 0**, considerando apenas linhas com **índice numérico** e até **E3**.

- **ROI (Retorno sobre o Investimento)**  
  - **Definição adotada:**  
    `ROI = (Σ Benefícios − (CAPEX + Σ Custos)) ÷ (CAPEX + Σ Custos)` no horizonte **E3**.  
  - **Equivalente:** `ROI = (Σ Fluxo de Caixa) ÷ (CAPEX + Σ Custos)`.


## 6) Processo Recomenado (passo a passo)

1. **Mapa de Custos:** cadastre/valide itens (unidade, Qtd, Preço, Recorrência).  
2. **Receitas e Benefícios:** registre ganhos e **drivers**; classifique como `Receita` ou `Benefício`.  
3. **Fluxo de Caixa:** confirme **mês inicial**, **E3 (horizonte)**, **taxa de desconto** e **crescimentos**; confira se as **Bases** estão puxando certo (sem cabeçalhos).  
4. **Resumo Executivo:** digite **E3** e valide KPIs para horizontes 6/18/36 meses.  
5. **Relatório (`docs/financeiro/relatorio_financeiro_CESB.md`):** preencha seções, citando **aba/coluna** e **documentos técnicos** que justificam as decisões (ETL, DW, Dashboards, Governança).  
6. **Revisão (Checklist da seção 7)** e **commit**.



## 7) Checklist de Qualidade (antes do commit)

- **Dados válidos**  
  - Colunas numéricas **sem “R$” digitado**; use apenas formatação.  
  - **Recorrência** exatamente: `Mensal` / `Anual` / `Única`.  
  - Itens “Anual” corretamente **rateados** nas Bases do Fluxo.

- **Encadeamento entre abas**  
  - “Fluxo de Caixa” puxa “Mapa de Custos” e “Receitas e Benefícios” usando **intervalos iniciando na linha de dados** (evitar cabeçalhos).  
  - “Resumo Executivo” soma **do mês 1 até E3** via filtros/índice.

- **KPIs coerentes**  
  - Payback detecta **primeiro** mês com Acumulado ≥ 0.  
  - ROI conforme definição do projeto; VPL usa **taxa de desconto mensal** da aba Fluxo.  
  - TCO documenta **se há ou não Valor Residual** e a metodologia usada.

- **Texto do relatório**  
  - Estrutura: Resumo, Descrição Técnica, Estimativa de Custos, Benefícios, Indicadores, Riscos & Premissas.  
  - Cada número com **fonte** (aba/coluna) e, quando aplicável, **documento técnico** de apoio.



## 8) Modelos textuais para o Relatório

- **Tabela de Premissas**  
  - Colunas sugeridas: `Premissa | Valor | Fonte | Data | Responsável | Justificativa | Impacto | Cenário (Base/Ot./Pess.) | Aprovada? (S/N)`.

- **Tabela de Riscos**  
  - Colunas sugeridas: `Risco | Probabilidade | Impacto | Mitigação | Owner | Status`.

- **Bloco “Decisões e Recomendações”**  
  - Itens sugeridos: `Opção de rollout | Marcos (datas) | KPIs-alvo por fase | Ações de mitigação priorizadas`.



## 9) Conexões com Artefatos Técnicos

- **ETL/Orquestração** → custos de plataforma/manutenção; SLAs de carga.  
- **DW/Modelagem Dimensional** → performance, armazenamento, redução de retrabalho/erros (benefício).  
- **Dashboards (Power BI)** → automação de relatórios e suporte à decisão.  
- **Governança de Dados** → papéis (Data Steward), conformidade, auditoria e mitigação de riscos.

> No relatório, sempre vincule cada número a uma **fonte** (aba/coluna) e, quando necessário, ao **artefato técnico** pertinente.



## 10) Limitações e Convenções

- **Horizonte controlado por um único input (E3)** no Resumo Executivo (Quantidades de meses no período).  
- **Valor Residual**: usar **0** quando não existirem ativos tangíveis/perpétuos ou pré-pagos reembolsáveis; se houver, documentar claramente o critério.



## 11) Mapa rápido de origem dos números (onde olhar na planilha)

- **CAPEX** → “Mapa de Custos” (`Única`) → “Fluxo de Caixa” (col. **I**) → “Resumo Executivo”.  
- **Custos (OPEX)** → “Mapa de Custos” (`Mensal` + `Anual` rateado) → “Fluxo de Caixa” (col. **D**) → “Resumo Executivo”.  
- **Benefícios** → “Receitas e Benefícios” → “Fluxo de Caixa” (cols. **E/F/G**) → “Resumo Executivo”.  
- **Payback/ROI/TCO/VPL** → “Resumo Executivo” (derivados do **Fluxo de Caixa**, limitado por **E3**).


