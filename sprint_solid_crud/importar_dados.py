# sprint_solid_crud/importar_dados.py
import pandas as pd
import sqlite3
import os
import sys

def try_read_csv(path):
    """Tenta ler CSV tentando ; primeiro e depois ,; retorna DataFrame."""
    try:
        df = pd.read_csv(path, sep=';', engine='python')
        # heurística: se só tiver 1 coluna, provavelmente separador errado -> tentar ,
        if df.shape[1] == 1:
            df = pd.read_csv(path, sep=',', engine='python')
        return df
    except Exception as e1:
        try:
            df = pd.read_csv(path, sep=',', engine='python')
            return df
        except Exception as e2:
            raise Exception(f"Falha ao ler CSV '{path}':\n  tentativa1: {e1}\n  tentativa2: {e2}")

def importar_csv(conn, filename, table_name):
    caminho = os.path.join(DATA_DIR, filename)
    if not os.path.exists(caminho):
        print(f"[ERRO] Arquivo não encontrado: {caminho}")
        return False
    print(f"Lendo CSV: {caminho} ...")
    df = try_read_csv(caminho)
    # Normaliza nomes de colunas (remove espaços extremos)
    df.columns = [c.strip() for c in df.columns]
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    print(f"  -> Gravado em tabela '{table_name}' ({len(df)} registros).")
    return True

def importar_xlsx(conn, filename, table_name):
    caminho = os.path.join(DATA_DIR, filename)
    if not os.path.exists(caminho):
        print(f"[ERRO] Arquivo não encontrado: {caminho}")
        return False
    print(f"Lendo XLSX: {caminho} ...")
    df = pd.read_excel(caminho)
    df.columns = [c.strip() for c in df.columns]
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    print(f"  -> Gravado em tabela '{table_name}' ({len(df)} registros).")
    return True

if __name__ == "__main__":
    # Caminho da pasta onde o script está
    SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = os.path.join(SCRIPT_DIR, "data")
    DB_PATH = os.path.join(SCRIPT_DIR, "users.db")

    print("SCRIPT_DIR:", SCRIPT_DIR)
    print("DATA_DIR:", DATA_DIR)
    print("DB_PATH:", DB_PATH)
    print()

    # Verifica existência da pasta data
    if not os.path.isdir(DATA_DIR):
        print(f"[ERRO] Pasta de dados não encontrada: {DATA_DIR}")
        print("Crie a pasta 'data' dentro de sprint_solid_crud e coloque os arquivos lá.")
        sys.exit(1)

    # Conecta ao banco (irá criar users.db no mesmo diretório do script)
    conn = sqlite3.connect(DB_PATH)

    # Importar arquivos conforme existência
    importar_csv(conn, "T_CARTAO.csv", "cartoes")
    importar_csv(conn, "T_COMPRA.csv", "compras")
    importar_csv(conn, "T_CANAL_DESBLOQUEIO.csv", "canal_desbloqueio")
    importar_xlsx(conn, "T_DESBLOQUEIO.xlsx", "desbloqueio")
    importar_xlsx(conn, "T_MODAIS.xlsx", "modais")

    # Mostra as tabelas criadas e contagens
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tabelas = [r[0] for r in cursor.fetchall()]
    print("\nTabelas no banco:", tabelas)

    for t in tabelas:
        try:
            cursor.execute(f"SELECT COUNT(*) FROM {t}")
            cnt = cursor.fetchone()[0]
            print(f"  - {t}: {cnt} registros")
        except Exception as e:
            print(f"  - {t}: erro ao contar ({e})")

    conn.commit()
    conn.close()
    print("\n✅ Importação concluída.")