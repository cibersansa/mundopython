#ler frase
#quantas vezes aparece a letra 'A'
#a posição que ela aparece na primeira vez
#a posição que ela aparece pela ultima vez
frase = str(input('escreva uma frase: ').strip()).upper()
print(f'a quantidade de letras A na frase ({str.capitalize(frase)}) são {frase.count('A')} letras')
print(f'a primeira vez que a letra A aparece é na casa {frase.find('A')+1}')
print(f'a ultima vez que a letra A aparece é na casa {frase.rfind('A')+1}')