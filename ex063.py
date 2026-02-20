tupla = (int(input('digite um valor entre 0 e 9: ')),int(input('digite um valor entre 0 e 9: ')),int(input('digite um valor entre 0 e 9: ')),int(input('digite um valor entre 0 e 9: ')))
print(tupla.count(9))
if 3 in tupla:
    print(tupla.index(3))
else:
    print('nada')
print(f'9 {tupla.count(9)}')
print(f'3 {tupla.index(3)}')
for n in tupla:
    if n % 2 ==0:
        print(n, end=' ')