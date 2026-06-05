import customtkinter as ctk
from tkinter import ttk, messagebox
from database.banco import listar_produtos, excluir_produto
from telas.tema import *
from telas.componentes import formatar_moeda
from telas.tela_cadastro import abrir_tela_cadastro
from telas.tela_detalhes import abrir_tela_detalhes

def abrir_tela_consulta(janela_pai):
    tela = ctk.CTkToplevel(janela_pai)
    tela.title("Consultar Produtos")
    tela.geometry("980x620")
    tela.configure(fg_color=FUNDO)
    tela.grab_set()

    ctk.CTkLabel(
        tela,
        text="📋 CONSULTAR PRODUTOS",
        fg_color=LARANJA,
        text_color="white",
        font=("Arial", 24, "bold"),
        height=70
    ).pack(fill="x")

    area = ctk.CTkFrame(tela, fg_color=FUNDO)
    area.pack(fill="both", expand=True, padx=20, pady=20)

    pesquisa = ctk.CTkEntry(area, placeholder_text="Pesquisar por ID ou nome...", height=45, font=("Arial", 14))
    pesquisa.pack(fill="x", pady=(0, 12))

    colunas = ("ID", "Nome", "Categoria", "Preço", "Estoque")
    tabela = ttk.Treeview(area, columns=colunas, show="headings", height=18)

    for coluna in colunas:
        tabela.heading(coluna, text=coluna)
        tabela.column(coluna, anchor="center", width=160)

    tabela.pack(fill="both", expand=True)

    def carregar():
        for item in tabela.get_children():
            tabela.delete(item)

        for produto in listar_produtos(pesquisa.get().strip()):
            tabela.insert("", "end", values=(produto[0], produto[1], produto[2], formatar_moeda(produto[3]), produto[4]))

    def selecionado():
        item = tabela.focus()
        if not item:
            messagebox.showwarning("Atenção", "Selecione um produto.")
            return None
        return tabela.item(item)["values"][0]

    def editar():
        produto_id = selecionado()
        if produto_id:
            abrir_tela_cadastro(tela, produto_id)
            tela.after(500, carregar)

    def detalhes():
        produto_id = selecionado()
        if produto_id:
            abrir_tela_detalhes(tela, produto_id)

    def excluir():
        produto_id = selecionado()
        if produto_id and messagebox.askyesno("Confirmar", "Deseja excluir este produto?"):
            excluir_produto(produto_id)
            carregar()
            messagebox.showinfo("Sucesso", "Produto excluído.")

    pesquisa.bind("<KeyRelease>", lambda e: carregar())

    botoes = ctk.CTkFrame(area, fg_color=FUNDO)
    botoes.pack(pady=14)

    ctk.CTkButton(botoes, text="👁 DETALHES", fg_color=ROXO, width=140, height=45, command=detalhes).grid(row=0, column=0, padx=7)
    ctk.CTkButton(botoes, text="✏ EDITAR", fg_color=LARANJA, width=140, height=45, command=editar).grid(row=0, column=1, padx=7)
    ctk.CTkButton(botoes, text="🗑 EXCLUIR", fg_color=VERMELHO, width=140, height=45, command=excluir).grid(row=0, column=2, padx=7)
    ctk.CTkButton(botoes, text="🔄 ATUALIZAR", fg_color=AZUL, width=140, height=45, command=carregar).grid(row=0, column=3, padx=7)
    ctk.CTkButton(botoes, text="⬅ VOLTAR", fg_color=AZUL_ESCURO, width=140, height=45, command=tela.destroy).grid(row=0, column=4, padx=7)

    carregar()
