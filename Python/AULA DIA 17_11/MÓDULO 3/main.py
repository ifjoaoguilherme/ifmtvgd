import contatos
import armazenamento
import entrada


def mostrar(lista):
    if not lista:
        print("Nenhum contato encontrado.")
        return

    for numero, contato in enumerate(contatos.listar(lista), 1):
        print(f"{numero}. {contato['nome']} | {contato['telefone']} | {contato['email']}")


def main():
    print("=== AGENDA PY ===")
    agenda = armazenamento.carregar()

    while True:
        print("1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair")
        opcao = entrada.ler_opcao()

        if opcao == 1:
            nome = entrada.ler_obrigatorio("Nome: ")
            telefone = entrada.ler_obrigatorio("Telefone: ")
            email = entrada.ler_email("E-mail (Enter pula): ")
            if contatos.cadastrar(agenda, nome, telefone, email):
                print(f"{nome} cadastrado(a)!")
                armazenamento.salvar(agenda)
                print("(salvo)")
            else:
                print(f"Já existe um contato chamado {nome}.")

        elif opcao == 2:
            mostrar(agenda)

        elif opcao == 3:
            parte = entrada.ler_obrigatorio("Buscar por: ")
            mostrar(contatos.buscar(agenda, parte))

        elif opcao == 4:
            nome = entrada.ler_obrigatorio("Nome do contato: ")
            telefone = entrada.ler_edicao("Novo telefone (Enter mantém): ")
            email = entrada.ler_edicao("Novo e-mail (Enter mantém): ", email=True)
            if contatos.editar(agenda, nome, telefone, email):
                print("Contato atualizado.")
                armazenamento.salvar(agenda)
                print("(salvo)")
            else:
                print("Contato não encontrado.")

        elif opcao == 5:
            nome = entrada.ler_obrigatorio("Nome do contato: ")
            if contatos.excluir(agenda, nome):
                print("Contato excluído.")
                armazenamento.salvar(agenda)
                print("(salvo)")
            else:
                print("Contato não encontrado.")

        elif opcao == 0:
            print(f"Até mais! {len(agenda)} contato(s) guardado(s) em dados/contatos.json.")
            break


if __name__ == "__main__":
    main()
