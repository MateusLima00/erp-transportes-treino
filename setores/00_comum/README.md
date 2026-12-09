# 00 — Cadastros base (comum)

Base de todos os setores. Gerar primeiro.

## Tabelas

| Tabela | Descrição | Modo | Campos principais |
|---|---|---|---|
| SM0010* | Filiais (simplificada) | — | M0_CODFIL, M0_FILIAL (nome), M0_CIDADE, M0_ESTADO, M0_TIPO (ADM/BASE/TERMINAL) |
| CTT010 | Centros de custo | compartilhado | CTT_CUSTO (9), CTT_DESC01, CTT_CLASSE (1=sintético/2=analítico), CTT_YFILIAL, CTT_YAREA (MANUT/OPER/ADM/PORTO) |
| SA1010 | Clientes | compartilhado | A1_COD, A1_LOJA, A1_NOME, A1_CGC, A1_EST, A1_MUN, A1_YSEGMEN (importador, exportador, indústria, agro, varejo) |
| SA2010 | Fornecedores | compartilhado | A2_COD, A2_LOJA, A2_NOME, A2_CGC, A2_EST, A2_YCATEG (peças, pneus, combustível, serviços, TI...) |
| SB1010 | Produtos | por unidade | B1_COD (15), B1_DESC, B1_TIPO (MP/MC/PA/SV), B1_GRUPO, B1_UM, B1_YCUSTREF |
| SBM010 | Grupos de produto | compartilhado | BM_GRUPO, BM_DESC (filtros, óleos, pneus, freios, elétrica, motor, EPI...) |
| SRA010 | Funcionários | por unidade | RA_MAT, RA_NOME, RA_CC, RA_CODFUNC, RA_ADMISSA, RA_DEMISSA, RA_SALARIO, RA_SITFOLH |
| SRJ010 | Funções | compartilhado | RJ_FUNCAO, RJ_DESC (mecânico, eletricista, motorista, operador de reach stacker...) |

\* SM0 real fica em outro lugar no Protheus 12; aqui é tabela simples para facilitar.

## Regras

- Filiais exatamente as de `docs/03-empresa-ficticia.md`
- CTT: estrutura sintético/analítico por filial e área (ex.: `010101.MAN.OFC`)
- SB1: descrições realistas de peças de caminhão e equipamento portuário (sem marcas reais)
- SRA: salário coerente com a função; 8% de demitidos; admissões espalhadas desde 2010

## Sujeira

- ~1% excluídos em todas; alguns fornecedores duplicados com CNPJ igual e loja diferente

## Conferência

- Todo `RA_CC` existe na CTT; todo `B1_GRUPO` existe na SBM
