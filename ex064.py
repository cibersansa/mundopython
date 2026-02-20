from operator import index
l = ('rato',10.00, 'barata', 11.98, 'tomate', 2, 'tempero',6.8)

for n in range(0, len(l)):
    if n % 2 == 0:
        print(f'{l[n]:.<30}  R${l[n+1]:>7.2f}')


