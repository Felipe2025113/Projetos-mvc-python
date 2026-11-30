from models.model import Gerente
from models.model import Dev
from models.model import Funcionario
from views.view import UsuarioView

import pandas as pd

class sistemaController:
    def __init__(self):
        self.view = UsuarioView()

    def iniciar(self):
        Funcionario.criarTabela()

        while True:
            escolha = self.view.menu()
            if escolha == 1:
                nome, cargo, salarioBase, bonus = self.view.cadastrarGerente()
                obj = Gerente(nome, salarioBase, bonus)
                salarioFinal = obj.calcularSalario()
                Funcionario.cadastrar(obj.nome, "Gerente", obj.salarioBase, salarioFinal)
                print("Funcionário cadastrado")
                self.exportaExcel()

            elif escolha == 2:
                nome, cargo, salarioBase, horasExtras = self.view.cadastrarDev()
                obj = Dev(nome, salarioBase, horasExtras)
                salarioFinal = obj.calcularSalario()
                Funcionario.cadastrar(obj.nome, "Dev", obj.salarioBase, salarioFinal)
                print("Funcionário cadastrado")
                self.exportaExcel()

            elif escolha == 3:
                busca = self.view.busca()
                Funcionario.excluir(busca)
                self.exportaExcel()

            elif escolha == 4:
                self.exportaExcel()

            elif escolha == 5:
                break

            else:
                print("Opção inválida")

    def exportaExcel(self):
        dados = Funcionario.listar()
        listaFinal = []
        for x in dados:
            listaFinal.append({
                "Nome": x[0],
                "Cargo": x[1],
                "Salario base": x[2],
                "Salario final": x[3]
            })
        df = pd.DataFrame(listaFinal)
        df.to_excel('relatorio_final.xlsx', index=False)
        print("Planilha atualizada")