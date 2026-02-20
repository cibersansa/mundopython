#desafios aritméticos
n = float(input('escolha um numero: '))
n1 = n-1
n2 = n+1
d = n*2
t = n*3
q = n**(1/2)
mtc = n*100
mtmm = n*1000

nota1 = float(input('insira a primeira nota '))
nota2 = float(input('insira a segunda nota '))
r = (nota1+nota2)/int(2)
dol = n//5.56
desconto = n*0.95
salarionovo = n*1.15

largura = float(input('insira a largura '))
altura = float(input('insira a altura '))
area = largura*altura
tinta = area/2

print(f'O número sucessor a ele é {n2} e o numero anterior é igual a {n1} ')
print(f'O seu dobro é {d} o seu triplo {t} e sua raiz quadrada {q}')
print(f'se vc tem {n} metros, vc tem {mtc} centímetros e {mtmm} milinetros')
print(f'A tabuada do {n} é:\n{'-'*10} \n{n}*{'1':.2}={n*1:0} \n{n}*{'2':.2}={n*2} \n{n}*{'3':.2}={n*3} \n{n}*{'4':.2}={n*4} \n{n}*{'5':.2}={n*5} \n{n}*{'6':.2}={n*6} \n{n}*{'7':.2}={n*7} \n{n}*{'8':.2}={n*8} \n{n}*{'9':.2}={n*9} \n{n}*{'10':.2}={n*10}\n{'-'*10}')
print(f'Se temos R${n} podemos comprar ${dol}')
print(f'Se um produto custa R${n} o seu preço descontado é R${desconto:.2f}')
print(f'Se o seu salario é R${n} o seu novo salario será R${salarionovo:.2f}')
print(f'a média da nota é {r}')
print(f'a parede tem {area:.1f} m² e precisa de {tinta:.1f}L de tinta para ser pintada por completo')
