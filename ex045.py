n = str(input('qual o seu sexo [M/F]')).strip().upper()[0]
while n not in 'MmFf':
    n = str(input('qual o seu sexo [M/F]')).strip().upper()[0]
print(n)


