t = int(input('digite um numero: '))
while True:
    if t <= 0:
        break
    print('*' * 20)
    for c in range(0,11):
        print(f'{t} X {c} = {t*c} ')
    print('*' * 20)
    t = int(input('digite um numero: '))




