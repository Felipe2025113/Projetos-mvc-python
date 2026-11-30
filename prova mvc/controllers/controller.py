from models.model import Produto
from views.view import UsuarioView

import pandas as pd

class sistemaController:
    def __init__(self):
        self.view = UsuarioView()

    def iniciar(self):
        Produto.criarTabela()

        usuario, senha = self.view.login()
        if usuario == 'ifsp' and senha == 'ifsp':
            print("Bem vindo!")
        else:
            usuarioNovo, senhaNova = self.view.cadastroUsuario()
            print("Cadastro feito!")
            print(f"Bem vindo {usuarioNovo}")

        while True:
            escolha = self.view.menu()

            if escolha == 1:
                nome, modelo, fabricante, preco = self.view.cadastroProduto()
                Produto.cadastrar(nome,modelo,fabricante,preco)
                self.exportarExcel()

            elif escolha == 2:
                busca = self.view.busca()
                Produto.excluir(busca)
                self.exportarExcel()

            elif escolha == 3:
                listaProdutos = Produto.listar()
                for x in listaProdutos:
                    print(f"\nProduto: {x[0]}\nModelo: {x[1]}\nFabricante: {x[2]}\nPreço: {x[3]}\n\n")

            elif escolha == 4:
                self.exportarExcel()

            elif escolha == 5:
                break

            else:
                print("Opção inválida")

    def exportarExcel(self):
        dados = Produto.listar()
        listaFinal = []
        for x in dados:
            listaFinal.append({
                "Nome": x[0],
                "Modelo": x[1],
                "Fabricante": x[2],
                "Preço": x[3]
            })

        df = pd.DataFrame(listaFinal)
        df.to_excel('Tabela_de_Produtos.xlsx', index=False)
        print("Planilha atualizada!")