n = int(input('digite um numero inteiro: '))
f0 = 0
f1 = 1
f3 = 0
while n != 0:
    print(f0)
    f3 = f0+f1
    f0 = f1
    f1 = f3
    n -= 1
