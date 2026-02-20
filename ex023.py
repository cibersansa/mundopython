
n = int(input('digite um número inteiro: '))
b = int(input("""escolha a base de conversão:
- digite 1 para binário
- digite 2 para octal
- digite 3 para hexadecimal
Digite o seu número: """))
if b == 1:
    n = bin(n)
    print(n)
elif b == 2:
    n = oct(n)
    print(n)
elif b == 3:
    n = hex(n)
else:
    print('comando inválido digite o número 1, 2 ou 3 sem espaços')
