
f = str(input('digite uma frase: ')).strip()
f = f.replace(' ','').upper()
f2  = f[::-1]
if f2 == f:
    print('esse texto é um palíndromo')
else:
    print('esse texto não é um palíndromo')