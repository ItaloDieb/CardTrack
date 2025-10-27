import streamlit as st

st.set_page_config(page_title="Dashboard - CardTrack", page_icon="📊")

if 'usuario' not in st.session_state:
    st.warning("Por favor, faça login primeiro.")
    st.stop()

st.markdown(f"<h2 style='color:#1A73E8;'>Bem-vindo ao Dashboard, {st.session_state['usuario']}!</h2>", unsafe_allow_html=True)
st.info("Aqui você verá seus indicadores e análises com IA futuramente.")

if st.button("Logout"):
    del st.session_state['usuario']
    st.success("Logout realizado com sucesso!")
    st.switch_page("app.py")