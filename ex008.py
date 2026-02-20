nome = input('qual é o seu nome completo? ')
nome = str.title(nome)
nomemin = str.lower(nome)
count = str.split(nome)
print(f'O se nome com todas as letras maiusculas é: {nome}')
print(f'minúsculas: {nomemin}')
print(f'o total de letras é {len(nome)-nome.count(' ')}')
#print(f'O orimeiro nome possui {len(count[0])} letras')
print(f'O orimeiro nome possui {nome.find(' ')} letras')
#mostrar o nome com todas as letras maiusculas
#quantas letras ao todo sem considerar espaço
#quantas letras tem o primeiro nome