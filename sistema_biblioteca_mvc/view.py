class UsuarioView:
    def opcao(self):
        print("1 - cadastrar livro\n2 - cadastrar DVD\n3 - Sair")
        opcao = int(input("Digite o que deseja fazer: "))
        return opcao

    def CadastrarLivro(self):
        titulo = input("Digite o título do livro: ")
        codigo = int(input("Digite o código do livro: "))
        diaAtraso = int(input("Digite os dias de atraso: "))
        autor = input("Digite o autor do livro: ")
        return titulo, codigo, diaAtraso, autor

    def CadastrarDVD(self):
        titulo = input("Digite o título do DVD: ")
        codigo = int(input("Digite o código do DVD: "))
        diaAtraso = int(input("Digite os dias de atraso: "))
        minutos = float(input("Digite a minutagem do DVD: "))
        return titulo, codigo, diaAtraso, minutos

    def ResultadoLivro(self, titulo, codigo, diaAtraso, autor, multa):
        print("Livro")
        print(f"\t titulo: {titulo} \t código: {codigo} \t DiasDeAtraso: {diaAtraso} \t autor: {autor} \t multa: {multa}")

    def ResultadoDVD(self, titulo, codigo, diaAtraso, minutos, multa):
        print("Livro")
        print(f"\t titulo: {titulo} \t código: {codigo} \t DiasDeAtraso: {diaAtraso} \t autor: {minutos} \t multa: {multa}")