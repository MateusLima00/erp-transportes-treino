# Git e GitHub neste projeto

## Dois ambientes: `main` e `dev`

| Branch | Papel | Regra |
|---|---|---|
| `main` | **Produção** — só o que já foi testado e funciona | Nunca commitar direto. Só recebe merge vindo da `dev` |
| `dev` | **Desenvolvimento** — onde tudo é feito e testado | Todo commit novo vai para cá primeiro |

Fluxo de toda alteração (consulta, tabela, gerador, painel):

```
editar → testar → commit na dev → push da dev → conferir → Pull Request dev → main → merge
```

## Primeira vez (no terminal do VS Code, dentro desta pasta)

```powershell
git init -b main
git config user.name "Mateus Costa de Lima"
git config user.email "SEU-EMAIL-PESSOAL"      # local: não mexe no global da empresa
git add .
git commit -m "chore: estrutura inicial do projeto"
```

Crie o repositório vazio no GitHub (conta pessoal, sem README, .gitignore ou licença), depois:

```powershell
git remote add origin https://MateusLima00@github.com/MateusLima00/erp-transportes-treino.git
git push -u origin main

# cria a dev a partir da main e envia para o GitHub
git switch -c dev
git push -u origin dev
```

## Proteger a `main` no GitHub

Repositório → **Settings → Branches → Add branch ruleset** (ou *Add rule*):

- Branch: `main`
- Marcar **Require a pull request before merging**
- Marcar **Block force pushes**

Assim nem você consegue dar push direto na main por engano: tudo passa por Pull Request.

## Dia a dia — sempre na `dev`

```powershell
git switch dev                 # garantir que está na dev
git pull                       # pegar o que estiver no GitHub
# ... editar / criar consultas, testar no SQL Server ...
git add .
git commit -m "feat(manutencao): consulta de custo por família"
git push                       # sobe para a dev do GitHub
```

No VS Code: o nome da branch fica no canto inferior esquerdo. Confira que está `dev` antes de commitar.

## Subir da `dev` para a `main` (quando estiver testado)

1. No GitHub, aparece o aviso **"dev had recent pushes" → Compare & pull request**
   (ou aba **Pull requests → New** → base: `main` ← compare: `dev`)
2. Título claro (ex.: `Fase 2 — manutenção`) e descrição do que mudou e como foi testado
3. Revise a aba **Files changed**
4. **Merge pull request → Confirm merge**
5. Atualizar a main local (opcional, só para ter a cópia):

```powershell
git switch main
git pull
git switch dev                 # volta para a dev para continuar trabalhando
```

## Quando a dev der errado

| Situação | Comando |
|---|---|
| Desfazer alterações ainda não commitadas de um arquivo | `git restore caminho/arquivo.sql` |
| Tirar um arquivo do stage | `git restore --staged caminho/arquivo.sql` |
| Desfazer o último commit **antes** do push (mantém as alterações) | `git reset --soft HEAD~1` |
| Desfazer um commit **já enviado** (cria um commit inverso, seguro) | `git revert <hash>` |
| Ver o histórico | `git log --oneline --graph --all` |

A `main` fica intacta enquanto o problema está só na `dev` — é para isso que servem os dois ambientes.

## Evolução (quando ficar confortável)

Branches de funcionalidade saindo da dev: `git switch -c feat/manutencao` → PR para `dev` →
testado → PR `dev` → `main`. Estrutura: `feat/*` → `dev` → `main`.

## Padrão de commit

| Tipo | Uso |
|---|---|
| feat | nova funcionalidade (tabela, gerador, consulta, painel) |
| fix | correção |
| docs | documentação |
| refactor | reorganização sem mudar comportamento |
| test | testes |
| chore | configuração, dependências, estrutura |

Formato: `tipo(setor): o que foi feito` — ex.: `fix(abastecimento): km/l negativo em hodômetro zerado`

## Nunca commitar

`.env`, `.venv/`, dados gerados (`data/`, `*.csv`), backups do banco. O `.gitignore` já cobre.
