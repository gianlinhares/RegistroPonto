import json
import csv
from datetime import datetime
from classes.Funcionario import Funcionario

class GerenciadorDePonto:
    def __init__(self, arquivo="registros.json"):
        self.arquivo = arquivo
        self.funcionarios = {}
        self.carregar_dados()

    def adicionar_funcionario(self, id_funcionario, nome):
        if id_funcionario not in self.funcionarios:
            self.funcionarios[id_funcionario] = Funcionario(id_funcionario, nome)
            self.salvar_dados()

    def obter_funcionario(self, id_funcionario):
        return self.funcionarios.get(id_funcionario)

    def registrar_ponto(self, id_funcionario, tipo, data_hora=None):
        funcionario = self.obter_funcionario(id_funcionario)
        if funcionario:
            registro = funcionario.bater_ponto(tipo, data_hora)
            self.salvar_dados()
            return registro
        else:
            raise ValueError("Funcionário não encontrado")

    def salvar_dados(self):
        dados = {fid: f.to_dict() for fid, f in self.funcionarios.items()}
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)

    def carregar_dados(self):
        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                dados = json.load(f)
                self.funcionarios = {
                    fid: Funcionario.from_dict(fd) for fid, fd in dados.items()
                }
        except FileNotFoundError:
            self.funcionarios = {}

    def exportar_csv(self, arquivo_csv="registros.csv"):
        with open(arquivo_csv, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["ID Funcionario", "Nome", "Tipo", "DataHora"])
            for f in self.funcionarios.values():
                for r in f.registros:
                    writer.writerow([
                        f.id_funcionario,
                        f.nome,
                        r.tipo,
                        r.data_hora.strftime("%d/%m/%Y %H:%M:%S")
                    ])