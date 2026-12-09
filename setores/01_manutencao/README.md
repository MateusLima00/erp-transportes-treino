# 01 — Manutenção (SIGAMNT)

## Tabelas

| Tabela | Descrição | Modo | Campos principais |
|---|---|---|---|
| ST6010 | Famílias de bens | compartilhado | T6_CODFAMI, T6_NOME, T6_YTIPO (RODO/PORTO/APOIO) |
| ST9010 | Bens | compartilhado | T9_CODBEM (16), T9_NOME, T9_CODFAMI, T9_CCUSTO, T9_YFILIAL, T9_PLACA, T9_DTCOMPR, T9_VALCPA, T9_CONTACU (km/horímetro), T9_TPCONTA (K/H), T9_SITBEM (A/I) |
| ST4010 | Serviços | compartilhado | T4_SERVICO, T4_NOME, T4_TIPOMAN (P=preventiva, C=corretiva, O=outros) |
| ST1010 | Funcionários da manutenção | exclusivo | T1_CODFUNC, T1_NOME, T1_ESPECIA, T1_CCUSTO, T1_VALHORA |
| STI010 | Planos de manutenção | exclusivo | TI_PLANO, TI_DESCRIC, TI_DATAINI |
| STJ010 | Ordens de serviço | exclusivo | ver abaixo |
| STL010 | Insumos da OS | exclusivo | TL_ORDEM, TL_SEQRELA, TL_TIPOREG (M/P/T/F), TL_CODIGO, TL_QUANTID, TL_UNIDADE, TL_CUSTO, TL_DTINICI, TL_DTFIM, TL_CCUSTO, TL_YSUBST (S/N) |
| TT9010 | Tarefas | compartilhado | TT9_TAREFA, TT9_DESCRI |

### STJ010 — campos

TJ_FILIAL, TJ_ORDEM (6), TJ_PLANO, TJ_TIPOOS (B=bem/L=localização), TJ_CODBEM, TJ_SERVICO,
TJ_CCUSTO, TJ_DTORIGI, TJ_HOORIGI, TJ_DTMPINI, TJ_DTMPFIM, TJ_DTMRINI, TJ_DTMRFIM,
TJ_SITUACA (P=pendente, L=liberada, C=cancelada), TJ_TERMINO (S/N), TJ_POSCONT (km/horímetro),
**TJ_CUSTMDO, TJ_CUSTMAT, TJ_CUSTMAS, TJ_CUSTTER, TJ_CUSTFER**, TJ_YITMCT (atividade), TJ_SOLICI.

## Regra dos 5 custos (obrigatória)

| Custo STJ | Origem na STL |
|---|---|
| TJ_CUSTMDO (mão de obra) | soma TL_CUSTO onde TL_TIPOREG = 'M' (horas × T1_VALHORA) |
| TJ_CUSTMAT (material) | soma TL_CUSTO onde TL_TIPOREG = 'P' e não substituído |
| TJ_CUSTMAS (material substituído) | soma TL_CUSTO onde TL_TIPOREG = 'P' e TL_YSUBST = 'S' |
| TJ_CUSTTER (terceiros) | soma TL_CUSTO onde TL_TIPOREG = 'T' |
| TJ_CUSTFER (ferramentas) | soma TL_CUSTO onde TL_TIPOREG = 'F' |

OS canceladas ou não terminadas podem ter custo parcial ou zero.

## Regras de geração

- Preventiva 60% / corretiva 35% / outras 5%; preventiva segue o contador do bem
- Bens com mais de 8 anos: 2× mais corretiva e mais material substituído
- Duração realista: preventiva 2–8 h, corretiva 1 h a 15 dias (cauda longa)
- Contador do bem (TJ_POSCONT) sempre crescente por bem ao longo do tempo
- Atividade (TJ_YITMCT): códigos como MEC-EX, ELE-IN, ARC-EX, PNE, LUB, FUN

## Sujeira

- ~1% excluídos; 2% de OS sem centro de custo; OS de localização (TJ_TIPOOS='L') sem bem;
  algumas OS abertas há mais de 1 ano

## Painel — KPIs

- Custo total por mês, empilhado pelos 5 custos
- Custo por família, por filial e por bem (top 20 bens mais caros)
- Preventiva × corretiva (quantidade e custo)
- MTTR e MTBF por família
- Backlog: OS abertas por idade
- Custo/km e custo/hora por família
- Filtros: período, filial, família, centro de custo

## Conferência

- Soma da STL por tipo = 5 custos da STJ (diferença zero)
- Todo TJ_CODBEM de OS tipo B existe na ST9
