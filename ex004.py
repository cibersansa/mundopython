km = float(input('quantos km vc rodou? '))
dias = int(input('quantos dias vc alugou o carro? '))
precokm = km*0.15
precodias = dias*60
total = precokm+precodias
print(f'vc deve pagar R${total:0.2f}')