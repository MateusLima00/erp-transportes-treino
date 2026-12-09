"""App Streamlit que reúne os painéis de todos os setores.

Ponto de partida para os meus painéis — construídos à mão, para praticar Python.
"""
import streamlit as st

st.set_page_config(page_title="NovaRota — Painéis", layout="wide")
st.title("NovaRota Transportes e Terminais — Painéis de análise")
st.caption("Dados 100% fictícios — projeto de estudo")

SETORES = [
    "Manutenção", "Abastecimento", "Almoxarifado", "Compras",
    "Operação rodoviária", "Operação portuária", "Faturamento",
    "Financeiro", "Contabilidade", "RH e ponto",
]
setor = st.sidebar.radio("Setor", SETORES)
st.info(f"Painel de {setor}: em construção.")
