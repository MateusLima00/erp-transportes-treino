# Padrão Protheus usado no projeto

> Estrutura **inspirada** no Protheus para estudo. Campos de tabelas padrão seguem os nomes
> conhecidos (STJ, ST9, SB1...); tabelas de operação portuária/rodoviária são **customizadas**
> (prefixo Z), como nas empresas reais.

## Tabelas

- Nome = alias de 3 letras + código da empresa `01` + `0` → `STJ010`, `SB1010`, `SZ1010`
- Customizadas: `SZ1`…`SZ9`, `ZA1`… (no projeto: operação rodoviária e portuária)

## Campos

| Regra | Exemplo |
|---|---|
| Prefixo = alias sem o S inicial (ou o alias inteiro, se começar com Z) | `TJ_ORDEM` (STJ), `B1_COD` (SB1), `Z1_VIAGEM` (SZ1) |
| Filial sempre o 1º campo | `TJ_FILIAL CHAR(6)` |
| Texto em `CHAR(n)` (completa com espaços) | `B1_DESC CHAR(30)` |
| Data em `CHAR(8)` AAAAMMDD, vazio = 8 espaços | `TJ_DTORIGI = '20260315'` |
| Hora em `CHAR(5)` HH:MM | `TJ_HOINI = '08:30'` |
| Número em `FLOAT` | `TJ_CUSTMAT` |
| Campos de controle | `D_E_L_E_T_ CHAR(1)`, `R_E_C_N_O_ INT IDENTITY`, `R_E_C_D_E_L_ INT DEFAULT 0` |
| Campo customizado em tabela padrão | prefixo + `Y` → `TJ_YITMCT` |

## Exclusão lógica

Registro excluído: `D_E_L_E_T_ = '*'` e `R_E_C_D_E_L_ = R_E_C_N_O_`. Ativo: `D_E_L_E_T_ = ' '`.
Toda consulta filtra `D_E_L_E_T_ = ' '` (na tabela principal no `WHERE`, nas de `LEFT JOIN` no `ON`).

## Filiais e compartilhamento

Filial com 6 dígitos: empresa (2) + unidade de negócio (2) + filial (2). Ex.: `010101`.

| Modo | `XX_FILIAL` grava | Usado em |
|---|---|---|
| Exclusivo | `010101` | STJ, STL, TQN, SB2, SD3, SCP, SC7, SF1, SF2, SE1, SE2, CT2, SP8 |
| Compartilhado por unidade | `0101  ` | SB1, SRA |
| Compartilhado total | `      ` | ST9, ST6, ST4, SA1, SA2, CT1, CTT |

Junção que funciona para qualquer modo:
`AND B.XX_FILIAL = LEFT(A.YY_FILIAL, LEN(B.XX_FILIAL))`

## Índices

Criar índice clusterizado em `R_E_C_N_O_` e índice não clusterizado na chave de negócio
(`FILIAL + código`), igual ao índice 1 do SIX. Ex.: `STJ010 (TJ_FILIAL, TJ_ORDEM, D_E_L_E_T_)`.
