from random import randint
p = str(input('par ou impar ')).upper().strip()[0]
n = int(input('qual é o número? '))
count = 0
while True:
    c = randint(1, 2)
    if p == 'P':
        if ((n+c)%2) == 0:
            count += 1
        else:
            break
    elif p == 'I':
        if ((n+c)%2) == 0:
            break
        else:
            count += 1
    else:
        print('erro')
    p = str(input('par ou impar ')).upper().strip()[0]
    n = int(input('qual é o número? '))
print(f'o número de vitórias consecutivas foi {count}')