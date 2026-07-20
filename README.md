# Sanar Data Trust — Garantia de Confiabilidade Analítica para a BU
**Autor:** Gustavo Santana  

---

## Motivação do Negócio

Toda vez que um painel de bordo no Metabase exibe um número inconsistente ou fora do fuso horário correto, a Unidade de Negócio da Sanar perde dinheiro. 

*   **Paralisia de Decisão:** Gerentes de Produto (PMs) e stakeholders gastam horas em reuniões discutindo *se o dado está certo* em vez de decidir estratégias de conversão de produtos como o SanarFlix ou cursos do Cetrus.
*   **Desperdício de Engenharia (Custo Hora/Homem):** Cientistas e Engenheiros de dados são interrompidos diariamente por chamados de suporte para investigar "de onde veio essa métrica" ou "por que o faturamento mudou", drenando o tempo que deveria estar focado em modelos de IA e ML produtivos.

Este projeto ataca diretamente esse vazamento de eficiência financeira e operacional, blindando a receita da BU com governança ativa.

---

## Impacto Direto nos Ponteiros de Negócio

A implementação desta esteira de dados inteligente entrega três retornos claros sobre o investimento:

1.  **Democratização com Segurança (Zero Chamados Ocultos):** O dado é limpo, padronizado e pré-agregado automaticamente. As equipes de negócio ganham autonomia para criar análises no Metabase ou Power BI sem risco de extrair métricas duplicadas ou distorcidas.
2.  **Mitigação de Risco de Compliance & Growth:** Identificamos e isolamos registros órfãos ou corrompidos antes que eles cheguem aos relatórios de faturamento. Isso garante que o cálculo do Custo de Aquisição de Cliente (CAC) e do Valor do Tempo de Vida do Cliente (LTV) seja 100% fidedigno, evitando investimentos errados em campanhas de marketing.
3.  **Auditoria em Minutos (Data Health Card):** Introduzimos uma marcação explícita de atualização que avisa o usuário final o quão fresco é aquele dado. A investigação de qualquer anomalia histórica cai de dias para minutos.

---

## A Única Fonte da Verdade (Jornada do Dado)

O fluxo transforma o caos de eventos brutos em clareza comercial por meio de três estágios de refino:

*   **Ponto de Entrada (Conformidade Comercial):** Garantia de que a estrutura enviada pelos sistemas de origem respeita os requisitos mínimos de negócio.
*   **Ponto de Confiança (Dados Prontos para Uso):** Tradução de códigos técnicos abstratos para a linguagem real dos produtos Sanar. Limpeza de ruídos que mascaram a real performance do funil de vendas.
*   **Ponto de Consumo (Decisão Gerencial):** Indicadores consolidados de faturamento e volume por categoria prontos para consumo imediato.

---

## Ativação Rápida da Esteira
O motor que roda essa solução opera em segundo plano, projetado para consumir o mínimo de memória e hardware da empresa, otimizando os custos de nuvem/infraestrutura local:

1. Suba o ecossistema enxuto com apenas um comando no terminal: `docker compose up -d`
2. Dispare a esteira de orquestração via interface em `http://localhost:8080`.