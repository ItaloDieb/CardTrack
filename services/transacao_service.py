from models.transacao import Transacao
from services.db_service import DatabaseService

class TransacaoService:
    def __init__(self):
        self.db = DatabaseService()

    def criar_transacao(self, tipo, valor, descricao, data):
        query = "INSERT INTO transacoes (tipo, valor, descricao, data) VALUES (?, ?, ?, ?)"
        self.db.executar(query, (tipo, valor, descricao, data))

    def listar_transacoes(self):
        query = "SELECT id, tipo, valor, descricao, data FROM transacoes ORDER BY id DESC"
        rows = self.db.buscar(query)
        return [Transacao(*row) for row in rows]

    def atualizar_transacao(self, id, tipo, valor, descricao, data):
        query = "UPDATE transacoes SET tipo=?, valor=?, descricao=?, data=? WHERE id=?"
        self.db.executar(query, (tipo, valor, descricao, data, id))

    def deletar_transacao(self, id):
        query = "DELETE FROM transacoes WHERE id=?"
        self.db.executar(query, (id,))
