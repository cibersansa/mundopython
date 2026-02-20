#quantos maiores de 18
#quantos homens
#quantas mulheres com menos de 20
#perguntar se quer continuar
maioridade = 0
homens = 0
mulheres = 0
s = 'o'
c = 'o'
while True:
    while True:
        s = str(input('seu gênero [M/F]')).upper().strip()[0]
        if s == 'M':
            homens +=1
            break
        elif s == 'F':
            break

    while True:
            i = int(input('qual a sua idade'))
            if i < 0:
                print(' idade válida')

            elif i >= 0:
                if s == 'F' and i<=20:
                    mulheres += 1

                if i <=18:
                    maioridade +=1
                break

    c = str(input('deseja continuar? [S/N')).upper().strip()[0]
    if c == 'N':
        break
print(f'A quantidade total de homens é {homens}, de mulheres jovens é {mulheres} e  de menores de idade é {maioridade}')
