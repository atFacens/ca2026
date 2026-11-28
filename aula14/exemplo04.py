def verificaPar(numero):
    if(numero % 2 == 0):
        return 'Par'
    else:
        return 'Impar'


lista = [1, 2, 3, 4, 5, 6]

for i in range(6):
    print(verificaPar(lista[i]))