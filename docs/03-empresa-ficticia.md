# Empresa fictícia: NovaRota Transportes e Terminais S.A.

> Empresa **inventada** para o projeto. Qualquer semelhança com empresa real é coincidência.

- Ramo: transporte rodoviário de cargas (contêineres, granel, carga geral) e operação de terminais portuários
- Porte: grande — ~4.500 funcionários, 12 filiais, 5 anos de histórico (2022–2026)
- Código da empresa no "Protheus": `01`

## Filiais

| Código | Nome | Tipo | UF |
|---|---|---|---|
| 010101 | Matriz Fortaleza | Administrativo + base rodoviária | CE |
| 010102 | Terminal Pecém | Terminal portuário | CE |
| 010103 | Base Maracanaú | Oficina central + base rodoviária | CE |
| 010201 | Terminal Suape | Terminal portuário | PE |
| 010202 | Base Recife | Base rodoviária | PE |
| 010301 | Terminal Salvador | Terminal portuário | BA |
| 010401 | Terminal Santos | Terminal portuário | SP |
| 010402 | Base Campinas | Base rodoviária | SP |
| 010403 | Base Guarulhos | Base rodoviária | SP |
| 010501 | Terminal Paranaguá | Terminal portuário | PR |
| 010601 | Terminal Itajaí | Terminal portuário | SC |
| 010701 | Base Manaus | Base rodoviária + hidroviário | AM |

## Volumes alvo (escala 1.0)

| Dado | Tabela | Volume |
|---|---|---|
| Centros de custo | CTT | 300 |
| Clientes / fornecedores | SA1 / SA2 | 15.000 / 8.000 |
| Produtos | SB1 | 40.000 |
| Funcionários | SRA | 4.500 |
| Famílias de bens / bens | ST6 / ST9 | 40 / 5.000 |
| Ordens de serviço | STJ | 600.000 |
| Insumos de OS | STL | 3.000.000 |
| Abastecimentos | TQN | 2.500.000 |
| SAs / movimentos de estoque | SCP / SD3 | 1.500.000 / 4.000.000 |
| Pedidos de compra / NF entrada | SC7 / SF1+SD1 | 400.000 / 350.000 |
| Viagens rodoviárias | SZ1 | 900.000 |
| Atracações / movimentos de contêiner | SZ3 / SZ4 | 15.000 / 6.000.000 |
| CT-e / NF de saída | SF2+SD2 | 1.200.000 |
| Títulos a receber / pagar | SE1 / SE2 | 1.300.000 / 900.000 |
| Lançamentos contábeis | CT2 | 8.000.000 |
| Marcações de ponto | SP8 | 20.000.000 |

Total ≈ 50 milhões de linhas. Use **SQL Server Developer** (o Express limita o banco a 10 GB).

## Frota e equipamentos (famílias)

Rodoviário: cavalo mecânico 6x2 e 6x4, carreta porta-contêiner, bitrem graneleiro, carreta sider,
truck, VUC, veículo leve, ônibus de pessoal.
Portuário: reach stacker, empilhadeira de contêiner vazio, empilhadeira 2,5 t/7 t, terminal tractor,
RTG, MHC (guindaste móvel), portêiner, spreader, gerador, compressor, rebocador, balsa.

## Comportamentos realistas

- Sazonalidade: pico portuário em mar–jun (safra) e set–nov; vale em dez–jan
- Preventiva 60% / corretiva 35% / outras 5%; preventiva segue plano por km ou horímetro
- Bens mais antigos: mais corretiva, mais custo de material e de material substituído
- Inflação: preços sobem ~5% a.a. (diesel com volatilidade própria)
- Crescimento: volume de operação cresce ~8% a.a.
