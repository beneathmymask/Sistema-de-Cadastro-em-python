# Nome: Luís Henrique Martins Rocha Matrícula: 2025b011244 Tema: Agenda de contatos
contatos = []

def menu():
    print("\n Agenda de contatos")
    print("1 - Cadastrar contato")
    print("2 - Listar contatos")
    print("3 - Buscar contato")
    print("4 - Alterar contato")
    print("5 - Remover contato")
    print("6 - Relatório")
    print("0 - Sair")


def cadastrar():
    print("Cadastrar contato")

    try:
        id = int(input("ID: "))
    except ValueError:
        print("Digite um número válido.")
        return

    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("E-mail: ")
    categoria = input("Categoria: ")

    contato = {
        "id": id,
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "categoria": categoria
    }

    contatos.append(contato)

    print("Contato cadastrado com sucesso!")


def listar():
    print("\nLista de contatos")

    if len(contatos) == 0:
        print("Nenhum contato cadastrado.")
        return

    for contato in contatos:
        print(
            f"ID: {contato['id']} | "
            f"Nome: {contato['nome']} | "
            f"Telefone: {contato['telefone']} | "
            f"E-mail: {contato['email']} | "
            f"Categoria: {contato['categoria']}"
        )


def buscar():
    print("\nBuscar contato")

    try:
        id = int(input("Digite o ID do contato: "))
    except ValueError:
        print("Digite um número válido.")
        return

    for contato in contatos:
        if contato["id"] == id:
            print("\nContato encontrado!")
            print("Nome:", contato["nome"])
            print("Telefone:", contato["telefone"])
            print("E-mail:", contato["email"])
            print("Categoria:", contato["categoria"])
            return

    print("Contato não encontrado.")


def alterar():
    print("\nAlternar contato")

    try:
        id = int(input("Digite o ID do contato: "))
    except ValueError:
        print("Digite um número válido.")
        return

    for contato in contatos:
        if contato["id"] == id:

            contato["nome"] = input("Novo nome: ")
            contato["telefone"] = input("Novo telefone: ")
            contato["email"] = input("Novo e-mail: ")
            contato["categoria"] = input("Nova categoria: ")

            print("Contato alterado com sucesso!")
            return

    print("Contato não encontrado.")


def remover():
    print("\nRemover contato")

    try:
        id = int(input("Digite o ID do contato: "))
    except ValueError:
        print("Digite um número válido.")
        return

    for contato in contatos:
        if contato["id"] == id:

            confirmar = input(
                "Tem certeza que deseja remover? (s/n): "
            )

            if confirmar.lower() == "s":
                contatos.remove(contato)
                print("Contato removido!")
            else:
                print("Remoção cancelada.")

            return

    print("Contato não encontrado.")


def relatorio():
    print("\n Relatório")

    total = len(contatos)

    amigos = 0
    familia = 0
    trabalho = 0
    outros = 0

    for contato in contatos:

        categoria = contato["categoria"].lower()

        if categoria == "amigo":
            amigos += 1

        elif categoria == "familia":
            familia += 1

        elif categoria == "trabalho":
            trabalho += 1

        else:
            outros += 1

    print("Total de contatos:", total)
    print("Amigos:", amigos)
    print("Família:", familia)
    print("Trabalho:", trabalho)
    print("Outros:", outros)
while True:

    menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar()

    elif opcao == "2":
        listar()

    elif opcao == "3":
        buscar()

    elif opcao == "4":
        alterar()

    elif opcao == "5":
        remover()

    elif opcao == "6":
        relatorio()

    elif opcao == "0":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")
