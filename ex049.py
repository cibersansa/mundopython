a1 = int(input('digite o primeiro termo da PA: '))
r = int(input('digite a razão da PA '))
s = 0
#for c in range(1, 11):
#    an = a1 + (c-1)*r
#    print(an)
#    s += an
#print(s)
repeat = 1
while repeat != 0:
    c = int(input('quantos termos vc quer? '))
    while c != 0:
        an = a1 + (c - 1) * r
        s += an
        c -= 1
        print(s)
    print(s)
    s = 0
    repeat = int(input("""gostaria de adicionar mais termos? 
    S - 1
    N - 2
    """))

print('goodbye')