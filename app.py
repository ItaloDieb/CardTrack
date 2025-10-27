import streamlit as st
import sqlite3
import hashlib

# ==============================
# Funções auxiliares
# ==============================

def criar_tabela_usuario():
    conn = sqlite3.connect('usuarios.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    senha TEXT NOT NULL
                )''')
    conn.commit()
    conn.close()

def adicionar_usuario(nome, email, senha):
    conn = sqlite3.connect('usuarios.db')
    c = conn.cursor()
    c.execute("INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)", (nome, email, senha))
    conn.commit()
    conn.close()

def verificar_usuario(email, senha):
    conn = sqlite3.connect('usuarios.db')
    c = conn.cursor()
    c.execute("SELECT * FROM usuarios WHERE email = ? AND senha = ?", (email, senha))
    dados = c.fetchone()
    conn.close()
    return dados

def hash_senha(senha):
    return hashlib.sha256(senha.encode()).hexdigest()

# ==============================
# Interface Principal
# ==============================

st.set_page_config(page_title="CardTrack - Login", page_icon="💳")

st.markdown("<h1 style='text-align: center; color: #1A73E8;'>CardTrack - Sistema de Login</h1>", unsafe_allow_html=True)

menu = ["Login", "Cadastro"]
escolha = st.sidebar.selectbox("Navegação", menu)

criar_tabela_usuario()

# ==============================
# Tela de Login
# ==============================
if escolha == "Login":
    st.subheader("Acesse sua conta")

    email = st.text_input("E-mail")
    senha = st.text_input("Senha", type="password")

    if st.button("Entrar"):
        senha_hash = hash_senha(senha)
        usuario = verificar_usuario(email, senha_hash)
        if usuario:
            st.session_state['usuario'] = usuario[1]  # Nome do usuário
            st.success(f"Bem-vindo, {usuario[1]}!")
            st.switch_page("pages/dashboard.py")  # Redireciona para o dashboard
        else:
            st.error("E-mail ou senha incorretos.") 

# ==============================
# Tela de Cadastro
# ==============================
elif escolha == "Cadastro":
    st.subheader("Crie sua conta")

    nome = st.text_input("Nome completo")
    email = st.text_input("E-mail")
    senha = st.text_input("Senha", type="password")
    confirmar = st.text_input("Confirme a senha", type="password")

    if st.button("Cadastrar"):
        if senha != confirmar:
            st.warning("As senhas não coincidem.")
        elif not nome or not email or not senha:
            st.warning("Por favor, preencha todos os campos.")
        else:
            try:
                senha_hash = hash_senha(senha)
                adicionar_usuario(nome, email, senha_hash)
                st.success("Cadastro realizado com sucesso! Faça login para continuar.")
            except sqlite3.IntegrityError:
                st.error("E-mail já cadastrado. Tente outro.")