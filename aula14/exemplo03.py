def verificaPar(numero):
    if(numero % 2 == 0):
        return True
    else:
        return False


resultado = verificaPar(11)

if(resultado == True):
    print('O valor é par')
else:
    print('O valor é ímpar')