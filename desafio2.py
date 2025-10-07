from utils import solicitar_float_positivo

'''
Receba três lados e informe se formam um triângulo. Classifique como: equilátero,
isósceles ou escaleno.
'''

def classificar_triangulos():
    print("Classificador de triângulos:\n")

    lado1 = solicitar_float_positivo('Digite o comprimento do lado 1: ')
    lado2 = solicitar_float_positivo('Digite o comprimento do lado 2: ') 
    lado3 = solicitar_float_positivo('Digite o comprimento do lado 3: ')
    
    if lado1 + lado2 <= lado3 or lado1 + lado3 <= lado2 or lado2 + lado3 <= lado1:
        print("Nao forma um triangulo")
    elif lado1 == lado2 == lado3:
        print("O triangulo e Equilatero")
    elif lado1 == lado2 or lado2 == lado3 or lado1 == lado3:
        print("O triangulo e Isosceles")
    else:
        print("O triangulo e Escaleno")
    
classificar_triangulos()