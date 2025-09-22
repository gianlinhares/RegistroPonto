from datetime import datetime
from classes.RegistroDePonto import RegistroDePonto

class Funcionario:
    def __init__(self, id_funcionario, nome):
        self.id_funcionario = id_funcionario
        self.nome = nome
        self.registros = []

    def bater_ponto(self, tipo, data_hora=None):
        registro = RegistroDePonto(self.id_funcionario, tipo, data_hora)
        self.registros.append(registro)
        return registro

    def to_dict(self):
        return {
            "id_funcionario": self.id_funcionario,
            "nome": self.nome,
            "registros": [r.to_dict() for r in self.registros]
        }

    @staticmethod
    def from_dict(data):
        f = Funcionario(data["id_funcionario"], data["nome"])
        f.registros = [RegistroDePonto.from_dict(r) for r in data["registros"]]
        return f