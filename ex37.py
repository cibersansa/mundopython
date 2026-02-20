a1 = int(input('digite o primeiro termo da PA: '))
r = int(input('digite a razão da PA '))
s = 0
for c in range(1, 11):
    an = a1 + (c-1)*r
    print(an)
    s += an
print(s)
