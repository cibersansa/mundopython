from math import trunc,hypot,sin,cos,tan,radians
import random
n = float(input('digite um número: '))
print(f'o número {n} tem a parte inteira {trunc(n)}')
co = float(input('Indique o cateto oposto: '))
ca = float(input('Indique a cateto adjacente: '))
print(f'O comprimento da hipotenusa é {hypot(co,ca)}')
ang = float(input('dite um angulo: '))
radang = radians(ang)
print(f'{'='*20}\nangulo: {ang}\nradiano:{radang} \nseno: {sin(radang)} \ncosseno: {cos(radang)} \ntangente: {tan(radang)}\n{'='*20}')
alunos = random.choice(['paulo','pedro','brito'])

print(alunos)
