s = float(input('qual é o seu salario atual: '))
print(f'o seu novo salário é R$ {s*1.1}' if s >1250.0 else f'o seu novo salário é de R$ {s*1.15}')