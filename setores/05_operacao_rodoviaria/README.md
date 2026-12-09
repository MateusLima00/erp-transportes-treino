# 05 — Operação rodoviária (customizada)

## Tabelas (Z = customizadas)

| Tabela | Descrição | Campos principais |
|---|---|---|
| SZ0010 | Rotas | Z0_ROTA, Z0_ORIGEM, Z0_DESTINO, Z0_UFORI, Z0_UFDES, Z0_KM, Z0_PEDAGIO |
| SZ1010 | Viagens | Z1_VIAGEM, Z1_ROTA, Z1_CAVALO, Z1_CARRETA1, Z1_CARRETA2, Z1_MOTOR (matrícula SRA), Z1_CLIENTE, Z1_LOJA, Z1_DTSAIDA, Z1_HRSAIDA, Z1_DTCHEG, Z1_HRCHEG, Z1_KMSAI, Z1_KMCHEG, Z1_TPCARGA (CNT20/CNT40/GRANEL/GERAL), Z1_PESO, Z1_VLFRETE, Z1_STATUS |
| SZ2010 | Ocorrências de viagem | Z2_VIAGEM, Z2_TIPO (atraso, avaria, quebra, multa, sinistro), Z2_DATA, Z2_VALOR |

## Regras

- Cavalo e carretas devem existir na ST9; motorista na SRA com função motorista
- KM da viagem coerente com a rota (±5%) e com hodômetro/abastecimentos do cavalo
- Um cavalo não faz duas viagens ao mesmo tempo; motorista respeita descanso mínimo
- Frete = R$/km por tipo de carga × km + pedágio, com reajuste anual
- Viagens de contêiner ligadas aos terminais (origem/destino = filial portuária)

## Painel — KPIs

- Viagens e receita por mês, rota e cliente
- Ocupação da frota (dias rodando / dias disponíveis)
- Tempo médio de viagem × previsto; ocorrências por tipo
- Receita por km e por cavalo; ranking de motoristas (ocorrências, consumo)

## Conferência

- Nenhuma sobreposição de viagens por cavalo; KMs batem com a TQN
