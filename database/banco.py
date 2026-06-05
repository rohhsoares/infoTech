import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "infotech_pdv.db"

def conectar():
    return sqlite3.connect(DB_PATH)

def criar_tabelas():
    with conectar() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                categoria TEXT NOT NULL,
                preco REAL NOT NULL,
                estoque INTEGER NOT NULL,
                imagem TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vendas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto_id INTEGER NOT NULL,
                produto_nome TEXT NOT NULL,
                quantidade INTEGER NOT NULL,
                valor_total REAL NOT NULL,
                data TEXT NOT NULL
            )
        """)

        conn.commit()

def cadastrar_produto(nome, categoria, preco, estoque, imagem):
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO produtos (nome, categoria, preco, estoque, imagem)
            VALUES (?, ?, ?, ?, ?)
        """, (nome, categoria, preco, estoque, imagem))
        conn.commit()

def listar_produtos(filtro=""):
    with conectar() as conn:
        cursor = conn.cursor()

        if filtro:
            cursor.execute("""
                SELECT id, nome, categoria, preco, estoque, imagem
                FROM produtos
                WHERE nome LIKE ? OR CAST(id AS TEXT) LIKE ?
                ORDER BY id
            """, (f"%{filtro}%", f"%{filtro}%"))
        else:
            cursor.execute("""
                SELECT id, nome, categoria, preco, estoque, imagem
                FROM produtos
                ORDER BY id
            """)

        return cursor.fetchall()

def buscar_produto_por_id(produto_id):
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, nome, categoria, preco, estoque, imagem
            FROM produtos
            WHERE id = ?
        """, (produto_id,))
        return cursor.fetchone()

def atualizar_produto(produto_id, nome, categoria, preco, estoque, imagem):
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE produtos
            SET nome = ?, categoria = ?, preco = ?, estoque = ?, imagem = ?
            WHERE id = ?
        """, (nome, categoria, preco, estoque, imagem, produto_id))
        conn.commit()

def excluir_produto(produto_id):
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM produtos WHERE id = ?", (produto_id,))
        conn.commit()

def registrar_venda(produto_id, quantidade):
    produto = buscar_produto_por_id(produto_id)

    if produto is None:
        raise ValueError("Produto não encontrado.")

    id_produto, nome, categoria, preco, estoque, imagem = produto

    if quantidade <= 0:
        raise ValueError("A quantidade precisa ser maior que zero.")

    if quantidade > estoque:
        raise ValueError("Estoque insuficiente.")

    total = preco * quantidade
    novo_estoque = estoque - quantidade
    data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE produtos SET estoque = ? WHERE id = ?", (novo_estoque, produto_id))
        cursor.execute("""
            INSERT INTO vendas (produto_id, produto_nome, quantidade, valor_total, data)
            VALUES (?, ?, ?, ?, ?)
        """, (produto_id, nome, quantidade, total, data))
        conn.commit()

def listar_vendas():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, produto_nome, quantidade, valor_total, data
            FROM vendas
            ORDER BY id DESC
        """)
        return cursor.fetchall()

def inserir_produtos_exemplo():
    if listar_produtos():
        return

    produtos = [
        ("Mouse Gamer", "Periféricos", 89.90, 15, "mouse.png"),
        ("Teclado Mecânico", "Periféricos", 199.90, 8, "teclado.png"),
        ("Headset Gamer", "Áudio", 149.90, 10, "headset.png"),
        ("Monitor 24 Polegadas", "Monitores", 849.90, 6, "monitor.png"),
        ("SSD 1TB", "Armazenamento", 399.90, 12, "ssd.png"),
        ("Memória RAM 16GB", "Componentes", 279.90, 20, "memoria.png"),
        ("Notebook Dell", "Computadores", 3299.90, 4, "notebook.png"),
        ("Webcam Full HD", "Acessórios", 159.90, 7, "webcam.png"),
        ("Impressora Epson", "Impressoras", 699.90, 5, "impressora.png"),
        ("Cabo HDMI", "Cabos", 29.90, 30, "hdmi.png"),
    ]

    for produto in produtos:
        cadastrar_produto(*produto)
