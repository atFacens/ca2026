import random

numero_sorteado = random.randint(1,10)
acertou = False
chances = 3

while(not acertou and chances > 0):

    tentativa = int(input('Adivinhe o número secreto (de 1 a 10): '))
    chances -= 1
    
    acertou = (tentativa == numero_sorteado)

    if(acertou):
        print('Parabéns, você acertou!')
    else:
        if(chances == 0):
            print('Errou. Fim de jogo')
        else:
            print('Errou...tente novamente')
            if(numero_sorteado > tentativa):
                print('O número secreto é maior')
            else:
                print('O número secreto é menor')



