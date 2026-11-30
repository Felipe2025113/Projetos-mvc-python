from model import Livro
from model import DVD
from view import UsuarioView

class SistemaController:
    def __init__(self):
        self.view = UsuarioView()

    def iniciar(self):
        while True:
            opcao = self.view.opcao()

            if opcao == 1:
                titulo, codigo, diaAtraso, autor = self.view.CadastrarLivro()
                obj = Livro(titulo, codigo, diaAtraso, autor)
                multa = obj.MostrarMulta()
                self.view.ResultadoLivro(obj.titulo, obj.codigo, obj.diaAtraso, obj.autor, multa)

            elif opcao == 2:
                titulo, codigo, diaAtraso, minutos = self.view.CadastrarDVD()
                obj = DVD(titulo, codigo, diaAtraso, minutos)
                multa = obj.MostrarMulta()
                self.view.ResultadoDVD(obj.titulo, obj.codigo, obj.diaAtraso, obj.minutos, multa)

            elif opcao == 3:
                break

            else:
                print("opção inválida")