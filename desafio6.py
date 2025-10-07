from utils import solicitar_int_positivo, solicitar_int_em_intervalo

'''
Peça idade e nacionalidade. Informe se pode votar:
a. Apenas maiores de 18
b. Brasileiros: obrigatório, estrangeiros: opcional
c. Entre 16 e 17 anos: opcional
'''

def pode_votar():
    print("Verificação de elegibilidade para voto:\n")

    idade = solicitar_int_positivo("Qual é a sua idade? ")

    if idade < 16:
        print("Não pode votar.")
        return

    nacionalidade = solicitar_int_em_intervalo("Selecione a sua nacionalidade:\n1 - Brasileiro\n2 - Estrangeiro\n", 1, 2)

    if nacionalidade == 2:
        print("Pode votar opcionalmente")
        return

    if idade >= 16 and idade < 18:
        print("Pode votar opcionalmente.")
    elif idade >= 18 and nacionalidade == 1:
        print("Deve votar obrigatoriamente.")
    elif idade >= 16 and nacionalidade == 2:
        print("Pode votar opcionalmente.")
pode_votar()