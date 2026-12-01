import contatos
continuar = True

while continuar:
    print('1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair')
    p = int(input('Digite a operação que deseja fazer a seguir: '))

    if p == 0:
        print('Saindo do programa...')
        break
    elif p == 1:
        print('=== ADICIONAR CONTATO === ')
        nome = str(input('Digite o nome do usuário adicionado: '))
        tel = str(input('Digite o telefone do usuário adicionado: '))
        em = str(input('Digite o e-mail do usuário adicionado: '))

        novo = {
            "nome": nome,
            "telefone": tel,
            "email": em
        }

        contatos.agenda.append(novo)
        print('Contato adicionado com sucesso!!!')

    elif p == 2:
        print('=== LISTA DE CONTATOS ===')

        if len(contatos.agenda) == 0:
            print('Agenda sem contatos.')
        else:
            contatos.agenda.sort(key = lambda item: item['nome'].lower())
            
            for contato in contatos.agenda:
                print(f'Nome: {contato['nome']} | Telefone: {contato['telefone']} | E-Mail: {contato['email']}')
    elif p == 3:
        print('=== BUSCAR === ')

        if len(contatos.agenda) == 0:
            print('Agenda sem contatos.')
        else:
            busca = input('Digite o nome (ou parte dele) para a busca: ').strip().lower()
            encontrados = []

            for contato in contatos.agenda:
                if busca in contato['nome'].lower():
                    encontrados.append(contato)

            if len(encontrados) == 0:
                print('Nenhum contato encontrado.')
            else:
                print(f'Foram encontrados {len(encontrados)} contatos: ')

            for contato in encontrados:
                print(f'Nome: {contato['nome']} | Telefone: {contato['telefone']} | E-Mail: {contato['email']}')
    elif p == 4:
        print('=== EDITAR ===')

        if len(contatos.agenda) == 0:
                    print('Agenda sem contatos.')
        else:
            for indice, contato in enumerate(contatos.agenda):
                if busca in contato['nome'].lower():
                    print(f'{indice + 1} Nome: {contato['nome']} | Telefone: {contato['telefone']} | E-Mail: {contato['email']}')