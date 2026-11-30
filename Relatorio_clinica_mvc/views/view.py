class UsuarioView:
    def menu(self):
        print("1- Cadsstrar médico\n2- Cadastrar Enfermeiro\n3- Excluir profissional\n4- Exportar para excel\n5- Sair")
        escolha = int(input("Digite o que deseja fazer: "))
        return escolha
    
    def CadastrarMedico(self):
        nome = input("Digite seu nome: ")
        cargo = input("Digite seu cargo: ")
        salarioBase = float(input("Digite seu salário base: "))
        bonus = float(input("Digite o valor do seu bônus: "))
        return nome, cargo, salarioBase, bonus
    
    def cadastrarEnfermeiro(self):
        nome = input("Digite seu nome: ")
        cargo = input("Digite seu cargo: ")
        salarioBase = float(input("Digite seu salário base: "))
        plantao = float(input("Digite quauntos plantões você fez: : "))
        return nome, cargo, salarioBase, plantao
    
    def busca(self):
        busca = input("digite o nome do funcionario que deseja excluir: ")
        return busca
    
    def resultado(nome,cargo,salarioBase,salarioFinal):
        print(f"Nome: {nome}, Cargo: {cargo}, Salario base: {salarioBase}, Salario Final: {salarioFinal}")