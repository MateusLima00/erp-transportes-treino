# 04 — Compras (SIGACOM)

## Tabelas

| Tabela | Descrição | Campos principais |
|---|---|---|
| SC1010 | Solicitações de compra | C1_NUM, C1_ITEM, C1_PRODUTO, C1_QUANT, C1_CC, C1_EMISSAO, C1_DATPRF |
| SC8010 | Cotações | C8_NUM, C8_FORNECE, C8_PRODUTO, C8_PRECO, C8_PRAZO |
| SC7010 | Pedidos de compra | C7_NUM, C7_ITEM, C7_FORNECE, C7_LOJA, C7_PRODUTO, C7_QUANT, C7_PRECO, C7_TOTAL, C7_EMISSAO, C7_DATPRF, C7_NUMSC, C7_CONAPRO (L/B) |
| SF1010 / SD1010 | NF de entrada (cabeçalho/itens) | F1_DOC, F1_SERIE, F1_FORNECE, F1_EMISSAO, F1_DTDIGIT, F1_VALBRUT / D1_COD, D1_QUANT, D1_VUNIT, D1_TOTAL, D1_PEDIDO, D1_CC, D1_TES |

Todas exclusivas por filial.

## Regras

- Fluxo: SC1 → SC8 (3 cotações) → SC7 → SD1 (com atraso de entrega realista)
- Serviços de terceiros da manutenção (STL tipo T) geram pedidos de serviço
- Compra de combustível gera NF que alimenta os tanques (ZT1)
- Preço com inflação de ~5% a.a.; 5% dos pedidos bloqueados na aprovação

## Painel — KPIs

- Volume comprado por mês, categoria e fornecedor (top 20)
- Lead time: SC → pedido → entrega
- Entregas no prazo × atrasadas por fornecedor
- Saving: menor cotação × preço pago

## Conferência

- Todo D1_PEDIDO existe na SC7; soma SD1 = F1_VALBRUT
