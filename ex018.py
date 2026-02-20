import datetime
a = int(input('digite um ano, digite 0 para o ano atual: '))
if a == 0:
    a = datetime.date.today().year
print(f'esse ano ({a}) é bisexto' if a%4==0 and a%100!=0 or a%100==0 and a%400==0 else f'esse ano ({a}) não é bisexto')