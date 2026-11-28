eleitores = 5

candidato1 = 0
candidato2 = 0
candidato3 = 0
candidato4 = 0
brancos = 0
nulos = 0

for cont in range(eleitores):
    voto = int(input('Digite o seu voto: '))
    match voto:
        case 1: candidato1 += 1
        case 2: candidato2 += 1
        case 3: candidato3 += 1
        case 4: candidato4 += 1
        case 6: brancos += 1
        case _: nulos += 1

votos_validos = candidato1 + candidato2 + candidato3 + candidato4

print('Candidato 1: ', candidato1, (candidato1 / votos_validos) * 100, "%")
print('Candidato 2: ', candidato2, (candidato2 / votos_validos) * 100, "%" )
print('Candidato 3: ', candidato3, (candidato3 / votos_validos) * 100, "%" )
print('Candidato 4: ', candidato4, (candidato4 / votos_validos) * 100, "%" )
print('Votos brancos: ', brancos)
print('Votos nulos: ', nulos)
print('Brancos e nulos: ', (brancos + nulos) / eleitores * 100, "%")

vencedor = 0
if(candidato1 > candidato2 and candidato1 > candidato3 and candidato1 > candidato4):
    vencedor = 1
elif(candidato2 > candidato1 and candidato2 > candidato3 and candidato2 > candidato4):
    vencedor = 2
elif(candidato3 > candidato1 and candidato3 > candidato2 and candidato3 > candidato4):
    vencedor = 3
elif(candidato4 > candidato1 and candidato4 > candidato2 and candidato4 > candidato3):
    vencedor = 4

if(vencedor > 0):
    print("O candidado", vencedor, " venceu!")
else:
    print('Houve um empate.')