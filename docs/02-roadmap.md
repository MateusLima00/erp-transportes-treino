# Roadmap

Cada fase é desenvolvida na `dev`, validada com `--escala 0.01` e só então sobe para a `main`
via Pull Request `dev → main` (ver `docs/04-git-github.md`). A coluna Branch é opcional,
para quando passar a usar branches de funcionalidade saindo da dev.
Copie o prompt da fase para o Claude Code (ele já lê o `CLAUDE.md` sozinho).

| Fase | Branch | Entrega |
|---|---|---|
| 0 | `chore/infra` | Docker, banco, `shared/`, orquestrador, app de painéis vazio |
| 1 | `feat/comum` | Cadastros base |
| 2 | `feat/manutencao` | Manutenção + painel |
| 3 | `feat/almoxarifado-compras` | Almoxarifado e compras + painéis |
| 4 | `feat/abastecimento` | Abastecimento + painel |
| 5 | `feat/operacao` | Operação rodoviária e portuária + painéis |
| 6 | `feat/faturamento-financeiro` | Faturamento e financeiro + painéis |
| 7 | `feat/rh-ponto` | RH e ponto + painel |
| 8 | `feat/contabilidade` | Contabilidade (integra tudo) + painel DRE |
| 9 | `feat/volume-total` | Geração na escala 1.0, índices, tuning |
| 10 | `docs/portfolio` | README final, prints dos painéis, diagrama |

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
- paineis/app.py (Streamlit) com menu lateral que importa o render() de cada setor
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
os 5 custos da STJ devem ser a soma da STL por tipo de insumo. Crie o painel
de manutenção com os KPIs do README. Valide com --escala 0.01.
```

## Fases 3 a 8

```
Execute a Fase N seguindo setores/<setor>/README.md: DDL, gerador ligado às
tabelas já existentes, conferências de coerência, consultas de estudo e painel.
Valide com --escala 0.01 antes de qualquer outra coisa.
```

## Fase 9 — Volume total

```
Gere tudo na escala 1.0. Antes: desligue índices não clusterizados durante a
carga e recrie no fim; use BCP se fast_executemany ficar lento. Rode todas as
conferências e me mostre tempos e tamanho do banco.
```

## Fase 10 — Portfólio

```
Atualize o README com descrição, diagrama dos setores (mermaid), prints dos
painéis em docs/img/, exemplos de consultas SQL e o que aprendi em cada fase.
```
