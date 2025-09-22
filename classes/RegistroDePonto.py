from datetime import datetime

class RegistroDePonto:
    def __init__(self, id_funcionario, tipo, data_hora=None):
        self.id_funcionario = id_funcionario
        self.tipo = tipo
        self.data_hora = data_hora or datetime.now()

    def to_dict(self):
        return {
            "id_funcionario": self.id_funcionario,
            "tipo": self.tipo,
            "data_hora": self.data_hora.isoformat()
        }

    @staticmethod
    def from_dict(data):
        data_hora = datetime.fromisoformat(data["data_hora"])
        return RegistroDePonto(data["id_funcionario"], data["tipo"], data_hora)

    def __str__(self):
        return f"{self.data_hora.strftime('%d/%m/%Y %H:%M:%S')} - {self.tipo.upper()}"