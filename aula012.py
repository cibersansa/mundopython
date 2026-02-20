# condições dentro de condições são estruturas aninhadas elif
n = str(input('qual é o seu nome: '))
n = n.upper()
if n == 'EDUARDO':
    n = 'Eduardo, o seu nome é muito bonito'
elif n == 'GABRIELLE':
    n = 'Gabrielle, vc está linda hoje, bom treino'
elif n == 'ISRAEL':
    n = 'Israel, como vc conseguiu escrever o seu nome meu lindão?'
n = n.title()
print(f'Tenha um bom dia {n}')
#elif nome in 'item1 item2 item3':