import streamlit as st
import pandas as pd
from database import (
    ler_tabela,
    atualizar_cartao,
    excluir_cartao,
    atualizar_compra,
    excluir_compra
)

st.set_page_config(page_title="Sprint SOLID - CRUD de Cartões e Compras", layout="wide")
st.title("💳 Sistema de Gerenciamento de Cartões e Compras")

menu = st.sidebar.radio("Menu", ["Cartões", "Compras"])

# ==========================
# CRUD CARTÕES
# ==========================
if menu == "Cartões":
    st.header("🧾 Gerenciar Cartões")

    df = ler_tabela("cartoes")
    st.dataframe(df)

    st.subheader("✏️ Editar Cartão")
    id_cartao = st.number_input("ID do Cartão", min_value=1, step=1)
    ds_cartao = st.text_input("Descrição do Cartão (DS_CARTAO)")
    dt_validade = st.text_input("Data de Validade (AAAA-MM-DD)")

    if st.button("Salvar Alterações"):
        atualizar_cartao(id_cartao, ds_cartao, dt_validade)
        st.success("Cartão atualizado com sucesso!")

    st.subheader("🗑️ Excluir Cartão")
    id_del = st.number_input("ID do Cartão para excluir", min_value=1, step=1)
    if st.button("Excluir"):
        excluir_cartao(id_del)
        st.warning("Cartão excluído com sucesso!")

# ==========================
# CRUD COMPRAS
# ==========================
elif menu == "Compras":
    st.header("🛍️ Gerenciar Compras")

    df = ler_tabela("compras")
    st.dataframe(df)

    st.subheader("✏️ Editar Compra")
    id_compra = st.number_input("ID interno da compra (rowid)", min_value=1, step=1)
    ds_status = st.text_input("Status da Compra (DS_STATUS)")
    dt_compra = st.text_input("Data da Compra (AAAA-MM-DD)")

    if st.button("Salvar Alterações"):
        atualizar_compra(id_compra, ds_status, dt_compra)
        st.success("Compra atualizada com sucesso!")

    st.subheader("🗑️ Excluir Compra")
    id_del_compra = st.number_input("ID interno da compra para excluir", min_value=1, step=1, key="delcompra")
    if st.button("Excluir Compra"):
        excluir_compra(id_del_compra)
        st.warning("Compra excluída com sucesso!")