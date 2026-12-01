import contatos

print('Tabela: 1-Somar 2-Subtrair 3-Multiplicar 4-Dividir 5-Potência 6-Resto 0-Sair')
p = int(input(f'Digite a operação que você quer fazer a seguir: '))

if p == 0:
    print('Saindo do programa...')
    exit()
elif p == 1:
    pn = float(input('Digite o primeiro número: '))
    sn = float(input('Digite o segundo número: '))
    print('Resultado final: ', pn + sn)
elif p == 2:
    pn = float(input('Digite o primeiro número: '))
    sn = float(input('Digite o segundo número: '))
    print('Resultado final: ', pn - sn)
elif p == 3:
    pn = float(input('Digite o primeiro número: '))
    sn = float(input('Digite o segundo número: '))
    print('Resultado final: ', pn * sn)
elif p == 4:
    pn = float(input('Digite o primeiro número: '))
    sn = float(input('Digite o segundo número: '))
    try:
        print('Resultado final: ', pn / sn)
    except ZeroDivisionError:
        print('Não é possível dividir por zero!')
elif p == 5:
    pn = float(input('Digite o primeiro número: '))
    sn = float(input('Digite o segundo número: '))
    print('Resultado final: ', pn ** sn)
elif p == 6:
    pn = float(input('Digite o primeiro número: '))
    sn = float(input('Digite o segundo número: '))
    print('Resultado final: ', pn % sn)
elif p > 6:
    print('Opção inválida!')
    exit()