import customtkinter as ctk
from tkinter import messagebox
from database.banco import cadastrar_produto, buscar_produto_por_id, atualizar_produto
from telas.tema import *

def abrir_tela_cadastro(janela_pai, produto_id=None):
    tela = ctk.CTkToplevel(janela_pai)
    tela.title("Cadastro de Produto")
    tela.geometry("620x560")
    tela.configure(fg_color=FUNDO)
    tela.grab_set()

    editando = produto_id is not None
    produto = buscar_produto_por_id(produto_id) if editando else None

    ctk.CTkLabel(
        tela,
        text="🖥 EDITAR PRODUTO" if editando else "🖥 CADASTRAR PRODUTO",
        fg_color=VERDE,
        text_color="white",
        font=("Arial", 24, "bold"),
        height=70
    ).pack(fill="x")

    card = ctk.CTkFrame(tela, fg_color="white", corner_radius=14)
    card.pack(padx=35, pady=30, fill="both", expand=True)

    def campo(nome, placeholder):
        ctk.CTkLabel(card, text=nome, text_color=TEXTO, font=("Arial", 14, "bold")).pack(anchor="w", padx=35, pady=(14, 4))
        entrada = ctk.CTkEntry(card, placeholder_text=placeholder, height=42, font=("Arial", 14))
        entrada.pack(fill="x", padx=35)
        return entrada

    entrada_nome = campo("Nome", "Ex: Mouse Gamer")
    entrada_categoria = campo("Categoria", "Ex: Periféricos")
    entrada_preco = campo("Preço", "Ex: 89.90")
    entrada_estoque = campo("Estoque", "Ex: 15")
    entrada_imagem = campo("Imagem", "Ex: mouse.png")

    if produto:
        entrada_nome.insert(0, produto[1])
        entrada_categoria.insert(0, produto[2])
        entrada_preco.insert(0, str(produto[3]))
        entrada_estoque.insert(0, str(produto[4]))
        entrada_imagem.insert(0, produto[5])

    def salvar():
        try:
            nome = entrada_nome.get().strip()
            categoria = entrada_categoria.get().strip()
            preco = float(entrada_preco.get().replace(",", "."))
            estoque = int(entrada_estoque.get())
            imagem = entrada_imagem.get().strip() or "logo.png"

            if not nome or not categoria:
                messagebox.showwarning("Atenção", "Preencha nome e categoria.")
                return

            if preco < 0 or estoque < 0:
                messagebox.showwarning("Atenção", "Preço e estoque não podem ser negativos.")
                return

            if editando:
                atualizar_produto(produto_id, nome, categoria, preco, estoque, imagem)
                messagebox.showinfo("Sucesso", "Produto atualizado com sucesso!")
            else:
                cadastrar_produto(nome, categoria, preco, estoque, imagem)
                messagebox.showinfo("Sucesso", "Produto cadastrado com sucesso!")

            tela.destroy()

        except ValueError:
            messagebox.showerror("Erro", "Digite preço e estoque válidos.")
        except Exception as erro:
            messagebox.showerror("Erro", f"Ocorreu um erro: {erro}")

    botoes = ctk.CTkFrame(card, fg_color="white")
    botoes.pack(pady=25)

    ctk.CTkButton(botoes, text="💾 SALVAR", fg_color=VERDE, width=150, height=48, command=salvar).grid(row=0, column=0, padx=8)
    ctk.CTkButton(botoes, text="⬅ VOLTAR", fg_color=VERMELHO, width=150, height=48, command=tela.destroy).grid(row=0, column=1, padx=8)
