n1 = float(input('digite a primeira nota: '))
n2 = float(input('digite a segunda nota: '))
n = (n1+n2)/2
if n > 6.9:
    print('aprovado')
elif n < 5:
    print('reprovado')
else:
    print ('recuperação')