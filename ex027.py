from datetime import date
h = date.today().year
a = int(input('o ano que vc nasceu: '))
if (h - a) <= 9:
    print('mirim')
elif (h - a) > 9 and (h - a) <= 14:
    print('infantil')
elif (h - a) > 14 and (h - a) <= 19:
    print('junior')
elif (h - a) == 20:
    print('senior')
else:
    print('master')