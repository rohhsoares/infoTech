from pathlib import Path
import customtkinter as ctk
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"

def carregar_imagem(nome, tamanho):
    caminho = ASSETS_DIR / nome
    if caminho.exists():
        img = Image.open(caminho)
        return ctk.CTkImage(light_image=img, dark_image=img, size=tamanho)
    return None

def formatar_moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
