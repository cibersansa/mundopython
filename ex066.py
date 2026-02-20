from operator import index
indma = []
indme = []
lista = []
ma = 1
me = 1
mac = 1
mec = 1
lista.append(int(input('digite um número: ')))
lista.append(int(input('digite um número: ')))
lista.append(int(input('digite um número: ')))
lista.append(int(input('digite um número: ')))
lista.append(int(input('digite um número: ')))
for c, n in enumerate(lista):
    if c == 0:
        ma = n
        mac = c
        me = n
        mec = c
    elif n > ma:
        ma = n
        mac = c
    elif  n < me:
        me = n
        mec = c
for i, v in enumerate(lista):
    if v == me:
        indme.append(i)
    elif v == ma:
        indma.append(i)
print(f'Voce digiou os valores {lista}')
print(f'o maior valor é {ma} na posição {indma}')
print(f'o menor valor é {me} na posição {indme}')
