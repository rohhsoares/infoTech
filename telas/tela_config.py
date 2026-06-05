import customtkinter as ctk
from tkinter import messagebox
from config.configuracoes import carregar_config, salvar_config
from telas.tema import *

def abrir_tela_configuracoes(janela_pai):
    tela = ctk.CTkToplevel(janela_pai)
    tela.title("Configurações")
    tela.geometry("520x390")
    tela.configure(fg_color=FUNDO)
    tela.grab_set()

    ctk.CTkLabel(
        tela,
        text="⚙ CONFIGURAÇÕES",
        fg_color=CIANO,
        text_color="white",
        font=("Arial", 24, "bold"),
        height=70
    ).pack(fill="x")

    card = ctk.CTkFrame(tela, fg_color="white", corner_radius=14)
    card.pack(padx=35, pady=35, fill="both", expand=True)

    config = carregar_config()
    tema_var = ctk.StringVar(value=config.get("tema", "light"))

    ctk.CTkLabel(card, text="Tema salvo em arquivo JSON:", text_color=TEXTO, font=("Arial", 16, "bold")).pack(pady=18)

    ctk.CTkRadioButton(card, text="Modo Claro", variable=tema_var, value="light").pack(pady=8)
    ctk.CTkRadioButton(card, text="Modo Escuro", variable=tema_var, value="dark").pack(pady=8)

    def salvar():
        try:
            salvar_config({"tema": tema_var.get()})
            ctk.set_appearance_mode(tema_var.get())
            messagebox.showinfo("Sucesso", "Configuração salva com sucesso!")
        except Exception as erro:
            messagebox.showerror("Erro", f"Erro ao salvar: {erro}")

    ctk.CTkButton(card, text="💾 SALVAR", fg_color=VERDE, width=160, height=45, command=salvar).pack(pady=14)
    ctk.CTkButton(card, text="⬅ VOLTAR", fg_color=VERMELHO, width=160, height=45, command=tela.destroy).pack()
