def cadastrar(agenda, nome, telefone, email=""):
    nome = nome.strip()
    if nome == "":
        return False

    for contato in agenda:
        if contato["nome"].lower() == nome.lower():
            return False

    agenda.append({
        "nome": nome,
        "telefone": telefone.strip(),
        "email": email.strip()
    })
    return True


def listar(agenda):
    return sorted(agenda, key=lambda contato: contato["nome"].lower())


def buscar(agenda, parte_nome):
    resultado = []
    parte_nome = parte_nome.lower()

    for contato in agenda:
        if parte_nome in contato["nome"].lower():
            resultado.append(contato)

    return resultado


def editar(agenda, nome, telefone="", email=""):
    for contato in agenda:
        if contato["nome"].lower() == nome.strip().lower():
            if telefone.strip() != "":
                contato["telefone"] = telefone.strip()
            if email.strip() != "":
                contato["email"] = email.strip()
            return True
    return False


def excluir(agenda, nome):
    for contato in agenda:
        if contato["nome"].lower() == nome.strip().lower():
            agenda.remove(contato)
            return True
    return False


if __name__ == "__main__":
    teste = []
    cadastrar(teste, "ilia topuria", "99999-1111", "topuria@email.com")
    cadastrar(teste, "alex poatan pereira", "98888-2222")
    print(listar(teste))
