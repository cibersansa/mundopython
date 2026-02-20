#leia o nome dos produtos e preço
#perguntar se vai continuar
#qual é o total gasto
#quantos produtos custam mais de 1000
#qual é o nome do mais barato
s = 0
p = 'p'
menor = 'p'
barato = 0
count = 0
mol = 0
c = 'o'
print("""loja super baratão
 """)
while True:
        count +=1
        p = str(input('Nome do produto: '))
        n = float(input('qual o preço do produto'))
        print(count)
        if count == 1:
            menor = p
            barato = n
        if n > 999.99:
            mol +=1
        s +=n
        if n < barato:
            menor = p
            barato = n
        while True:
            c = str(input('gostaria de continuar? [S/N]: ')).upper().strip()[0]
            if c == 'N':
                break
            elif c != 'S':
                print('opção inválida')
            else:
                break
        if c == 'N':
            break
print(f'o total gasto é {s}, temos {mol} produtos acima de 1000')
print(f'o produto mais barato é {menor} custando {barato}')