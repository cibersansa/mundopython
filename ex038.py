n = int(input('digite um número para saber se é primo: '))
t = 0
for c in range(n, 0, -1):
    s = n%c
    if s == 0:
        t =t+1
if t>2:
    print('esse número n é primo')
else:
    print('esse número é primo')