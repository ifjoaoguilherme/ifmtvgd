import contatos

def mostrar(lista):
    if not lista:
        print("Nenhum contato encontrado.")
        return

    lista = contatos.listar(lista)
    for numero, contato in enumerate(lista, 1):
        print(f"{numero}. {contato['nome']} | {contato['telefone']} | {contato['email']}")


def main():
    agenda = []
    print("=+= AGENDA PY =+=")

    while True:
        print("1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            email = input("E-mail (Enter pula): ")
            if contatos.cadastrar(agenda, nome, telefone, email):
                print(f"{nome.strip()} cadastrado(a)!")
            else:
                print(f"Já existe um contato chamado {nome} ou o nome está vazio.")

        elif opcao == "2":
            mostrar(agenda)

        elif opcao == "3":
            busca = input("Buscar por: ")
            mostrar(contatos.buscar(agenda, busca))

        elif opcao == "4":
            nome = input("Nome do contato: ")
            telefone = input("Novo telefone (Enter mantém): ")
            email = input("Novo e-mail (Enter mantém): ")
            if contatos.editar(agenda, nome, telefone, email):
                print("Contato atualizado.")
            else:
                print("Contato não encontrado.")

        elif opcao == "5":
            nome = input("Nome do contato: ")
            if contatos.excluir(agenda, nome):
                print("Contato excluído.")
            else:
                print("Contato não encontrado.")

        elif opcao == "0":
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
