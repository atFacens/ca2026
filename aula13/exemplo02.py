matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for linha in range(0,3):
    print('linha:', linha, matriz[linha])

for linha in range(0,3):
    for coluna in range(3):
        print(matriz[linha][coluna], end=' ')
    print()