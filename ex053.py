s = 0
count = 0
n = int(input('digite um numero: '))
while True:
    if n == 999:
        break
    count +=1
    s += n
    n = int(input('digite um numero: '))
print(f'a quantidade de númerod digitados foi {count} e a soma foi {s}')
