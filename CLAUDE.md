# CLAUDE.md — Instruções para o Claude Code

Este repositório é uma **base de treinamento** que imita o ERP TOTVS Protheus de uma
transportadora fictícia (rodoviária + portuária).

## Escopo do Claude Code (IMPORTANTE)

O dono do projeto está **estudando**. Divisão do trabalho:

| Claude Code FAZ | Claude Code NÃO FAZ |
|---|---|
| Docker / criação do banco | Painéis (`setores/*/painel/`, `paineis/`) |
| DDL das tabelas (`sql/01_ddl.sql`) | Consultas de estudo (`sql/consultas/`) |
| Geradores de dados (`seed/`, `gerador/`, `shared/`) | Análises em Python |
| Consultas de **conferência** (`sql/90_conferencia.sql`) | |
| Testes de coerência dos dados | |

Se for pedido algo da coluna da direita, **explique o caminho e dê dicas**, mas não escreva
a solução pronta — a não ser que o dono peça explicitamente o código.

Leia antes de qualquer tarefa:

1. `docs/01-padrao-protheus.md` — regras de nomenclatura e tipos (OBRIGATÓRIO)
2. `docs/03-empresa-ficticia.md` — perfil da empresa, filiais, volumes
3. `docs/02-roadmap.md` — fases e ordem de construção
4. `setores/<setor>/README.md` — especificação do setor em que você vai trabalhar

## Regras inegociáveis

- **Dados 100% fictícios.** Nunca use nomes, CNPJs, placas ou valores reais de empresas.
  Gere com Faker pt_BR e listas próprias. CNPJ/CPF gerados devem ser válidos no dígito, mas inventados.
- **Padrão Protheus** em todas as tabelas: sufixo `010`, prefixo nos campos, `CHAR` de tamanho fixo,
  datas `CHAR(8)` AAAAMMDD, `D_E_L_E_T_ CHAR(1)`, `R_E_C_N_O_ INT IDENTITY`, `R_E_C_D_E_L_ INT`.
- **Coerência entre setores.** Toda chave estrangeira aponta para um registro que existe
  (OS → bem existente; insumo → produto existente; título → nota existente).
- **Custos derivados, nunca aleatórios.** Ex.: os 5 custos da OS (STJ) são a soma da STL por tipo.
- **Sujeira controlada:** ~1% de registros com `D_E_L_E_T_ = '*'`, alguns campos opcionais vazios,
  como acontece numa base real. Documente cada "sujeira" no README do setor.
- **Escala parametrizável:** todo gerador recebe `--escala` (0.01 = 1% do volume). Sempre valide
  com 0.01 antes de gerar o volume completo.
- **Carga em lote:** use `fast_executemany` ou BCP. Nunca insira linha por linha.
- **Seed fixo** (`random.seed(42)`, `Faker.seed(42)`) para resultados reproduzíveis.

## Organização do código

- DDL do setor: `setores/<setor>/sql/01_ddl.sql`
- Consultas de conferência: `setores/<setor>/sql/90_conferencia.sql`
- Consultas de estudo: `setores/<setor>/sql/consultas/*.sql`
- Gerador: `setores/<setor>/seed/gerar.py` com função `gerar(engine, escala)`
- Painel (feito pelo dono, não pelo Claude Code): `setores/<setor>/painel/painel.py`
- Código comum (conexão, helpers de data, CNPJ, códigos Protheus): `shared/`
- Orquestração na ordem das dependências: `gerador/main.py`

## Boas práticas

- Python 3.12, type hints, funções pequenas, docstrings em português
- Formatação com `ruff format`; lint com `ruff check`
- Testes em `tests/` com pytest (ao menos as conferências de coerência)
- **Branches:** trabalhar SEMPRE na `dev`. Nunca commitar nem fazer push na `main`;
  a `main` só recebe Pull Request vindo da `dev` depois de testado (ver `docs/04-git-github.md`)
- Antes de commitar, rodar `git branch --show-current` e confirmar `dev`
- Commits pequenos, em português, no padrão: `feat(manutencao): gerador de OS e insumos`
  (tipos: feat, fix, docs, refactor, test, chore)
- Nunca commitar `.env`, dados gerados ou arquivos `.mdf/.bak`

## Ao terminar cada fase

1. Rodar a geração com `--escala 0.01`
2. Rodar `90_conferencia.sql` do setor e mostrar o resultado
3. Atualizar o README do setor com as tabelas geradas, volumes e a sujeira proposital
4. Sugerir a mensagem de commit (na `dev`) e o título do Pull Request `dev → main`
