import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime
import csv
from pathlib import Path

from database.banco import criar_tabelas, inserir_produtos_exemplo, listar_produtos, registrar_venda
from telas.tema import *
from telas.componentes import carregar_imagem, formatar_moeda
from telas.tela_cadastro import abrir_tela_cadastro
from telas.tela_consulta import abrir_tela_consulta
from telas.tela_relatorio import abrir_tela_relatorio
from telas.tela_config import abrir_tela_configuracoes

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class InfoTechPDV(ctk.CTk):
    def __init__(self):
        super().__init__()

        criar_tabelas()
        inserir_produtos_exemplo()

        self.title("InfoTech PDV - Sistema de Estoque e Vendas")
        self.geometry("1360x760")
        self.minsize(1200, 700)
        self.configure(fg_color="#F4F7FB")

        self.carrinho = []

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=0)
        self.grid_rowconfigure(1, weight=1)

        self.criar_topo()
        self.criar_menu()
        self.criar_area_produtos()
        self.criar_carrinho()
        self.criar_rodape()

        self.carregar_produtos()
        self.atualizar_relogio()

    def criar_topo(self):
        self.topo = ctk.CTkFrame(
            self,
            height=115,
            fg_color="#061A35",
            corner_radius=0
        )
        self.topo.grid(row=0, column=0, columnspan=3, sticky="nsew")
        self.topo.grid_columnconfigure(2, weight=1)

        logo_img = carregar_imagem("logo.png", (95, 72))

        self.logo = ctk.CTkLabel(
            self.topo,
            image=logo_img,
            text=""
        )
        self.logo.grid(row=0, column=0, padx=(28, 14), pady=18, sticky="w")

        bloco_titulo = ctk.CTkFrame(self.topo, fg_color="transparent")
        bloco_titulo.grid(row=0, column=1, sticky="w")

        ctk.CTkLabel(
            bloco_titulo,
            text="InfoTech PDV",
            font=("Arial", 34, "bold"),
            text_color="white"
        ).pack(anchor="w")

        ctk.CTkLabel(
            bloco_titulo,
            text="SISTEMA DE ESTOQUE E VENDAS",
            font=("Arial", 13, "bold"),
            text_color="#9CCBFF"
        ).pack(anchor="w", pady=(2, 0))

        self.info_topo = ctk.CTkLabel(
            self.topo,
            text="",
            font=("Arial", 15, "bold"),
            text_color="white"
        )
        self.info_topo.grid(row=0, column=2, padx=30, pady=20, sticky="e")

    def atualizar_relogio(self):
        agora = datetime.now()
        texto = (
            f"📅  {agora.strftime('%d/%m/%Y')}     "
            f"🕒  {agora.strftime('%H:%M:%S')}     "
            f"👤  Usuário: Admin"
        )
        self.info_topo.configure(text=texto)
        self.after(1000, self.atualizar_relogio)

    def criar_menu(self):
        self.menu = ctk.CTkFrame(
            self,
            width=250,
            fg_color="#061A35",
            corner_radius=0
        )
        self.menu.grid(row=1, column=0, sticky="nsew")
        self.menu.grid_propagate(False)

        botoes = [
            ("🛒", "NOVA VENDA", "#1769FF", self.focar_pesquisa),
            ("➕", "CADASTRAR\nPRODUTO", "#20C244", lambda: abrir_tela_cadastro(self)),
            ("📋", "CONSULTAR\nPRODUTOS", "#F58613", lambda: abrir_tela_consulta(self)),
            ("📊", "RELATÓRIO DE\nESTOQUE", "#7B35D8", lambda: abrir_tela_relatorio(self)),
            ("⚙", "CONFIGURAÇÕES", "#17AFC8", lambda: abrir_tela_configuracoes(self)),
            ("↪", "SAIR", "#E53333", self.destroy),
        ]

        for i, (icone, texto, cor, comando) in enumerate(botoes):
            btn = ctk.CTkButton(
                self.menu,
                text=f"{icone}   {texto}",
                command=comando,
                fg_color=cor,
                hover_color="#0B5ED7",
                corner_radius=12,
                width=220,
                height=82,
                font=("Arial", 15, "bold"),
                anchor="center"
            )
            btn.grid(row=i, column=0, padx=15, pady=(18 if i == 0 else 8, 8))

    def criar_area_produtos(self):
        self.area = ctk.CTkFrame(
            self,
            fg_color="#F4F7FB",
            corner_radius=0
        )
        self.area.grid(row=1, column=1, sticky="nsew")
        self.area.grid_columnconfigure(0, weight=1)
        self.area.grid_rowconfigure(2, weight=1)

        topo_area = ctk.CTkFrame(self.area, fg_color="transparent")
        topo_area.grid(row=0, column=0, padx=22, pady=(18, 8), sticky="ew")
        topo_area.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            topo_area,
            text="🛒  NOVA VENDA",
            font=("Arial", 25, "bold"),
            text_color="#0F172A"
        ).grid(row=0, column=0, sticky="w")

        pesquisa_frame = ctk.CTkFrame(self.area, fg_color="transparent")
        pesquisa_frame.grid(row=1, column=0, padx=22, pady=(0, 10), sticky="ew")
        pesquisa_frame.grid_columnconfigure(0, weight=1)

        self.entrada_pesquisa = ctk.CTkEntry(
            pesquisa_frame,
            placeholder_text="Pesquisar produto por nome ou código...",
            height=48,
            font=("Arial", 15),
            fg_color="white",
            border_color="#D9E2EC",
            border_width=1,
            text_color="#0F172A",
            corner_radius=8
        )
        self.entrada_pesquisa.grid(row=0, column=0, sticky="ew")
        self.entrada_pesquisa.bind("<KeyRelease>", lambda e: self.carregar_produtos())

        ctk.CTkButton(
            pesquisa_frame,
            text="🔍",
            width=58,
            height=48,
            fg_color="#1769FF",
            hover_color="#061A35",
            font=("Arial", 22, "bold"),
            corner_radius=8,
            command=self.carregar_produtos
        ).grid(row=0, column=1, padx=(8, 0))

        self.scroll_produtos = ctk.CTkScrollableFrame(
            self.area,
            fg_color="#F4F7FB",
            corner_radius=0
        )
        self.scroll_produtos.grid(row=2, column=0, padx=18, pady=5, sticky="nsew")

    def criar_card_produto(self, produto, linha, coluna):
        produto_id, nome, categoria, preco, estoque, imagem = produto

        card = ctk.CTkFrame(
            self.scroll_produtos,
            fg_color="white",
            corner_radius=12,
            border_width=1,
            border_color="#D9E2EC",
            width=170,
            height=245
        )
        card.grid(row=linha, column=coluna, padx=10, pady=10, sticky="nsew")
        card.grid_propagate(False)

        img = carregar_imagem(imagem, (125, 82))

        ctk.CTkLabel(card, image=img, text="").pack(pady=(12, 5))

        ctk.CTkLabel(
            card,
            text=nome.upper(),
            font=("Arial", 13, "bold"),
            text_color="#0F172A",
            wraplength=145
        ).pack(pady=(3, 0))

        ctk.CTkLabel(
            card,
            text=f"Código: {produto_id}",
            font=("Arial", 11),
            text_color="#475569"
        ).pack(pady=(3, 0))

        ctk.CTkLabel(
            card,
            text=formatar_moeda(preco),
            font=("Arial", 17, "bold"),
            text_color="#1769FF"
        ).pack(pady=(6, 0))

        cor_estoque = "#00A84F" if estoque > 5 else "#E53333"

        ctk.CTkLabel(
            card,
            text=f"Estoque: {estoque}",
            font=("Arial", 12, "bold"),
            text_color=cor_estoque
        ).pack(pady=(4, 8))

        ctk.CTkButton(
            card,
            text="🛒  Adicionar",
            height=32,
            fg_color="#1769FF",
            hover_color="#061A35",
            font=("Arial", 12, "bold"),
            corner_radius=7,
            command=lambda p=produto: self.adicionar_carrinho(p)
        ).pack(fill="x", padx=8, pady=(0, 8))

    def carregar_produtos(self):
        for widget in self.scroll_produtos.winfo_children():
            widget.destroy()

        filtro = self.entrada_pesquisa.get().strip()
        produtos = listar_produtos(filtro)

        colunas = 4

        for i, produto in enumerate(produtos):
            self.criar_card_produto(produto, i // colunas, i % colunas)

    def criar_carrinho(self):
        self.frame_carrinho = ctk.CTkFrame(
            self,
            width=360,
            fg_color="white",
            corner_radius=14,
            border_width=1,
            border_color="#D9E2EC"
        )
        self.frame_carrinho.grid(row=1, column=2, padx=(0, 14), pady=16, sticky="nsew")
        self.frame_carrinho.grid_propagate(False)
        self.frame_carrinho.grid_rowconfigure(1, weight=1)

        topo = ctk.CTkFrame(self.frame_carrinho, fg_color="transparent")
        topo.grid(row=0, column=0, sticky="ew", padx=18, pady=18)
        topo.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            topo,
            text="🛒  CARRINHO",
            text_color="#0F172A",
            font=("Arial", 20, "bold")
        ).grid(row=0, column=0, sticky="w")

        self.badge = ctk.CTkLabel(
            topo,
            text="0",
            fg_color="#E53333",
            text_color="white",
            corner_radius=20,
            width=40,
            height=40,
            font=("Arial", 16, "bold")
        )
        self.badge.grid(row=0, column=1, sticky="e")

        self.lista_carrinho = ctk.CTkScrollableFrame(
            self.frame_carrinho,
            fg_color="white"
        )
        self.lista_carrinho.grid(row=1, column=0, sticky="nsew", padx=12)

        self.msg_carrinho_vazio = ctk.CTkFrame(
            self.lista_carrinho,
            fg_color="#F4F7FB",
            corner_radius=16
        )
        self.msg_carrinho_vazio.pack(fill="both", expand=True, padx=8, pady=50)

        ctk.CTkLabel(
            self.msg_carrinho_vazio,
            text="🛒",
            font=("Arial", 62),
            text_color="#9CAFC9"
        ).pack(pady=(35, 8))

        ctk.CTkLabel(
            self.msg_carrinho_vazio,
            text="Nenhum item adicionado",
            font=("Arial", 15, "bold"),
            text_color="#334155"
        ).pack()

        ctk.CTkLabel(
            self.msg_carrinho_vazio,
            text="Adicione produtos ao carrinho\npara realizar a venda.",
            font=("Arial", 13),
            text_color="#64748B",
            justify="center"
        ).pack(pady=(6, 35))

        resumo = ctk.CTkFrame(
            self.frame_carrinho,
            fg_color="white",
            border_width=1,
            border_color="#D9E2EC",
            corner_radius=8
        )
        resumo.grid(row=2, column=0, sticky="ew", padx=18, pady=12)
        resumo.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            resumo,
            text="QUANTIDADE DE ITENS",
            text_color="#0F172A",
            font=("Arial", 12, "bold")
        ).grid(row=0, column=0, sticky="w", padx=12, pady=12)

        self.label_qtd = ctk.CTkLabel(
            resumo,
            text="0",
            text_color="#1769FF",
            font=("Arial", 18, "bold")
        )
        self.label_qtd.grid(row=0, column=1, sticky="e", padx=12)

        ctk.CTkLabel(
            resumo,
            text="VALOR TOTAL",
            text_color="#0F172A",
            font=("Arial", 12, "bold")
        ).grid(row=1, column=0, sticky="w", padx=12, pady=12)

        self.label_total = ctk.CTkLabel(
            resumo,
            text="R$ 0,00",
            text_color="#1769FF",
            font=("Arial", 22, "bold")
        )
        self.label_total.grid(row=1, column=1, sticky="e", padx=12)

        ctk.CTkButton(
            self.frame_carrinho,
            text="🛍  FINALIZAR VENDA",
            height=68,
            fg_color="#20C244",
            hover_color="#159B34",
            font=("Arial", 18, "bold"),
            corner_radius=9,
            command=self.finalizar_venda
        ).grid(row=3, column=0, sticky="ew", padx=18, pady=(0, 18))

    def adicionar_carrinho(self, produto):
        produto_id, nome, categoria, preco, estoque, imagem = produto

        if estoque <= 0:
            messagebox.showwarning("Estoque", "Produto sem estoque.")
            return

        for item in self.carrinho:
            if item["id"] == produto_id:
                if item["quantidade"] + 1 > estoque:
                    messagebox.showwarning("Estoque", "Quantidade maior que o estoque disponível.")
                    return

                item["quantidade"] += 1
                item["subtotal"] = item["quantidade"] * item["preco"]
                self.atualizar_carrinho()
                return

        self.carrinho.append({
            "id": produto_id,
            "nome": nome,
            "preco": preco,
            "quantidade": 1,
            "subtotal": preco,
            "imagem": imagem
        })

        self.atualizar_carrinho()

    def remover_carrinho(self, indice):
        self.carrinho.pop(indice)
        self.atualizar_carrinho()

    def atualizar_carrinho(self):
        for widget in self.lista_carrinho.winfo_children():
            widget.destroy()

        if not self.carrinho:
            self.msg_carrinho_vazio = ctk.CTkFrame(
                self.lista_carrinho,
                fg_color="#F4F7FB",
                corner_radius=16
            )
            self.msg_carrinho_vazio.pack(fill="both", expand=True, padx=8, pady=50)

            ctk.CTkLabel(
                self.msg_carrinho_vazio,
                text="🛒",
                font=("Arial", 62),
                text_color="#9CAFC9"
            ).pack(pady=(35, 8))

            ctk.CTkLabel(
                self.msg_carrinho_vazio,
                text="Nenhum item adicionado",
                font=("Arial", 15, "bold"),
                text_color="#334155"
            ).pack()

            ctk.CTkLabel(
                self.msg_carrinho_vazio,
                text="Adicione produtos ao carrinho\npara realizar a venda.",
                font=("Arial", 13),
                text_color="#64748B",
                justify="center"
            ).pack(pady=(6, 35))

        for i, item in enumerate(self.carrinho):
            linha = ctk.CTkFrame(
                self.lista_carrinho,
                fg_color="#F4F7FB",
                corner_radius=10
            )
            linha.pack(fill="x", pady=6, padx=4)
            linha.grid_columnconfigure(1, weight=1)

            img = carregar_imagem(item["imagem"], (62, 44))

            ctk.CTkLabel(linha, image=img, text="").grid(
                row=0,
                column=0,
                rowspan=3,
                padx=8,
                pady=8
            )

            ctk.CTkLabel(
                linha,
                text=item["nome"].upper(),
                text_color="#0F172A",
                font=("Arial", 12, "bold")
            ).grid(row=0, column=1, sticky="w")

            ctk.CTkLabel(
                linha,
                text=f"Qtd: {item['quantidade']}",
                text_color="#475569",
                font=("Arial", 11)
            ).grid(row=1, column=1, sticky="w")

            ctk.CTkLabel(
                linha,
                text=formatar_moeda(item["subtotal"]),
                text_color="#1769FF",
                font=("Arial", 13, "bold")
            ).grid(row=2, column=1, sticky="w")

            ctk.CTkButton(
                linha,
                text="X",
                width=32,
                height=32,
                fg_color="white",
                text_color="#E53333",
                border_color="#E53333",
                border_width=1,
                hover_color="#FFE5E5",
                command=lambda idx=i: self.remover_carrinho(idx)
            ).grid(row=0, column=2, rowspan=3, padx=8)

        qtd = sum(item["quantidade"] for item in self.carrinho)
        total = sum(item["subtotal"] for item in self.carrinho)

        self.badge.configure(text=str(qtd))
        self.label_qtd.configure(text=str(qtd))
        self.label_total.configure(text=formatar_moeda(total))

    def finalizar_venda(self):
        if not self.carrinho:
            messagebox.showwarning("Carrinho vazio", "Adicione produtos antes de finalizar.")
            return

        try:
            for item in self.carrinho:
                registrar_venda(item["id"], item["quantidade"])

            self.salvar_comprovante()

            messagebox.showinfo("Sucesso", "Venda finalizada com sucesso!")

            self.carrinho.clear()
            self.atualizar_carrinho()
            self.carregar_produtos()
            self.atualizar_rodape_estoque()

        except Exception as erro:
            messagebox.showerror("Erro", f"Erro ao finalizar venda: {erro}")

    def salvar_comprovante(self):
        pasta = Path(__file__).resolve().parent.parent / "relatorios"
        pasta.mkdir(exist_ok=True)

        caminho = pasta / "ultima_venda.csv"

        with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(["Produto", "Quantidade", "Subtotal"])

            for item in self.carrinho:
                escritor.writerow([
                    item["nome"],
                    item["quantidade"],
                    item["subtotal"]
                ])

    def focar_pesquisa(self):
        self.entrada_pesquisa.focus()

    def criar_rodape(self):
        self.rodape = ctk.CTkFrame(
            self,
            height=36,
            fg_color="#061A35",
            corner_radius=0
        )
        self.rodape.grid(row=2, column=0, columnspan=3, sticky="ew")
        self.rodape.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            self.rodape,
            text="🛢  Conectado ao banco de dados",
            text_color="white",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=20, pady=7, sticky="w")

        self.label_estoque_baixo = ctk.CTkLabel(
            self.rodape,
            text="",
            text_color="white",
            font=("Arial", 12)
        )
        self.label_estoque_baixo.grid(row=0, column=1, pady=7)

        ctk.CTkLabel(
            self.rodape,
            text="Versão 1.0.0",
            text_color="white",
            font=("Arial", 12)
        ).grid(row=0, column=2, padx=20, pady=7, sticky="e")

        self.atualizar_rodape_estoque()

    def atualizar_rodape_estoque(self):
        baixos = sum(1 for p in listar_produtos() if p[4] <= 5)
        self.label_estoque_baixo.configure(
            text=f"⚠️  {baixos} produto(s) com estoque baixo!"
        )


def iniciar_app():
    app = InfoTechPDV()
    app.mainloop()