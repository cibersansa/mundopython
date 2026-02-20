#lista usa []
#adicionar elementos na lista .append('') que adiciona no final
#adicionar elementos na lista .insert([0],'') que adiciona no [] **e NÃO DELETA, EMPPURRA TUDO
#apagar elementos reestrutura o espaço vazio
# del lanche[3]
# lanche.pop(3) se usar sem parametros, elimina o ultmo valor
# lanche.remove('') tira um valor em especifico como (1,2,3 ou 4)
#valores = list(range(4,11))  // o fator list() declarauma lista

#valores.sort()
#valores.sort(reverse=True) reverte o sorting
#lanche = ['barata', 'banana', 'tristeza']
#print(lanche)
#lanche[0] = 'pirata'
#print(lanche)

#nun = [1,4,3,4,4]
#nun.remove(4)

#print(nun)

lista = []
lista.append(1)
lista.append(2)
lista.append(3)
lista.append(4)
for c, v in enumerate(lista):
    print(f'{c}-{v}...')

#enumerate(lista) pega a lista de ordem dos fatores

#no momento que vc iguala '=' uma lista, o pyton cria uma ligação entre elas
# se alterar uma, altera todas

#ligação: b=a
#copia: b=a[:]
