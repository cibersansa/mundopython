x = 0
c = 'o'
count = 0
nun = []
print('digite os números que quer somar')
while c not in 'Nn':
    n = int(input('qual o número?: '))
    x += n
    count += 1
    nun.append(n)
    sorted(nun)
    c = str(input('continuar? [S/N] ')).upper().strip()[0]
print(f'a média é {x/count} a quantidade de números colocados é {count}')
print(f'o menor valor foi {nun[0]}')
nun.reverse()
print(f'o maior valor foi {nun[0]}')


