l = ('basilica','banana','piroga','batata','tio','eustaqui','tinha','um','sitio')
for c in l:
    print( f'\nna palavra {c} temos: ', end=' ')
    for letra in c:
        if letra.lower() in 'aeiou':
            print(letra,end=' ')