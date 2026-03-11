class Cliente:
    def __init__(self, nome, idade, telefone, email, cpf):
        self.nome = nome
        self.idade = idade
        self.telefone = telefone
        self.email = email
        self.email = cpf
    

    def __str__(self):
        return f"Nome: {self.nome}, Idade: {self.idade}, Telefone: {self.telefone}, Email: {self.email}"


class Cadastro:
    def __init__(self):
        self.clientes = []

    def adicionar_cliente(self, cliente):
        self.clientes.append(cliente)
        print(f"Cliente {cliente.nome} cadastrado com sucesso!")

    def listar_clientes(self):
        if not self.clientes:
            print("Nenhum cliente cadastrado.")
        else:
            print("Clientes cadastrados:")
            for cliente in self.clientes:
                print(cliente)


def main():
    cadastro = Cadastro()
    
    while True:
        print("\nMenu:")
        print("1. Cadastrar Cliente")
        print("2. Listar Clientes")
        print("3. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            nome = input("Nome: ")
            idade = input("Idade: ")
            telefone = input("Telefone: ")
            email = input("Email: ")
            cliente = Cliente(nome, idade, telefone, email)
            cadastro.adicionar_cliente(cliente)
        
        elif opcao == '2':
            cadastro.listar_clientes()
        
        elif opcao == '3':
            print("Saindo...")
            break
        
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()