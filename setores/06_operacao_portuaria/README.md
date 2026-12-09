# 06 — Operação portuária (customizada)

## Tabelas

| Tabela | Descrição | Campos principais |
|---|---|---|
| SZ3010 | Navios | Z3_NAVIO, Z3_NOME (fictício), Z3_ARMADOR (fictício), Z3_BANDEIR, Z3_TEU, Z3_CALADO |
| SZ5010 | Atracações (escalas) | Z5_ESCALA, Z5_NAVIO, Z5_BERCO, Z5_DTATRAC, Z5_HRATRAC, Z5_DTDESAT, Z5_HRDESAT, Z5_QTDEMB, Z5_QTDDESC, Z5_STATUS |
| SZ4010 | Movimentos de contêiner | Z4_MOVTO, Z4_CONTEIN (sigla fictícia 4 letras + 7 dígitos), Z4_TAMANHO (20/40), Z4_TIPO (DRY/REEFER/TANK), Z4_CHEIO (S/N), Z4_OPERAC (EMB/DESC/GATE-IN/GATE-OUT/REMOCAO), Z4_ESCALA, Z4_EQUIP (bem da ST9), Z4_OPERADOR (SRA), Z4_DATA, Z4_HORA, Z4_PESO, Z4_CLIENTE |
| SZ6010 | Armazenagem | Z6_CONTEIN, Z6_DTENTR, Z6_DTSAIDA, Z6_DIAS, Z6_VALOR |

## Regras

- Só filiais do tipo TERMINAL têm operação portuária
- Movimentos dentro da janela de atracação; produtividade realista do MHC/portêiner (20–35 mov/h)
- Equipamento parado em OS corretiva não pode movimentar contêiner no mesmo horário
- Ciclo de vida do contêiner: gate-in → armazenagem → embarque (ou desembarque → gate-out)
- Reefer 10–15% do total, com tomada de energia na armazenagem

## Painel — KPIs

- Movimentos por mês, terminal e operação; TEUs
- Produtividade: movimentos por hora de atracação, por equipamento e por operador
- Tempo de estadia do navio; dwell time do contêiner no pátio
- Receita de armazenagem; ocupação do pátio

## Conferência

- Todo Z4_EQUIP existe na ST9 e não está em OS corretiva naquele horário
