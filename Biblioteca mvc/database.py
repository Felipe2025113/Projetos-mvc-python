import sqlite3

class Database:
    @staticmethod
    def conectar():
        # Cria ou conecta ao arquivo do banco de dados
        return sqlite3.connect("sistema.db")