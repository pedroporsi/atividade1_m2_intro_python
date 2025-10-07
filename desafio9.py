from utils import solicitar_float_positivo, solicitar_int_em_intervalo

'''
O usuário digita um preço de um produto e se ele é um cliente vip ou não e o
sistema exibe o preço do produto com desconto baseado nas seguintes regras:
a. Produto ≥ 100: desconto 20%
b. Produto ≥ 50 e <100: desconto 10%
c. Produto <50: sem desconto
d. Cliente VIP: +5% desconto adicional
'''

def calcular_desconto():
    print("Calculadora de desconto:")
    
    preco = solicitar_float_positivo("Digite o valor do produto: R$")

    if preco >= 100:
        desconto = preco * 0.2
    elif preco >= 50 and preco < 100:
        desconto = preco * 0.1
    elif preco < 50:
        desconto = 0
    
    vip_ou_nao = solicitar_int_em_intervalo("Voce e cliente vip?\n1 - Sim\n0 - Nao\n", 0, 1)

    if vip_ou_nao == 1:
        desconto += preco * 0.05

    valor_final = preco - desconto
    
    print(f'Desconto = R${desconto:.2f}\nValor final = R${valor_final:.2f}')
calcular_desconto()