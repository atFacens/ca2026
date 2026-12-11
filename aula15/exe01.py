# considere que você precisa ler um conjunto de valores digitados
# pelo usuário e você irá calcular a média dos valores digitados

# 1. Como fazer a digitação?

# perguntar quantos números serão digitados
# ler os números

# 2. Calcular a média

# calcula a soma
# divide pela quantidade de números

quantos = int(input('Quantos números você irá digitar? '))

soma = 0
for cont in range(1, quantos + 1):  # for(int cont = 1; cont < quantos; cont++) { }
    numero = int(input('Digite um número: '))
    soma += numero
    print('vc digitou', numero)

print('A soma =', soma)

media = soma / quantos
print('A média =', media)