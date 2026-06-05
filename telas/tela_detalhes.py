import customtkinter as ctk
from tkinter import messagebox
from database.banco import buscar_produto_por_id
from telas.tema import *
from telas.componentes import carregar_imagem, formatar_moeda

def abrir_tela_detalhes(janela_pai, produto_id):
    produto = buscar_produto_por_id(produto_id)
    if not produto:
        messagebox.showerror("Erro", "Produto não encontrado.")
        return

    tela = ctk.CTkToplevel(janela_pai)
    tela.title("Detalhes do Produto")
    tela.geometry("560x500")
    tela.configure(fg_color=FUNDO)
    tela.grab_set()

    id_produto, nome, categoria, preco, estoque, imagem = produto

    ctk.CTkLabel(
        tela,
        text="👁 DETALHES DO PRODUTO",
        fg_color=ROXO,
        text_color="white",
        font=("Arial", 24, "bold"),
        height=70
    ).pack(fill="x")

    card = ctk.CTkFrame(tela, fg_color="white", corner_radius=14)
    card.pack(padx=35, pady=30, fill="both", expand=True)

    img = carregar_imagem(imagem, (180, 120))
    ctk.CTkLabel(card, image=img, text="").pack(pady=15)

    dados = [
        f"ID: {id_produto}",
        f"Produto: {nome}",
        f"Categoria: {categoria}",
        f"Preço: {formatar_moeda(preco)}",
        f"Estoque: {estoque}",
        f"Status: {'Estoque baixo' if estoque <= 5 else 'Disponível'}"
    ]

    for dado in dados:
        ctk.CTkLabel(card, text=dado, text_color=TEXTO, font=("Arial", 15, "bold")).pack(pady=3)

    ctk.CTkButton(card, text="⬅ VOLTAR", fg_color=VERMELHO, width=160, height=45, command=tela.destroy).pack(pady=20)
