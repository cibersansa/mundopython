list = []
x = 0
x = int(input('digite um valor: '))
list.append(list)
for n in enumerate(range(0,4)):
    x = int(input('digite um valor: '))
    if x < list[0]:
        list.insert([0],x)
    if x < list[1]:
        list.insert([1],x)
    if x < list[2]:
        list.insert([2],x)
    if x < list[3]:
        list.insert([3],x)
    else:
        list.append(x)
print(list)
