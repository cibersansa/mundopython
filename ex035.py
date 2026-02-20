n = 0
for c in range(0,501,3):
    print(c)
    if (c%2) == 1:
        n += c
    else:
        print('pula')
print(n)