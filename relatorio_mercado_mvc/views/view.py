class UsuarioView:
    def menu(self):
        print("1- Cadastrar Gerente\n2- Cadastrar Dev\n3- Excluir funcionário\n4- Exportar para planilha\n5- Sair")
        escolha = int(input("Digite o que deseja fazer: "))
        return escolha

    def cadastrarGerente(self):
        print("\nGerente")
        nome = input("Digite o nome do funcionário: ")
        cargo = input("Digite o cargo: ")
        salarioBase = float(input("Digite o salário base: "))
        bonus = float(input("Digite o bônus: "))
        return nome, cargo, salarioBase, bonus

    def cadastrarDev(self):
        print("\nDev")
        nome = input("Digite o nome do funcionário: ")
        cargo = input("Digite o cargo: ")
        salarioBase = float(input("Digite o salário base: "))
        horasExtras = int(input("Digite as horas extras: "))
        return nome, cargo, salarioBase, horasExtras

    def busca(self):
        busca = input("Digite o nome do funcionário que deseja excluir: ")
        return busca

    def resultado(nome, cargo, salarioBase, salarioFinal):
        print(f"Nome: {nome}, Cargo: {cargo}, Salario Base: {salarioBase}, Salario Final: {salarioFinal}")