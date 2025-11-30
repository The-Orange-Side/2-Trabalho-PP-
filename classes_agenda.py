import os

#################################### CLASSE CONTATO ###############################

class Contato:
    def __init__(self, nome, telefone, endereco, relacao):
        self.nome = nome
        self.telefone = telefone
        self.endereco = endereco
        self.relacao = relacao

    def __str__(self):
        return f"Nome: {self.nome} | Tel: {self.telefone} | End: {self.endereco} | Rel: {self.relacao}"


################################## CLASSE AGENDA ##################################

class Agenda:
    def __init__(self):
        self.contatos = []

    # BUSCAR
    def buscar(self, nome_busca):
        for contato in self.contatos:
            if nome_busca.lower() in contato.nome.lower():
                return contato
        return None

    # ADICIONAR/ALTERAR
    def adicionar(self, novo_contato):
        contato_existente = self.buscar(novo_contato.nome)

        if contato_existente:
            print(f"Contato '{novo_contato.nome}' já existe. Atualizando...")
            contato_existente.telefone = novo_contato.telefone
            contato_existente.endereco = novo_contato.endereco
            contato_existente.relacao = novo_contato.relacao
        else:
            self.contatos.append(novo_contato)
            print(f"Contato '{novo_contato.nome}' adicionado.")

    # REMOVER
    def remover(self, nome):
        contato = self.buscar(nome)
        if contato:
            self.contatos.remove(contato)
            print(f"Contato '{nome}' foi apagado.")
            return True
        else:
            print(f"Não foi possível remover. '{nome}' não encontrado.")
            return False

    # LISTAR
    def listar(self):
        print("\n--- CONTEÚDO DA AGENDA ---")
        if not self.contatos:
            print("Agenda Vazia.")
        else:
            for c in self.contatos:
                print(c) 
        print("--------------------------\n")

    # SALVAR E SAIR
    def salvar_dados(self, nome_arquivo="banco_dados.txt"):
        try:
            with open(nome_arquivo, "w", encoding="utf-8") as f:
                for c in self.contatos:
                    linha = f"{c.nome};{c.telefone};{c.endereco};{c.relacao}\n"
                    f.write(linha)
            print("Dados salvos no arquivo com sucesso.")
        except Exception as e:
            print(f"Erro ao salvar: {e}")

    # RECUPERAR
    def recuperar_dados(self, nome_arquivo="banco_dados.txt"):
        if not os.path.exists(nome_arquivo):
            return

        try:
            with open(nome_arquivo, "r", encoding="utf-8") as f:
                self.contatos = [] 
                for linha in f:
                    dados = linha.strip().split(";")
                    if len(dados) == 4:
                        c = Contato(dados[0], dados[1], dados[2], dados[3])
                        self.contatos.append(c)
            print("Dados recuperados do arquivo.")
        except Exception as e:
            print(f"Erro ao ler arquivo: {e}")