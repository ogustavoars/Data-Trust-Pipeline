# Contrato de Dados & Governança (Data Trust Pipeline)
**Unidade de Negócio:** Core Sanar (E-commerce & Assinaturas)  
**Proprietário do Pipeline:** Gustavo Santana (Technical Data Analyst IC1)  
**Última Revisão:** 2026-07-20  

---

## 1. Visão Geral do Negócio e Objetivo
Este documento estabelece as regras de governança, qualidade e integridade para a esteira analítica da Unidade de Negócio da Sanar. O objetivo central deste contrato é erradicar a insegurança analítica reportada pelos stakeholders gerenciais, garantindo uma **Única Fonte da Verdade (SSOT)** nos painéis operacionais do Metabase e relatórios estratégicos.

A integridade deste fluxo garante que qualquer anomalia observada em nossos KPIs (Faturamento Acumulado, Volume de Vendas e Ticket Médio) possa ser rastreada em minutos (baixo *Lead Time* de investigação), assegurando a autonomia dos times de Produto e Engenharia nos ritos diários.

---

## 2. Linhagem Holística do Dado (Data Lineage)
O ciclo de vida do dado é rigidamente segregado em três estágios para mitigar os riscos de indisponibilidade ou ingestão oculta:

[ Origem externa: Logs de Navegação Kaggle ]
│
▼
┌────────────────────────────────────────────────────────┐
│ 1. Camada BRONZE (Ingestão / Raw)                      │
│ - Arquivo: plugins/data/bronze/sanar_amostra_bronze.csv│
│ - Estado: Dados brutos, sem tratamento estrutural.     │
└──────────────────┬─────────────────────────────────────┘
│
▼ (Validação do Contrato de Qualidade)
┌────────────────────────────────────────────────────────┐
│ 2. Camada SILVER (Limpeza e Padronização)              │
│ - Arquivo: plugins/data/silver/sanar_eventos_limpos.csv│
│ - Estado: Dados limpos, tipados e em português claro.  │
└──────────────────┬─────────────────────────────────────┘
│
▼ (Agregação de Regras de Negócio)
┌────────────────────────────────────────────────────────┐
│ 3. Camada GOLD (Métricas de Negócio / Curated)         │
│ - Arquivo: plugins/data/gold/kpi_vendas_produtos.csv   │
│ - Estado: KPIs agregados por produto prontos para BI.  │
└────────────────────────────────────────────────────────┘

---

## 3. Especificações Técnicas e Regras de Qualidade

### 3.1 Camada Bronze -> Validação de Esquema (Schema Verification)
Antes de qualquer processamento na camada Silver, o pipeline executa uma varredura de metadados de baixo consumo calçado nas primeiras linhas (`nrows=5`).
*   **Regra de Negócio:** Garantir que o provedor de origem não alterou a estrutura do log, o que quebraria os dashboards downstream.
*   **Campos Obrigatórios Identificados:** `event_time`, `event_type`, `product_id`, `category_code`, `price`, `user_id`, `user_session`.

### 3.2 Camada Silver -> Limpeza e Enriquecimento Semântico
Durante a quebra de arquivos em blocos performáticos (`chunksize=20000`), o pipeline aplica as regras de governança ativa:

| Campo Original (Bronze) | Campo Destino (Silver) | Tipo de Dado | Regra de Qualidade / Impacto no Negócio |
| :--- | :--- | :--- | :--- |
| `event_time` | `timestamp_evento` | `datetime64` | Remoção de fuso horário abstrato. Permite análises históricas de sazonalidade e comportamento de compra consistentes. |
| `event_type` | `tipo_acao` | `string` | Mapeamento do funil (`view`, `cart`, `purchase`). Nossos relatórios de faturamento dependem estritamente do filtro de ações válidas. |
| `category_code` | `produto_sanar` | `string` | **Regra Crítica Sanar:** Tradução de códigos genéricos para o portfólio real (SanarFlix, Cetrus, Livros, Pós-Graduação). Alinha os dados à taxonomia corporativa. |
| `price` | `valor_item` | `float64` | Garantia de valores monetários positivos para evitar distorções nos cálculos de receita acumulada. |
| `user_id` | `id_usuario` | `int64` | **Filtro Hard Deletion:** Linhas com `user_id` nulo são descartadas na Silver. Compras sem rastreabilidade de usuário mascaram o CAC (Custo de Aquisição de Cliente) e quebram análises de Cohort. |

### 3.3 Camada Gold -> Sumarização Executiva (Single Source of Truth)
A camada Gold consolida a inteligência analítica. O pipeline aplica a agregação final:
*   **Filtro:** Apenas registros onde `tipo_acao == 'purchase'`.
*   **Métricas Geradas:**
    *   `faturamento_total`: Soma acumulada do valor dos itens por produto.
    *   `total_vendas`: Contagem de volume transacionado por produto.
*   **Data Health Attribute:** Inclusão forçada da coluna `ultima_atualizacao`. 

---

## 4. Impacto nos Ponteiros de Negócio (Business Value)

1.  **Eliminação do Risco Gerencial:** Ao blindar a camada Gold contra dados duplicados ou órfãos, mitigamos o risco de tomadas de decisão estratégicas equivocadas por parte dos diretores e Pms da BU.
2.  **Redução Crítica de Suporte Técnico (Lead Time):** O histórico analítico claro reduz o tempo gasto investigando inconsistências de "dias" para "minutos", liberando a engenharia de dados para focar em novos pipelines e inteligência de IA/ML.
3.  **Data Health Visível:** A coluna `ultima_atualizacao` será diretamente plugada no topo do dashboard através de um *Data Health Card*. O usuário de negócio passa a consumir as informações de maneira 100% autônoma, sabendo exatamente quando o motor rodou.