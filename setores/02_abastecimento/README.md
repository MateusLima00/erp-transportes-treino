# 02 — Abastecimento

Toda transportadora tem: postos internos (tanques nas bases) e abastecimento externo (rede credenciada).

## Tabelas

| Tabela | Descrição | Modo | Campos principais |
|---|---|---|---|
| TQM010 | Combustíveis | compartilhado | TQM_CODCOM, TQM_NOMCOM (diesel S10, diesel S500, ARLA 32, gasolina, GNV) |
| TQF010 | Postos | compartilhado | TQF_CODIGO, TQF_LOJA, TQF_NREDUZ, TQF_TIPPOS (1=interno/2=externo), TQF_CIDADE, TQF_ESTADO |
| TQI010 | Tanques dos postos internos | exclusivo | TQI_CODPOS, TQI_TANQUE, TQI_CODCOM, TQI_CAPMAX |
| TQN010 | Abastecimentos | exclusivo | TQN_FROTA (código do bem), TQN_PLACA, TQN_DTABAS, TQN_HRABAS, TQN_POSTO, TQN_LOJA, TQN_TANQUE, TQN_CODCOM, TQN_QUANT, TQN_VALUNI, TQN_VALTOT, TQN_HODOM, TQN_CODMOT, TQN_CCUSTO |
| ZT1010 | Entradas de combustível nos tanques (custom) | exclusivo | ZT1_TANQUE, ZT1_DATA, ZT1_QUANT, ZT1_VALUNI, ZT1_DOC (NF), ZT1_FORNEC |

> Nomes inspirados no módulo de frotas do SIGAMNT; ZT1 é customizada.

## Regras

- Só abastecem bens que consomem combustível (cavalos, trucks, reach stackers, geradores...)
- Consumo coerente: cavalo 6x4 2,0–2,8 km/l; reach stacker 12–20 l/h
- Hodômetro/horímetro sempre crescente por bem; casar com o contador da manutenção
- ARLA 32 ≈ 5% do volume de diesel S10
- Preço do diesel com variação mensal; posto externo ~8% mais caro que interno
- Saldo do tanque nunca negativo: entradas (ZT1) − saídas (TQN tanque interno)

## Sujeira

- 0,5% de hodômetro digitado errado (salto ou retrocesso) — ótimo para detectar outliers

## Painel — KPIs

- Litros e R$ por mês, por combustível e por filial
- km/l e l/h por família e por bem (ranking dos piores)
- Preço médio pago: interno × externo
- Saldo dos tanques e dias de autonomia
- Alertas: consumo fora do padrão e hodômetro inconsistente

## Conferência

- QUANT × VALUNI = VALTOT; saldo de tanque ≥ 0 em todo dia
