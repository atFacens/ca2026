numeros = [ 2, 5, 7, 4, 8, 6, 3 ]

print(numeros)

print('Primeiro: ',numeros[0])
print('Terceito: ',numeros[2])

print('Quantidade: ', len(numeros))

numeros.append(10)
print(numeros)
print('Qtde: ', len(numeros))

numeros.remove(4)
print(numeros)
print('Qtde: ', len(numeros))

numeros.append('x')
print(numeros)
print('Qtde: ', len(numeros))

valorProcurado = 20
indiceEncontrado = -1
for i in range(0,len(numeros)):
    if(numeros[i] == valorProcurado):
        indiceEncontrado = i
        break
        

if(indiceEncontrado >= 0):
    print('Achei no índice', indiceEncontrado)
else:
    print('Não achei')  