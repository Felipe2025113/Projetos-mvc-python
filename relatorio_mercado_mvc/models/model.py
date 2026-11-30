import sqlite3

class Funcionario:
    def __init__(self, nome, salarioBase):
        self.nome = nome
        self.salarioBase = salarioBase

    def calcularSalario(self):
        return self.salarioBase

class Gerente(Funcionario):
    def __init__(self, nome, salarioBase, bonus):
        super().__init__(nome, salarioBase)
        self.bonus = bonus

    def calcularSalario(self):
        return self.salarioBase + self.bonus

class Dev(Funcionario):
    def __init__(self, nome, salarioBase, horarExtras):
        super().__init__(nome, salarioBase)
        self.horasExtras = horarExtras

    def calcularSalario(self):
        return self.salarioBase + (self.horasExtras * 50)

class Funcionario:
    def criarTabela():
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS funcionarios(
            nome TEXT,
            cargo TEXT,
            salarioBase INT,
            salarioFinal INT
            )
        """)
        conn.commit()
        conn.close()

    def cadastrar(nome, cargo, salarioBase, salarioFinal):
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO funcionarios VALUES (?,?,?,?)", (nome, cargo, salarioBase, salarioFinal))
        conn.commit()
        conn.close()

    def listar():
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("SELECT nome, cargo, salarioBase, salarioFinal FROM funcionarios")
        dados = cursor.fetchall()
        conn.commit()
        conn.close()
        return dados

    def excluir(nome):
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("DELETE FROM funcionarios WHERE nome=?", (nome,))
        conn.commit()
        conn.close()