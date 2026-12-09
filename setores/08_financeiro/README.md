# 08 — Financeiro (SIGAFIN)

## Tabelas

| Tabela | Descrição | Campos principais |
|---|---|---|
| SA6010 | Bancos/contas (fictícios) | A6_COD, A6_AGENCIA, A6_NUMCON, A6_NOME |
| SE1010 | Contas a receber | E1_PREFIXO, E1_NUM, E1_PARCELA, E1_TIPO, E1_CLIENTE, E1_LOJA, E1_EMISSAO, E1_VENCTO, E1_VENCREA, E1_VALOR, E1_SALDO, E1_BAIXA |
| SE2010 | Contas a pagar | E2_PREFIXO, E2_NUM, E2_PARCELA, E2_TIPO, E2_FORNECE, E2_LOJA, E2_EMISSAO, E2_VENCTO, E2_VALOR, E2_SALDO, E2_BAIXA, E2_NATUREZ |
| SE5010 | Movimentação bancária | E5_DATA, E5_BANCO, E5_RECPAG (R/P), E5_VALOR, E5_NUMERO, E5_HISTOR |
| SED010 | Naturezas | ED_CODIGO, ED_DESCRIC |

## Regras

- SE1 nasce das notas de saída (SF2); SE2 das notas de entrada (SF1) e da folha
- Parcelas de 30/60/90 dias; 6% de inadimplência a receber; atrasos com cauda longa
- Toda baixa gera um SE5; saldo bancário nunca negativo sem conta garantida

## Painel — KPIs

- Fluxo de caixa realizado × previsto (mensal)
- Aging a receber e a pagar (a vencer, 1–30, 31–60, 61–90, 90+)
- Inadimplência por cliente; prazo médio de recebimento e de pagamento
- Saldo por banco

## Conferência

- Soma SE1 por nota = F2_VALBRUT; soma SE2 por nota = F1_VALBRUT; E1_SALDO = valor − baixas
