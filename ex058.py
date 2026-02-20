print('banco central')
n = int(input('quanto vc quer sacar? '))
count50 = count20 = count10 = count1 = 0
while True:
    if n >= 50:
        n -= 50
        count50 += 1
    else:
        break
print(n)
while True:
    if n >= 20:
        n -= 20
        count20 += 1
    else:
        break
print(n)
while True:
    if n >= 10:
        n -= 10
        count10 += 1
    else:
        break
print(n)
while True:
    if n > 0:
        n -= 1
        count1 += 1
    else:
        break
print(n)
print(f'50: {count50}')
print(f'20: {count20}')
print(f'10: {count10}')
print(f'1: {count1}')