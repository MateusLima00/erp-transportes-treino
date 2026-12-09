# Roadmap

Cada fase é desenvolvida na `dev`, validada com `--escala 0.01` e só então sobe para a `main`
via Pull Request `dev → main` (ver `docs/04-git-github.md`). A coluna Branch é opcional,
para quando passar a usar branches de funcionalidade saindo da dev.
Copie o prompt da fase para o Claude Code (ele já lê o `CLAUDE.md` sozinho).

Duas trilhas:

- **Trilha do Claude Code (dados):** fases 0 a 9 — banco, tabelas e dados fictícios
- **Trilha do Mateus (estudo):** consultas SQL e painéis Python de cada setor, feitos à mão,
  depois que o setor tiver dados

| Fase | Claude Code gera | Depois eu pratico |
|---|---|---|
| 0 | Docker, banco, `shared/`, orquestrador | Conectar no banco pelo VS Code/SSMS |
| 1 | Cadastros base | Consultas simples (SELECT, WHERE, ORDER BY) |
| 2 | Manutenção | Joins, GROUP BY, custos; painel de manutenção |
| 3 | Almoxarifado e compras | Subconsultas, CTEs; painéis de estoque e compras |
| 4 | Abastecimento | Window functions (LAG para km/l); painel de abastecimento |
| 5 | Operação rodoviária e portuária | Datas e horas, sobreposição; painéis de operação |
| 6 | Faturamento e financeiro | Aging, CASE WHEN; painéis financeiros |
| 7 | RH e ponto | Agregações por período; painel de RH |
| 8 | Contabilidade | DRE com PIVOT; painel DRE |
| 9 | Volume total (escala 1.0) | Performance: índices, plano de execução |
| 10 | — | README final de portfólio com prints dos meus painéis |

---

## Fase 0 — Infraestrutura

```
Leia o CLAUDE.md e os docs. Execute a Fase 0:
- database/00_create_database.sql (banco ERP_TREINO, recovery SIMPLE)
- shared/conexao.py (engine SQLAlchemy a partir do .env, fast_executemany=True)
- shared/protheus.py (helpers: data AAAAMMDD, códigos sequenciais com zeros,
  aplicar exclusão lógica em ~1%, CNPJ/CPF válidos fictícios, carga em lote)
- gerador/main.py com argumentos --escala e --setores, chamando os setores na ordem
  de dependência e medindo tempo de cada um
- tests/ com pytest configurado
Me mostre como subir o Docker e testar a conexão.
```

## Fase 1 — Cadastros base

```
Execute a Fase 1 seguindo setores/00_comum/README.md: DDL, gerador e conferência.
Valide com --escala 0.01 e mostre o resultado do 90_conferencia.sql.
```

## Fase 2 — Manutenção

```
Execute a Fase 2 seguindo setores/01_manutencao/README.md. Atenção especial:
os 5 custos da STJ devem ser a soma da STL por tipo de insumo.
NÃO crie painel nem consultas de estudo. Valide com --escala 0.01.
```

## Fases 3 a 8

```
Execute a Fase N seguindo setores/<setor>/README.md: DDL, gerador ligado às
tabelas já existentes e conferências de coerência. NÃO crie painel nem consultas de estudo.
Valide com --escala 0.01 antes de qualquer outra coisa.
```

## Fase 9 — Volume total

```
Gere tudo na escala 1.0. Antes: desligue índices não clusterizados durante a
carga e recrie no fim; use BCP se fast_executemany ficar lento. Rode todas as
conferências e me mostre tempos e tamanho do banco.
```

## Fase 10 — Portfólio (eu faço)

```
(Feita por mim.) README com descrição, diagrama dos setores, prints dos meus
painéis em docs/img/, minhas melhores consultas e o que aprendi em cada fase.
```
