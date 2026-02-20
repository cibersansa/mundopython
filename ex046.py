from random import randint
x = randint(0,10)
e = 0
count = (int(input('pense em um número de 0 a 10: ')))
while count != x:
    e += 1
    if count > x:
        count = (int(input('errrrrou! tente de novo, é um numero menor: : ')))
    else:
        count = (int(input('errrrrou! tente de novo é um número maior: : ')))
print(f'ACERTOU! só levou {e} tentativas!')
