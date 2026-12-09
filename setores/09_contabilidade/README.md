# 09 — Contabilidade (SIGACTB)

Último setor a gerar: contabiliza os movimentos de todos os outros.

## Tabelas

| Tabela | Descrição | Campos principais |
|---|---|---|
| CT1010 | Plano de contas | CT1_CONTA, CT1_DESC01, CT1_CLASSE (1=sintética/2=analítica), CT1_NORMAL (1=devedora/2=credora) |
| CT2010 | Lançamentos | CT2_DATA, CT2_LOTE, CT2_SBLOTE, CT2_DOC, CT2_LINHA, CT2_DC (1=débito/2=crédito/3=partida dobrada), CT2_DEBITO, CT2_CREDIT, CT2_VALOR, CT2_CCD, CT2_CCC, CT2_HIST, CT2_ORIGEM |

## Regras

- Plano de contas de transportadora: receita de frete, receita portuária, combustível,
  manutenção (peças, serviços, MDO), pessoal, depreciação, pedágio, seguros
- Lançamentos derivados: NF entrada, NF saída, requisição de estoque, folha, baixas, depreciação mensal
- Débito = crédito em todo lote; custo sempre com centro de custo

## Painel — KPIs

- DRE mensal e acumulada (receita bruta → líquida → EBITDA → resultado)
- Custo por centro de custo e por área (manutenção, operação, adm)
- Margem por filial; evolução das despesas

## Conferência

- Soma de débitos = soma de créditos por lote; nenhuma conta sintética com lançamento
