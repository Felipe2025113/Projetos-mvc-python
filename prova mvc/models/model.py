import sqlite3

class Produto:
    def criarTabela():
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS produtos(
                       nome TEXT,
                       modelo TEXT,
                       fabricante TEXT,
                       preco REAL
                )
        """)
        conn.commit()
        conn.close()

    def cadastrar(nome,modelo,fabricante,preco):
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO produtos VALUES (?,?,?,?)", (nome,modelo,fabricante,preco))
        conn.commit()
        conn.close()

    def listar():
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("SELECT nome, modelo, fabricante, preco FROM produtos")
        dados = cursor.fetchall()
        conn.commit()
        conn.close()
        return dados
    
    def excluir(nome):
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("DELETE FROM produtos WHERE nome=?", (nome,))
        conn.commit()
        conn.close()