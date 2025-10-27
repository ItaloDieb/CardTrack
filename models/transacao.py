class Transacao:
    def __init__(self, id=None, tipo=None, valor=0.0, descricao="", data=None):
        self.id = id
        self.tipo = tipo
        self.valor = valor
        self.descricao = descricao
        self.data = data
