from models.model import ProfisionalSaude
from models.model import Medico
from models.model import Enfermeira
from models.model import Profissional
from views.view import UsuarioView

import pandas as pd

class sistemaController:
    def __init__(self):
        self.view = UsuarioView()

    def iniciar(self):
        Profissional.CriarTabela()

        while True:
            escolha = self.view.menu()

            if escolha == 1:
                nome, cargo, salarioBase, bonus = self.view.CadastrarMedico()
                obj = Medico(nome,salarioBase,bonus)
                salarioFinal = obj.calcularSalario()
                Profissional.cadastrar(obj.nome, "Médico", obj.salarioBase, salarioFinal)
                self.exportarExcel()

            elif escolha == 2:
                nome, cargo, salarioBase, plantao = self.view.cadastrarEnfermeiro()
                obj = Enfermeira(nome,salarioBase,plantao)
                salarioFinal = obj.calcularSalario()
                Profissional.cadastrar(obj.nome, "Enfermeiro", obj.salarioBase, salarioFinal)
                self.exportarExcel()

            elif escolha == 3:
                busca = self.view.busca()
                Profissional.excluir(busca)
                self.exportarExcel()

            elif escolha == 4:
                self.exportarExcel()

            elif escolha == 5:
                break

            else:
                print("Opção inválida")

    def exportarExcel(self):
        dados = Profissional.listar()
        listaFinal = []
        for x in dados:
            listaFinal.append({
                'Nome': x[0],
                'Cargo': x[1],
                'Salario Base': x[2],
                'Salario Final': x[3]
            })

        df = pd.DataFrame(listaFinal)
        df.to_excel('relatorio_clinica.xlsx', index=False)
        print("Planilha atualizada")