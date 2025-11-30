import os
from classes_agenda import Agenda, Contato

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


# CLASSE: PRINCIPAL

class Principal:
    def __init__(self):
        self.agenda = Agenda()

    def executar(self):
        self.agenda.recuperar_dados()

        # INSERÇÃO 
        print("\n>>> EXECUTANDO Inserção...")
        self.agenda.adicionar(Contato("Fulano", "99999999", "Rua A", "UFF"))
        self.agenda.adicionar(Contato("Ciclano", "88888888", "Rua B", "Cederj"))
        self.agenda.adicionar(Contato("Beltrano", "88889999", "Rua C", "Infância"))

        # TESTE DE LÓGICA
        print("\n>>> EXECUTANDO Testes de Lógica...")
        
        print("-> Tentando inserir Fulano de novo:")
        self.agenda.adicionar(Contato("Fulano", "77777777", "Rua D", "UFF"))
        
        print("-> Removendo Ciclano:")
        self.agenda.remover("Ciclano")
        
        print("-> Listando agenda final:")
        self.agenda.listar()

        input("\nPressione ENTER para abrir a agenda...")
        self.menu_interativo()

    def menu_interativo(self):
        while True:
            limpar_tela()
            print("=== AGÊNDA TELEFÔNICA ===\n")
            print("1 - Buscar")
            print("2 - Adicionar/Alterar")
            print("3 - Remover")
            print("4 - Listar")
            print("5 - Salvar e Sair")
            
            op = input("\nEscolha uma opção: ")
            print("\n-------------------------")

            if op == '1':
                termo = input("Digite o nome: ")
                res = self.agenda.buscar(termo)
                if res:
                    print(f"Encontrado: {res}")
                else:
                    print("Não encontrado :()")

            elif op == '2':
                nome = input("Nome: ")
                tel = input("Telefone: ")
                end = input("Endereço: ")
                rel = input("Relação: ")
                self.agenda.adicionar(Contato(nome, tel, end, rel))

            elif op == '3':
                nome = input("Nome para remover: ")
                self.agenda.remover(nome)

            elif op == '4':
                self.agenda.listar()

            elif op == '5':
                self.agenda.salvar_dados()
                print("Encerrando...")
                break
            else:
                print("Opção inválida.")
            
            input("\nPressione ENTER para continuar...")