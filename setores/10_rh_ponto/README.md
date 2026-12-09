# 10 — RH e ponto (SIGAGPE / SIGAPON)

## Tabelas

| Tabela | Descrição | Campos principais |
|---|---|---|
| SP8010 | Marcações de ponto | P8_MAT, P8_DATA, P8_HORA, P8_ORDEM, P8_TPMARCA (E/S), P8_RELOGIO |
| SPC010 | Apontamentos (horas por evento) | PC_MAT, PC_DATA, PC_PD (evento), PC_QUANTC (horas) |
| SP9010 | Eventos | P9_CODIGO, P9_DESC (normal, HE 50%, HE 100%, falta, atraso, adicional noturno) |
| SR8010 | Afastamentos | R8_MAT, R8_TIPO (férias, atestado, licença), R8_DATAINI, R8_DATAFIM |
| SRD010 | Acumulados da folha (simplificado) | RD_MAT, RD_PERIODO, RD_PD (verba), RD_VALOR, RD_CC |

## Regras

- Escalas: adm 8h seg–sex; oficina 12x36; terminal em 3 turnos 24/7; motoristas com jornada variável
- 4 marcações por dia; faltas 2–4%; HE concentrada nos picos portuários
- Férias de 30 dias por ano; atestados com sazonalidade (mais no inverno)
- Folha (SRD) gera o custo de pessoal da contabilidade e o valor-hora da manutenção

## Painel — KPIs

- Headcount por filial, área e função; turnover
- Absenteísmo e horas extras por mês e centro de custo
- Custo de pessoal por centro de custo

## Conferência

- Marcações em pares (E/S); ninguém marca ponto depois da demissão ou durante férias
