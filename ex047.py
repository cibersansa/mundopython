print('Bem-vindo a calculadora digital!')
imp = 0
while imp != 5:
    a = float(input('digite o primeiro valor: '))
    b = float(input('digite o segundo valor valor: '))
    imp = int(input("""Escolha o tipo de operação:
    1 - somar
    2 - multiplicar
    3 - maior
    4 - novos números
    5 - sair
    """))
    if imp == 1:
        print(a+b)
    elif imp ==2:
        print(a*b)
    elif imp ==3:
        if a>b:
            print(a)
        else:
            print(b)
    elif imp >5:
        print('número inválido')

print('obrigado por usar nosso produto!')