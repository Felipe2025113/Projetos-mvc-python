class UsuarioView:
    def login(self):
        print("\nLogin\n")
        usuario = input("Digite seu usuário: ")
        senha = input("Digite sua senha: ")
        return usuario, senha
    
    def cadastroUsuario(self):
        print("\nUsuário ou senha não encontrados")
        usuarioNovo = input("Digite seu usuário para cadastro: ")
        senhaNova = input("Digite sua senha para cadastro: ")
        return usuarioNovo, senhaNova
    
    def menu(self):
        print("\n1- Cadastrar produto\n2- Excluir produto\n3- Consultar produtos\n4- Exportar para excel\n5- Sair")
        escolha = int(input("Digite o que deseja fazer: "))
        return escolha
    
    def cadastroProduto(self):
        print("\nCadastro produto")
        nome = input("Digite o nome do produto: ")
        modelo = input("Digite o modelo do produto: ")
        fabricante = input("Digite o fabricante do produto: ")
        preco = float(input("Digite o preço do produto: "))
        return nome, modelo, fabricante, preco
    
    def busca(self):
        busca = input("Digite o nome do produto que deseja excluir: ")
        return busca