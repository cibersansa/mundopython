n = 0
for c in range(0,6):
    s = int(input('digite um numero: '))
    if (s%2) == 0:
        n += s
    else:
        print('impar, ignorado')
print(n)