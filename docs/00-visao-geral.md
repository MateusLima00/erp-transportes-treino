# Visão geral

## O que é

Um ERP simulado: o banco `ERP_TREINO` no SQL Server com as tabelas que uma transportadora
grande usaria no Protheus, cheias de dados fictícios coerentes, mais um painel de análise por setor.

## Como os setores se ligam

```
00_comum (filiais, CC, clientes, fornecedores, produtos, funcionários)
   │
   ├── 01_manutencao ──┬── 03_almoxarifado (peças que saem para as OS)
   │      │            └── 04_compras (peças e serviços de terceiros)
   │      └── usa bens que também abastecem ── 02_abastecimento
   │
   ├── 05_operacao_rodoviaria ─┐
   ├── 06_operacao_portuaria ──┴── 07_faturamento ── 08_financeiro (SE1)
   │
   ├── 04_compras ── 08_financeiro (SE2)
   ├── 10_rh_ponto ── custo de mão de obra (manutenção, operação)
   └── tudo ── 09_contabilidade (CT2 por centro de custo)
```

## Fluxos que precisam fechar

| Fluxo | Conferência |
|---|---|
| OS → insumos → custos | soma da STL por tipo = custos da STJ |
| OS → SA → saída de estoque | quantidade da SD3 (RE) ligada à OS = insumos tipo P |
| Compra → NF entrada → contas a pagar | SD1 total = SE2 valor por nota |
| Viagem/operação → CT-e → contas a receber | SF2 total = SE1 valor por nota |
| Abastecimento → consumo | litros × preço = valor total; hodômetro sempre crescente por bem |
| Movimentos → contabilidade | débito = crédito em cada lote da CT2 |
