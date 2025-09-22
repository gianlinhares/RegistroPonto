from datetime import datetime
import tkinter as tk
from tkinter import messagebox, simpledialog, filedialog
from classes.GerenciadorDePonto import GerenciadorDePonto

class App:
    def __init__(self, root):
        self.sistema = GerenciadorDePonto()
        self.root = root
        self.root.title("Sistema de Registro de Ponto")

        tk.Button(root, text="Cadastrar Funcionário", width=30, command=self.cadastrar_funcionario).pack(pady=5)
        tk.Button(root, text="Bater Ponto (Agora)", width=30, command=self.bater_ponto_agora).pack(pady=5)
        tk.Button(root, text="Bater Ponto (Data Manual)", width=30, command=self.bater_ponto_manual).pack(pady=5)
        tk.Button(root, text="Listar Registros", width=30, command=self.listar_registros).pack(pady=5)
        tk.Button(root, text="Exportar para CSV", width=30, command=self.exportar_csv).pack(pady=5)
        tk.Button(root, text="Sair", width=30, command=root.quit).pack(pady=5)

    def cadastrar_funcionario(self):
        id_func = simpledialog.askstring("Cadastro", "Digite o ID do funcionário:")
        nome = simpledialog.askstring("Cadastro", "Digite o nome do funcionário:")
        if id_func and nome:
            self.sistema.adicionar_funcionario(id_func, nome)
            messagebox.showinfo("Sucesso", f"Funcionário {nome} cadastrado!")

    def bater_ponto_agora(self):
        id_func = simpledialog.askstring("Ponto", "Digite o ID do funcionário:")
        tipo = simpledialog.askstring("Ponto", "Tipo (entrada/saida):")
        try:
            registro = self.sistema.registrar_ponto(id_func, tipo.lower())
            messagebox.showinfo("Registrado", f"Ponto registrado: {registro}")
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    def bater_ponto_manual(self):
        id_func = simpledialog.askstring("Ponto", "Digite o ID do funcionário:")
        tipo = simpledialog.askstring("Ponto", "Tipo (entrada/saida):")
        data_str = simpledialog.askstring("Ponto", "Data e hora (dd/mm/aaaa HH:MM):")
        try:
            data_manual = datetime.strptime(data_str, "%d/%m/%Y %H:%M")
            registro = self.sistema.registrar_ponto(id_func, tipo.lower(), data_manual)
            messagebox.showinfo("Registrado", f"Ponto registrado manualmente: {registro}")
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    def listar_registros(self):
        id_func = simpledialog.askstring("Consulta", "Digite o ID do funcionário:")
        func = self.sistema.obter_funcionario(id_func)
        if func:
            registros = "\n".join(str(r) for r in func.registros)
            if registros:
                messagebox.showinfo(f"Registros de {func.nome}", registros)
            else:
                messagebox.showinfo("Registros", "Nenhum registro encontrado.")
        else:
            messagebox.showerror("Erro", "Funcionário não encontrado.")

    def exportar_csv(self):
        arquivo = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")])
        if arquivo:
            self.sistema.exportar_csv(arquivo)
            messagebox.showinfo("Exportação", f"Registros exportados para {arquivo}")