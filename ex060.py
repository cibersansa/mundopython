n = ('zero', 'um', 'dois','tres','quatro','cinco')
m = int(input('digite um numero de 0 a 5'))
while True:
    if m > 5 or m <0:
        print('comando inválido')
        m = int(input('digite um numero de 0 a 5'))
    else:
        break
print(n[m])