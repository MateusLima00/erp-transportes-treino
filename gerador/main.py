"""Orquestra a geração de dados de todos os setores (implementado na Fase 0)."""
import argparse

# Ordem de dependência entre os setores
ORDEM = [
    "00_comum",
    "01_manutencao",
    "03_almoxarifado",
    "04_compras",
    "02_abastecimento",
    "05_operacao_rodoviaria",
    "06_operacao_portuaria",
    "07_faturamento",
    "08_financeiro",
    "10_rh_ponto",
    "09_contabilidade",
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Gera a base de treinamento")
    parser.add_argument("--escala", type=float, default=0.01, help="1.0 = volume completo")
    parser.add_argument("--setores", nargs="*", default=ORDEM)
    args = parser.parse_args()
    # TODO (Fase 0): importar setores/<setor>/seed/gerar.py e chamar gerar(engine, escala)
    print(f"Escala {args.escala} | setores: {', '.join(args.setores)}")


if __name__ == "__main__":
    main()
