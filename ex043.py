mylist = []
for c in range(0,5):
    n = float(input('digite o seu peso: '))
    mylist.append(n)
mylist.sort()
print(f'o maior valor é: {mylist[4]}')
print(f'o menor valor é: {mylist[0]}')