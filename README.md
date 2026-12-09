# ERP Transportes — Base de Treinamento (dados fictícios)

Banco de dados em **SQL Server** que imita a estrutura do **TOTVS Protheus** de uma
transportadora **fictícia** de grande porte, com operação **rodoviária e portuária**.
Cada setor da empresa tem suas tabelas e um gerador de dados (feitos com apoio do Claude Code)
e um **painel de análise em Python** com consultas SQL que eu escrevo à mão para praticar.

> ⚠️ **Todos os dados são fictícios**, gerados por script. Nenhum dado real de empresa,
> cliente ou funcionário é usado. Nomes de tabelas e campos seguem o padrão do Protheus
> apenas para fins de estudo.

## Objetivos

- Praticar **SQL** (joins, agregações, CTEs, window functions) em um modelo ERP realista
- Praticar **Python** para dados (pandas, SQLAlchemy, Plotly, Streamlit)
- Praticar **Git/GitHub**, organização de projeto e boas práticas
- Servir de **portfólio**

## Setores

| Pasta | Setor | Painel |
|---|---|---|
| `setores/00_comum` | Cadastros base (filiais, centros de custo, clientes, fornecedores, produtos, funcionários) | — |
| `setores/01_manutencao` | Manutenção de frota e equipamentos (OS, bens, insumos, custos) | Custos e indicadores de manutenção |
| `setores/02_abastecimento` | Abastecimento (postos, tanques, combustíveis, consumo) | Consumo e km/l |
| `setores/03_almoxarifado` | Almoxarifado (saldos, SA, movimentações) | Estoque e giro |
| `setores/04_compras` | Compras (solicitações, pedidos, NF de entrada) | Compras e fornecedores |
| `setores/05_operacao_rodoviaria` | Operação rodoviária (viagens, fretes, motoristas) | Viagens e receita por rota |
| `setores/06_operacao_portuaria` | Operação portuária (navios, atracações, contêineres) | Produtividade do terminal |
| `setores/07_faturamento` | Faturamento (CT-e/NF de serviço) | Faturamento e clientes |
| `setores/08_financeiro` | Financeiro (contas a pagar/receber, bancos) | Fluxo de caixa e inadimplência |
| `setores/09_contabilidade` | Contabilidade (plano de contas, lançamentos) | DRE e custos por centro |
| `setores/10_rh_ponto` | RH e ponto (marcações, horas extras, afastamentos) | Absenteísmo e horas extras |

## Estrutura

```
.
├── CLAUDE.md               # instruções para o Claude Code
├── docker-compose.yml      # SQL Server Developer
├── .env.example            # variáveis de conexão (copiar para .env)
├── requirements.txt
├── docs/                   # visão geral, padrão Protheus, empresa fictícia, roadmap
├── database/               # criação do banco
├── shared/                 # código Python comum (conexão, utilitários)
├── gerador/                # orquestrador da geração de dados
├── setores/<setor>/
│   ├── README.md           # especificação do setor (tabelas, regras, volumes, KPIs do painel)
│   ├── sql/                # DDL, conferência e consultas/ (minhas consultas de estudo)
│   ├── seed/               # gerador de dados do setor
│   └── painel/             # meu painel de análise do setor
└── paineis/                # app principal que reúne os painéis
```

## Como rodar

```bash
cp .env.example .env              # ajuste a senha
docker compose up -d              # sobe o SQL Server
python -m venv .venv
.venv\Scripts\activate            # Windows
pip install -r requirements.txt
python -m gerador.main --escala 0.01   # 1% do volume para validar
python -m gerador.main --escala 1      # volume completo
streamlit run paineis/app.py
```

## Stack

SQL Server 2022 Developer · Docker · Python 3.12 · pandas · SQLAlchemy/pyodbc · Faker pt_BR · Plotly · Streamlit · Git/GitHub

## Licença

MIT — projeto de estudo.
