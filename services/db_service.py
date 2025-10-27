import sqlite3

class DatabaseService:
    def __init__(self, db_name="users.db"):
        self.db_name = db_name
        self._criar_tabela_transacoes()

    def _criar_tabela_transacoes(self):
        query = """
        CREATE TABLE IF NOT EXISTS transacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT NOT NULL,
            valor REAL NOT NULL,
            descricao TEXT,
            data TEXT NOT NULL
        );
        """
        with sqlite3.connect(self.db_name) as conn:
            conn.execute(query)
            conn.commit()

    def executar(self, query, params=()):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()

    def buscar(self, query, params=()):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            return cursor.fetchall()
