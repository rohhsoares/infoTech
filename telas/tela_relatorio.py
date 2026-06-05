import csv
from pathlib import Path
import customtkinter as ctk
from tkinter import ttk, messagebox
from database.banco import listar_produtos, listar_vendas
from telas.tema import *
from telas.componentes import formatar_moeda

def abrir_tela_relatorio(janela_pai):
    tela = ctk.CTkToplevel(janela_pai)
    tela.title("Relatório de Estoque")
    tela.geometry("980x620")
    tela.configure(fg_color=FUNDO)
    tela.grab_set()

    ctk.CTkLabel(
        tela,
        text="📊 RELATÓRIO DE ESTOQUE",
        fg_color=ROXO,
        text_color="white",
        font=("Arial", 24, "bold"),
        height=70
    ).pack(fill="x")

    area = ctk.CTkFrame(tela, fg_color=FUNDO)
    area.pack(fill="both", expand=True, padx=20, pady=20)

    colunas = ("ID", "Nome", "Categoria", "Preço", "Estoque", "Status")
    tabela = ttk.Treeview(area, columns=colunas, show="headings", height=18)

    for coluna in colunas:
        tabela.heading(coluna, text=coluna)
        tabela.column(coluna, anchor="center", width=145)

    tabela.pack(fill="both", expand=True)

    def carregar():
        for item in tabela.get_children():
            tabela.delete(item)

        for p in listar_produtos():
            status = "Baixo" if p[4] <= 5 else "OK"
            tabela.insert("", "end", values=(p[0], p[1], p[2], formatar_moeda(p[3]), p[4], status))

    def exportar_estoque():
        try:
            pasta = Path(__file__).resolve().parent.parent / "relatorios"
            pasta.mkdir(exist_ok=True)
            caminho = pasta / "relatorio_estoque.csv"

            with open(caminho, "w", newline="", encoding="utf-8") as arq:
                w = csv.writer(arq)
                w.writerow(["ID", "Nome", "Categoria", "Preço", "Estoque", "Status"])
                for p in listar_produtos():
                    status = "Baixo" if p[4] <= 5 else "OK"
                    w.writerow([p[0], p[1], p[2], p[3], p[4], status])

            messagebox.showinfo("Sucesso", f"Relatório salvo em:\n{caminho}")
        except Exception as erro:
            messagebox.showerror("Erro", f"Erro ao exportar: {erro}")

    def exportar_vendas():
        try:
            pasta = Path(__file__).resolve().parent.parent / "relatorios"
            pasta.mkdir(exist_ok=True)
            caminho = pasta / "relatorio_vendas.csv"

            with open(caminho, "w", newline="", encoding="utf-8") as arq:
                w = csv.writer(arq)
                w.writerow(["ID", "Produto", "Quantidade", "Valor Total", "Data"])
                for v in listar_vendas():
                    w.writerow(v)

            messagebox.showinfo("Sucesso", f"Vendas salvas em:\n{caminho}")
        except Exception as erro:
            messagebox.showerror("Erro", f"Erro ao exportar: {erro}")

    botoes = ctk.CTkFrame(area, fg_color=FUNDO)
    botoes.pack(pady=14)

    ctk.CTkButton(botoes, text="📁 EXPORTAR ESTOQUE", fg_color=AZUL, width=190, height=45, command=exportar_estoque).grid(row=0, column=0, padx=8)
    ctk.CTkButton(botoes, text="📁 EXPORTAR VENDAS", fg_color=VERDE, width=190, height=45, command=exportar_vendas).grid(row=0, column=1, padx=8)
    ctk.CTkButton(botoes, text="⬅ VOLTAR", fg_color=VERMELHO, width=150, height=45, command=tela.destroy).grid(row=0, column=2, padx=8)

    carregar()
