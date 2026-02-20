#ANSI \033[ 'style;text;back' m  \033[0;33;44m
#style 0,1 bold, 4 underline, 7 negative
#text 30 branco, 31 vermeelho, 32 verde, 33 amarelo, 34 azul, 35 roxo, 36 ciano, 37 cinza
#back de 40 até 47 mesmo padrão acima
a= 'prova de python'
print('\33[0;30;41mteste\33[m')
print(len(a))