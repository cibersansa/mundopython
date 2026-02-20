from datetime import date
h = date.today().year
i = int(input('em que ano vc nasceu? '))
a = h - i
if a == 18:
    print('está na hora de se alistar')
elif a > 18:
    print(f'já se passaram {a-18} anos do tempo de alistamento')
else:
    print(f'faltam {18-a} anos para se alistar')
