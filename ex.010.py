#crie um programa que leia o nome de uma cidade e diga se ela começa com "santo"
cidade = input('digite o nome de uma cidade: ').strip()
cidade = str.title(cidade)
resposta = str.split(cidade)
resposta = resposta[0]
print(f'O nome da cidade é {cidade}')
print(f'Onde ela possui santo?  {cidade.find('Santo')}')
print(f'Ela começa com santo?  {resposta == 'Santo'}')
#função .strip() elimina os espaços desnecessários