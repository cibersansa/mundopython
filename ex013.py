#Faça um programa que leia o primeiro e ultimo nome de uma pessoa
# reverter uma lista

nome = str(input('digite o seu nome: ')).strip()
print(f'o seu nome é {nome}')
nome = str.split(nome)
print(f'o seu primeiro nome é {nome}')
#nome = nome[::-1]
#print(f'o seu ultimo nome é {nome[0]}')
#nome = nome[::-1] inverte a lista
print(f'o seu ultimo nome é {nome[len(nome)-1]}')
