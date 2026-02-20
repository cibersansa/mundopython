lanche = ('hamburguer','suco','pizza','pudding','pizza')
print(lanche[1])
#tuplas são imutaveis
for c in lanche:
    print(c)
print(sorted(lanche))
print(lanche.count('pizza')) #conta a repeticao do valor
print(lanche.index('pizza',3))#mostra a posiçao do valor, start: a partir daquela casa
#pode ter dados de tipos diferentes  del(lanche) deleta a tupla inteira
#