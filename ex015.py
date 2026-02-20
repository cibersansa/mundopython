v = int(input('indique a velocidade: '))
print('você está dentro dos padrões normais' if v <= 80 else f'vc vai pagar R$ {float((v-80)*7)} reais')
