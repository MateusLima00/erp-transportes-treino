# 03 — Almoxarifado (SIGAEST)

## Tabelas

| Tabela | Descrição | Modo | Campos principais |
|---|---|---|---|
| NNR010 | Armazéns | exclusivo | NNR_CODIGO, NNR_DESCRI |
| SB2010 | Saldos por armazém | exclusivo | B2_COD, B2_LOCAL, B2_QATU, B2_VATU1, B2_CM1 (custo médio) |
| SCP010 | Solicitações ao armazém (SA) | exclusivo | CP_NUM, CP_ITEM, CP_PRODUTO, CP_QUANT, CP_LOCAL, CP_CC, CP_EMISSAO, CP_SOLICIT, CP_OP (OS), CP_STATUS, CP_QUJE |
| SD3010 | Movimentos internos | exclusivo | D3_TM (RE/DE), D3_COD, D3_QUANT, D3_CUSTO1, D3_LOCAL, D3_CC, D3_EMISSAO, D3_DOC, D3_ORDEM (OS), D3_NUMSEQ |

## Regras

- Insumo tipo P da STL ⇒ SA (SCP) ⇒ requisição (SD3, D3_TM = 'RE') com mesmo produto, quantidade e OS
- Entrada de compra (SD1) aumenta o saldo; requisição diminui; custo médio recalculado
- Saldo nunca negativo; 10% das SAs atendidas parcialmente ou com atraso
- Inventário anual gera ajustes (DE/RE) pequenos

## Painel — KPIs

- Valor em estoque por grupo e armazém
- Giro e cobertura em dias; itens parados há mais de 180 dias
- Curva ABC por valor consumido
- SAs: tempo de atendimento, atendidas × pendentes
- Consumo por centro de custo

## Conferência

- Saldo SB2 = soma das entradas − saídas da SD3/SD1 por produto e armazém
