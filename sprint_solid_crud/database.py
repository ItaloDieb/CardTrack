import sqlite3
import pandas as pd
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

def executar_query(query, params=()):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    conn.close()

def ler_tabela(nome_tabela):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(f"SELECT * FROM {nome_tabela}", conn)
    conn.close()
    return df

# CRUD Cartões
def atualizar_cartao(id_cartao, ds_cartao, dt_validade):
    query = "UPDATE cartoes SET DS_CARTAO = ?, DT_VALIDADE = ? WHERE ID_CARTAO = ?"
    executar_query(query, (ds_cartao, dt_validade, id_cartao))

def excluir_cartao(id_cartao):
    query = "DELETE FROM cartoes WHERE ID_CARTAO = ?"
    executar_query(query, (id_cartao,))

# CRUD Compras
def atualizar_compra(id_compra, ds_status, dt_compra):
    query = "UPDATE compras SET DS_STATUS = ?, DT_COMPRA = ? WHERE rowid = ?"
    executar_query(query, (ds_status, dt_compra, id_compra))

def excluir_compra(id_compra):
    query = "DELETE FROM compras WHERE rowid = ?"
    executar_query(query, (id_compra,))