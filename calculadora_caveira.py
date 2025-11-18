print('Minha primeira calculadora, Aproveitem!\n')

def multiplicar():
    a = int(input('Digite o primeiro número de 1 a 100 recruta\n'))
    b = int(input('Digite o segundo número de 1 a 100:\n'))
    if a < 1 or a > 100 or b < 1 or b > 100:
        print('Número fora do intervalo, recruta! Só vale de 1 a 100')
        return
    mult = a * b
    print('{} * {} = {}\n'.format(a, b, mult))

def dividir():
    c = float(input('Digite um número de 1 a 100:\n'))
    d = float(input('Digite o segundo número de 1 a 100:\n'))
    if c < 1 or c > 100 or d < 1 or d > 100:
        print('Número fora do intervalo, recruta! Só vale de 1 a 100')
        return
    if d != 0:
        div = c / d
        print('{} / {} = {}\n'.format(c, d, div))
    else:
        print('Divisor por 0')

def menu():
    print('CALCULADORA CAVEIRA!')
    print('1 - Multiplicar')
    print('2 - Dividir')
    print('3 - Sair')

    escolha = input('Escolha 1, 2 ou 3, uma opção:\n')
    if escolha == '1':
        multiplicar()
        menu()
    elif escolha == '2':
        dividir()
        menu()
    elif escolha == '3':
        print('Recruta pediu para sair, encerrar!\n')
        input('Pressione Enter para encerrar...')
    else:
        print('Opção errada, Seção Encerrada!\n')
        menu()

menu()

