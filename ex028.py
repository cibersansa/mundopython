r1 = float(input('qual o comprimento da reta 1: '))
r2 = float(input('qual o comprimento da reta 2: '))
r3 = float(input('qual o comprimento da reta 3: '))
#print(f'esses comprimentos podem formar um triangulo' if (r1+r2)>r3 and (r1+r3)>r2 and (r2+r3)>r1 else 'esses comprimentos não podem formar um triangulo')
if (r1+r2)>r3 and (r1+r3)>r2 and (r2+r3)>r1:
    if r1 == r2 == r3:
        print('esse triangulo é equiátero')
    elif r1 == r2 != r3 or r1 == r3 != r2 or r2 == r3 != r1:
        print('esse triangulo é isóceles')
    elif r1 != r2 != r3:
        print('esse triangulo é escaleno')
else:
    print('esses compimentos não podem formar um triangulo')