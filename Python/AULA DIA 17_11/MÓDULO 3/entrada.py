def ler_opcao():
    while True:
        valor = input("Opção: ").strip()
        try:
            opcao = int(valor)
        except ValueError:
            print("Isso não é um número inteiro. Tente de novo.")
            continue

        if 0 <= opcao <= 5:
            return opcao
        print("Escolha um número de 0 a 5.")


def ler_obrigatorio(pergunta):
    while True:
        texto = input(pergunta).strip()
        if texto != "":
            return texto
        print("Esse campo é obrigatório. Tente de novo.")


def ler_email(pergunta, opcional=True):
    while True:
        email = input(pergunta).strip()
        if email == "" and opcional:
            return ""
        if "@" in email:
            return email
        print("E-mail inválido: falta o @.")


def ler_edicao(pergunta, email=False):
    while True:
        texto = input(pergunta).strip()
        if texto == "" or not email or "@" in texto:
            return texto
        print("E-mail inválido: falta o @.")
