from datetime import date
a = 0
c = 0
today = date.today()
todayf = today.strftime("%Y")
todayf = int(todayf)
print(f'hoje é: {todayf}')
for d in range(0,6):
    n = int(input('digite o ano que nasceu '))
    if (todayf - n) < 18:
        print('menor de idade')
        c += 1
    else:
        print('maior de idade')
        a += 1
print(f'n de adultos: {a}')
print(f'n de menores de idade: {c}')
