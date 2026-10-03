# Escreva um programa que leia 4 números digitados pelo usuário
# e calcule a média destes números

soma = 0

for cont in range(1, 5):
    numero = int(input('Digite um número:'))
    soma += numero

print('soma =', soma)
print('media =', soma / cont)