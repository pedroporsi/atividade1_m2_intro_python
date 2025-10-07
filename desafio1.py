from utils import solicitar_int_positivo, solicitar_float_positivo

'''
Peça o salário do funcionário e o tempo de empresa. Calcule o bônus
considerando as seguintes regras:
a. Salário < 2000 e tempo ≥ 5 anos: bônus de 20%
b. Salário < 2000 e tempo < 5 anos: bônus de 10%
c. Salário ≥ 2000 e tempo ≥ 5 anos: bônus de 5%
d. Salário ≥ 2000 e tempo < 5 anos: sem bônus
'''

def calcular_bonus():
    print("Calculadora de bônus no salário:\n")

    salario = solicitar_float_positivo('Digite seu salario: R$')
    tempo_empresa = solicitar_int_positivo('Digite seu tempo de empresa em anos: ')
    
    if salario < 2000 and tempo_empresa >= 5:
        bonus = salario * 0.20
        print(f'Voce recebeu um bonus de R${bonus}')
    elif salario < 2000 and tempo_empresa < 5:
        bonus = salario * 0.10
        print(f'Voce recebeu um bonus de R${bonus}')
    elif salario >= 2000 and tempo_empresa >= 5:
        bonus = salario * 0.05
        print(f'Voce recebeu um bonus de R${bonus}')
    elif salario >= 2000 and tempo_empresa < 5:
        bonus = 0
        print('Voce nao tem direito a bonus')
    return

calcular_bonus()