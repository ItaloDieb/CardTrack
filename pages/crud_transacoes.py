# pages/crud_transacoes.py
import streamlit as st
from services.transacao_service import TransacaoService

st.set_page_config(page_title="CRUD de Transações", layout="centered")
st.title("💳 Gerenciamento de Transações")

transacao_service = TransacaoService()

st.subheader("Adicionar nova transação")
with st.form("nova_transacao"):
    tipo = st.selectbox("Tipo", ["Entrada", "Saída"])
    valor = st.number_input("Valor", min_value=0.0, step=0.01)
    descricao = st.text_input("Descrição")
    data = st.date_input("Data")
    submit = st.form_submit_button("Salvar")

    if submit:
        transacao_service.criar_transacao(tipo, valor, descricao, str(data))
        st.success("✅ Transação cadastrada com sucesso!")

st.divider()

st.subheader("📋 Lista de transações")
transacoes = transacao_service.listar_transacoes()

if not transacoes:
    st.info("Nenhuma transação cadastrada.")
else:
    for t in transacoes:
        with st.expander(f"{t.tipo} - R$ {t.valor:.2f} em {t.data}"):
            nova_desc = st.text_input(f"Descrição (id {t.id})", t.descricao, key=f"desc_{t.id}")
            novo_valor = st.number_input(f"Valor (id {t.id})", value=t.valor, step=0.01, key=f"valor_{t.id}")
            novo_tipo = st.selectbox(f"Tipo (id {t.id})", ["Entrada", "Saída"], index=0 if t.tipo == "Entrada" else 1, key=f"tipo_{t.id}")
            nova_data = st.date_input(f"Data (id {t.id})", key=f"data_{t.id}")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("💾 Atualizar", key=f"update_{t.id}"):
                    transacao_service.atualizar_transacao(t.id, novo_tipo, novo_valor, nova_desc, str(nova_data))
                    st.success("Transação atualizada com sucesso!")
                    st.rerun()
            with col2:
                if st.button("🗑 Excluir", key=f"delete_{t.id}"):
                    transacao_service.deletar_transacao(t.id)
                    st.warning("Transação excluída!")
                    st.rerun()
