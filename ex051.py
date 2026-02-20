x = 0
c = 0
count = 0
c = int(input('digite os números que quer somar (999 para parar)'))
while c != 999:
    x += c
    count += 1
    c = int(input('digite os números que quer somar (999 para parar)'))
print(f'a soma é {x} a quantidade de números colocados é {count}')
