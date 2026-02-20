maioridade = 0
homemvelho = ''
media = 0
mu = 0

for c in range(0,4):
    n = str(input('digite o seu nome: '))
    i = int(input('digite a sua idade'))
    s = int(input('''sexo MASCULINO digite 1
    SEXO feminino digite 2:
    '''))
    media += i
    if s == 2 and i < 20:
        mu += 1
    if s ==1 and i > maioridade:
        homemvelho = n
        maioridade = i
print(f'a média de idade é {media/4}')
print(f'a quantidade de mulheres com menos de 20 anos é {mu}')
print(f'o homem mais velho é o {homemvelho} com {maioridade} anos')
