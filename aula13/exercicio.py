matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print('somas por linha:')
for linha in range(0,3):
    soma = 0
    for coluna in range(3):
        soma += matriz[linha][coluna]
    print('soma =', soma)

print('somas por coluna:')
for coluna in range(3):
    soma = 0
    for linha in range(0,3):
        soma += matriz[linha][coluna]
    print('soma =', soma)