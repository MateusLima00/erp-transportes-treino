# 07 — Faturamento (SIGAFAT)

## Tabelas

| Tabela | Descrição | Campos principais |
|---|---|---|
| SF2010 / SD2010 | NF de saída / CT-e (cabeçalho/itens) | F2_DOC, F2_SERIE, F2_CLIENTE, F2_LOJA, F2_EMISSAO, F2_VALBRUT, F2_VALICM, F2_YORIGEM (VIAGEM/PORTO/ARMAZ) / D2_COD (serviço), D2_QUANT, D2_PRCVEN, D2_TOTAL, D2_YREFER (viagem, escala ou contêiner) |

## Regras

- Cada viagem concluída gera um CT-e; serviços portuários faturam por escala/cliente; armazenagem mensal
- Impostos simplificados (ICMS 12%/7% interestadual, ISS 5% nos serviços portuários)
- 1% das notas canceladas (excluídas) e reemitidas

## Painel — KPIs

- Faturamento por mês, filial, origem (rodo/porto/armazenagem) e cliente
- Top clientes e concentração (curva ABC); ticket médio
- Impostos sobre o faturamento

## Conferência

- Toda viagem concluída tem CT-e; soma SD2 = F2_VALBRUT
