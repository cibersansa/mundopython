list = []
x = 0
c = 'j'
while True:
    x = int(input('digite um valor: '))
    if x not in list:
        list.append(x)

    while True:
        c = str(input('deseja continuar [S/N]: ')).upper().strip()
        if c[0] == 'N':
            break
        elif c[0] == 'S':
            break
    if c[0] == 'N':
        break
list.sort()
print(list)

