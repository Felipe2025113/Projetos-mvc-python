import sqlite3
class ProfisionalSaude:
    def __init__(self,nome,salarioBase):
        self.nome = nome
        self.salarioBase = salarioBase

    def calcularSalario(self):
        return
    
class Medico(ProfisionalSaude):
    def __init__(self,nome,salarioBase,bonus):
        super().__init__(nome,salarioBase)
        self.bonus = bonus

    def calcularSalario(self):
        return self.salarioBase + self.bonus
    
class Enfermeira(ProfisionalSaude):
    def __init__(self,nome,salarioBase,plantao):
        super().__init__(nome,salarioBase)
        self.plantao = plantao

    def calcularSalario(self):
        return self.salarioBase + (20 * self.plantao)
    
class Profissional:
    def CriarTabela():
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS profissionais(
                        nome TEXT,
                        cargo TEXT,
                        salarioBase INT,
                        salarioFinal INT
                )
        """)
        conn.commit()
        conn.close()

    def cadastrar(nome,cargo,salarioBase,salarioFinal):
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO profissionais VALUES (?,?,?,?)", (nome,cargo,salarioBase,salarioFinal))
        conn.commit()
        conn.close()

    def listar():
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("SELECT nome, cargo, salarioBase, salarioFinal FROM profissionais")
        dados = cursor.fetchall()
        conn.commit()
        conn.close()
        return dados
    
    def excluir(nome):
        conn = sqlite3.connect('sistema.db')
        cursor = conn.cursor()
        cursor.execute("DELETE FROM profissionais WHERE nome=?", (nome,))
        conn.commit()
        conn.close()